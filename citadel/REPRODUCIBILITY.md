# CITADEL — Reproducibility Instructions

This document explains how to reproduce the results in CHECKPOINT_RESULTS.md.

---

## Step 1: Clone and install

```bash
git clone https://github.com/jourdanlabs/benchmarks
cd benchmarks/citadel
pip install -r requirements.txt
```

## Step 2: Verify the corpus

```bash
python scoring/verify_corpus.py
```

Expected output:
```
✓ Corpus integrity verified. You have the unmodified sealed corpus.
```

If this fails, the corpus file has been modified. Re-download from the GitHub release.

## Step 3: Run the GLEIF-only baseline

No API key required.

```bash
python scoring/score.py --predictions baselines/gleif_only.jsonl
```

This reproduces the GLEIF-only fallback coverage (comparable to what entities with EDGAR failures achieve).

## Step 4: Run the full COSMIC pipeline (requires API key)

```bash
COSMIC_API_KEY=your_key python pipeline/run.py --corpus corpus/corpus_v1.jsonl
python scoring/score.py --predictions pipeline/outputs/predictions.jsonl
```

Expected Checkpoint E.2 results:
```
Micro F1: 0.6161
Macro F1: 0.5936
TP / FP / FN: 23,999 / 12,791 / 17,120
Entities scored: 342
Entities with ≥1 TP: 290
```

## Corpus integrity

| File | SHA-256 |
|------|---------|
| `corpus/corpus_v1.jsonl` (E.2) | `a6a98dbb30794fb98413129c3a9855af2214f840b1a1fe74e5175485dab99d81` |
| Ground truth | `4911f15899f4a9b6fa342de27470c828887569320b9c7f9da231d516e86cf54c` |

Manual verification:
```bash
# macOS
shasum -a 256 corpus/corpus_v1.jsonl

# Linux
sha256sum corpus/corpus_v1.jsonl
```

## Request an evaluation API key

Engine implementations are proprietary. To run the full pipeline:

**Email:** leland@jourdanlabs.com  
**Subject:** COSMIC Evaluation API Key Request — CITADEL
