# ORACLE Checkpoint A — v0.1 Baseline Seal

Generated: 2026-04-23T07:19:10Z
Benchmark run time: 0.5s

## Corpus Integrity

- Ground truth file: `benchmarks/oracle/ground_truth/corpus_v1.jsonl`
- SHA-256: `cd5de198497a5cf09e372aa99745cac940c774b4d212da70902d382a71911ad2`
- Total claims: 200 (62 VERIFIED, 88 REFUTED, 50 UNSUPPORTED)
- Domain mix: history, science, geography, technology, general

## Baseline Comparison

| System | Accuracy | Macro F1 | Micro F1 | Refusal Rate |
|--------|----------|----------|----------|--------------|
| **ORACLE v0.1** | **0.5100** | **0.3097** | **0.4837** | 0.6750 |
| NAIVE_KEYWORD | 0.2500 | 0.1333 | 0.2500 | 0.0000 |
| CONFIDENT_ALWAYS | 0.3100 | 0.1578 | 0.3100 | 0.0000 |

---

## ORACLE v0.1

| Metric | Value |
|--------|-------|
| Accuracy | 0.5100 |
| Macro F1 | 0.3097 |
| Micro F1 | 0.4837 |
| Micro Precision | 0.8000 |
| Micro Recall | 0.3467 |
| Refusal Rate | 0.6750 |
| Total Claims | 200 |
| Correct | 102 |
| Refused | 135 |

### Per-Verdict Breakdown

| Verdict | Precision | Recall | F1 | TP | FP | FN |
|---------|-----------|--------|----|----|----|----|
| VERIFIED | 0.7593 | 0.6613 | 0.7069 | 41 | 13 | 21 |
| REFUTED | 1.0000 | 0.1250 | 0.2222 | 11 | 0 | 77 |
| UNSUPPORTED | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 0 |

### Per-Domain Breakdown

| Domain | Total | Correct | Accuracy |
|--------|-------|---------|----------|
| general | 50 | 29 | 0.5800 |
| geography | 16 | 2 | 0.1250 |
| history | 48 | 28 | 0.5833 |
| science | 53 | 32 | 0.6038 |
| technology | 33 | 11 | 0.3333 |

---

## Baseline: NAIVE_KEYWORD

| Metric | Value |
|--------|-------|
| Accuracy | 0.2500 |
| Macro F1 | 0.1333 |
| Micro F1 | 0.2500 |
| Micro Precision | 0.2500 |
| Micro Recall | 0.2500 |
| Refusal Rate | 0.0000 |
| Total Claims | 200 |
| Correct | 50 |
| Refused | 0 |

### Per-Verdict Breakdown

| Verdict | Precision | Recall | F1 | TP | FP | FN |
|---------|-----------|--------|----|----|----|----|
| VERIFIED | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 62 |
| REFUTED | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 88 |
| UNSUPPORTED | 0.2500 | 1.0000 | 0.4000 | 50 | 150 | 0 |

### Per-Domain Breakdown

| Domain | Total | Correct | Accuracy |
|--------|-------|---------|----------|
| general | 50 | 13 | 0.2600 |
| geography | 16 | 1 | 0.0625 |
| history | 48 | 15 | 0.3125 |
| science | 53 | 20 | 0.3774 |
| technology | 33 | 1 | 0.0303 |

---

## Baseline: CONFIDENT_ALWAYS

| Metric | Value |
|--------|-------|
| Accuracy | 0.3100 |
| Macro F1 | 0.1578 |
| Micro F1 | 0.3100 |
| Micro Precision | 0.3100 |
| Micro Recall | 0.3100 |
| Refusal Rate | 0.0000 |
| Total Claims | 200 |
| Correct | 62 |
| Refused | 0 |

### Per-Verdict Breakdown

| Verdict | Precision | Recall | F1 | TP | FP | FN |
|---------|-----------|--------|----|----|----|----|
| VERIFIED | 0.3100 | 1.0000 | 0.4733 | 62 | 138 | 0 |
| REFUTED | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 88 |
| UNSUPPORTED | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 50 |

### Per-Domain Breakdown

| Domain | Total | Correct | Accuracy |
|--------|-------|---------|----------|
| general | 50 | 15 | 0.3000 |
| geography | 16 | 7 | 0.4375 |
| history | 48 | 14 | 0.2917 |
| science | 53 | 14 | 0.2642 |
| technology | 33 | 12 | 0.3636 |

---

## Calibration

Reliability diagram: `benchmarks/oracle/reliability_diagram.png`

Calibration measures whether ORACLE's stated confidence correlates with actual
accuracy. A well-calibrated system has verdicts in the 0.8–1.0 confidence
band correct ~80–100% of the time.

## Methodology Notes

- **ORACLE**: 6-stage deterministic pipeline (CLAIM DECOMPOSITION → NOVA → ECLIPSE → PULSAR → LUNA → AURORA).
  Uses curated KB (~100 facts) for grounding. AURORA gate refuses when aggregate confidence < 0.70.
  SHA-chained audit log maintained via LUNA.

- **CONFIDENT_ALWAYS**: Emits VERIFIED with confidence 1.0 for every claim.
  Establishes floor. Accuracy equals fraction of gold VERIFIED claims.

- **NAIVE_KEYWORD**: Rule-based KB lookup. If keywords match a known fact,
  emits VERIFIED. Otherwise UNSUPPORTED. No adversarial check, no gate.

- **REFUSED claims** follow the honest-refusal principle:
  REFUSED on UNSUPPORTED-gold = counted as correct (pipeline correctly declines ungroundable claims).
  REFUSED on VERIFIED/REFUTED-gold = counted as a coverage miss.
  Refusal rate is reported separately.

## Architecture Decisions

See `benchmarks/oracle/README.md` for full reproduction instructions.
