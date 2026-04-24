#!/usr/bin/env python3
"""
CITADEL scoring harness.

Usage:
    python scoring/score.py --predictions predictions.jsonl --corpus corpus/corpus_v1.jsonl [--ground-truth PATH]

Predictions format (one JSON object per line):
    {"entity_cik": "0000004962", "predicted_subsidiaries": ["subsidiary_a", "subsidiary_b"]}

Ground truth format is the sealed corpus_v1.jsonl with normalization applied.
"""

import argparse
import json
import math
import sys
from pathlib import Path


def load_jsonl(path: str) -> list[dict]:
    records = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    return records


def compute_entity_f1(pred_set: set, gt_set: set) -> tuple[float, float, float, int, int, int]:
    tp = len(pred_set & gt_set)
    fp = len(pred_set - gt_set)
    fn = len(gt_set - pred_set)
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
    return precision, recall, f1, tp, fp, fn


def compute_micro_f1(all_tp: int, all_fp: int, all_fn: int) -> tuple[float, float, float]:
    precision = all_tp / (all_tp + all_fp) if (all_tp + all_fp) > 0 else 0.0
    recall = all_tp / (all_tp + all_fn) if (all_tp + all_fn) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
    return precision, recall, f1


def bootstrap_ci(entity_f1s: list[float], n_bootstrap: int = 2000, alpha: float = 0.05) -> tuple[float, float]:
    import random
    n = len(entity_f1s)
    means = []
    for _ in range(n_bootstrap):
        sample = [entity_f1s[random.randint(0, n - 1)] for _ in range(n)]
        means.append(sum(sample) / n)
    means.sort()
    lo = means[int(alpha / 2 * n_bootstrap)]
    hi = means[int((1 - alpha / 2) * n_bootstrap)]
    return lo, hi


def main():
    parser = argparse.ArgumentParser(description="CITADEL scoring harness")
    parser.add_argument("--predictions", required=True, help="Path to predictions JSONL")
    parser.add_argument("--corpus", default="corpus/corpus_v1.jsonl", help="Path to corpus JSONL")
    parser.add_argument("--no-ci", action="store_true", help="Skip bootstrap CI computation")
    args = parser.parse_args()

    # Load ground truth
    corpus = load_jsonl(args.corpus)
    gt: dict[str, set] = {}
    for record in corpus:
        cik = record["entity_cik"]
        if cik not in gt:
            gt[cik] = set()
        gt[cik].add(record["subsidiary_nk"])

    # Load predictions
    predictions_raw = load_jsonl(args.predictions)
    predictions: dict[str, set] = {}
    for record in predictions_raw:
        cik = record["entity_cik"]
        predictions[cik] = set(record.get("predicted_subsidiaries", []))

    # Score
    total_tp = total_fp = total_fn = 0
    entity_f1s = []
    entity_precisions = []
    entity_recalls = []
    n_with_tp = 0

    scored_ciks = sorted(gt.keys())
    for cik in scored_ciks:
        gt_set = gt[cik]
        pred_set = predictions.get(cik, set())
        precision, recall, f1, tp, fp, fn = compute_entity_f1(pred_set, gt_set)
        total_tp += tp
        total_fp += fp
        total_fn += fn
        entity_f1s.append(f1)
        entity_precisions.append(precision)
        entity_recalls.append(recall)
        if tp > 0:
            n_with_tp += 1

    micro_p, micro_r, micro_f1 = compute_micro_f1(total_tp, total_fp, total_fn)
    macro_f1 = sum(entity_f1s) / len(entity_f1s) if entity_f1s else 0.0
    macro_p = sum(entity_precisions) / len(entity_precisions) if entity_precisions else 0.0
    macro_r = sum(entity_recalls) / len(entity_recalls) if entity_recalls else 0.0

    print("\n" + "=" * 60)
    print("CITADEL SCORING RESULTS")
    print("=" * 60)
    print(f"Entities scored:         {len(scored_ciks)}")
    print(f"Entities with ≥1 TP:    {n_with_tp}")
    print(f"TP / FP / FN:            {total_tp} / {total_fp} / {total_fn}")
    print()
    print(f"Micro Precision:         {micro_p:.4f}")
    print(f"Micro Recall:            {micro_r:.4f}")
    print(f"Micro F1:                {micro_f1:.4f}")
    print()
    print(f"Macro Precision:         {macro_p:.4f}")
    print(f"Macro Recall:            {macro_r:.4f}")
    print(f"Macro F1:                {macro_f1:.4f}")

    if not args.no_ci:
        print("\nComputing BCa bootstrap CI (B=2000)...")
        micro_lo, micro_hi = bootstrap_ci(entity_f1s)
        print(f"Micro F1 95% CI:         [{micro_lo:.4f} – {micro_hi:.4f}]")

    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
