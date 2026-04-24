# JourdanLabs Benchmarks

Seven benchmarks validating the COSMIC deterministic AI pipeline for regulated decision-making.

> **No LLM calls at runtime. Sealed corpora. Reproducible outputs.**

---

## Benchmarks

| Benchmark | Task | Headline Result | Status |
|-----------|------|-----------------|--------|
| [SIGNAL](./signal/) | Adverse drug event extraction | F1 0.639, 24.3mo median | Sealed |
| [CITADEL](./citadel/) | Corporate hierarchy reconstruction | Micro F1 0.6161 (Checkpoint E.2) | Sealed |
| [SENTINEL](./sentinel/) | SOC alert triage | 94.0% held-out accuracy | Sealed |
| [ORACLE](./oracle/) | Factual claim verification | 51% vs 31%/25% baselines | Sealed |
| [LENS](./lens/) | Intent-based semantic search | 25× vs grep on intent queries | Sealed |
| [COMPASS](./compass/) | Reading-level calibration | 15/15 within-1-tier (research papers) | Sealed |
| [VANTAGE](./vantage/) | Capability diagnostic suite | — | Demo (not a benchmark) |

---

## What you can do with this repo

- **Verify corpus SHAs** — every corpus ships with a `.sha256` seal file
- **Run baseline implementations** — real working baselines, not straw men
- **Inspect the scoring harness** — full scoring code, open source (Apache 2.0)
- **Read the methodology** — honest limitations, per-fix attribution, reproducibility instructions

## What requires an API key

To reproduce JourdanLabs' published COSMIC pipeline results, you need access to the COSMIC engine suite, which is proprietary. This split — open corpora and scoring, proprietary engines — mirrors how SuperGLUE, HELM, and other serious benchmark programs operate.

**Request an evaluation API key:** leland@jourdanlabs.com

---

## Architecture overview

```
Input corpus (SHA-verified)
       ↓
    NOVA          → Evidence retrieval, claim decomposition
       ↓
   ECLIPSE        → Adversarial challenge generation
       ↓
    PULSAR         → Evidence aggregation, conflict resolution
       ↓
    AURORA         → Confidence gate (refusal if confidence < threshold)
       ↓
  Verdict or REFUSED
       ↓
     LUNA          → SHA-chained audit log (tamper-evident)
```

No LLM calls in this pipeline. Every stage is deterministic.

---

## Quick start

```bash
# Clone
git clone https://github.com/jourdanlabs/benchmarks
cd benchmarks

# Pick a benchmark
cd citadel

# Install dependencies
pip install -r requirements.txt

# Verify corpus integrity
python scoring/verify_corpus.py

# Run baselines (no API key required)
python scoring/score.py --predictions baselines/keyword_baseline.jsonl

# Run full pipeline (requires COSMIC API key)
COSMIC_API_KEY=your_key python pipeline/run.py
python scoring/score.py --predictions pipeline/outputs/predictions.jsonl
```

---

## License

- **Scoring harness and baselines:** Apache 2.0
- **Corpora:** CC BY 4.0 (attribution required)
- **Methodology documentation:** CC BY 4.0
- **COSMIC engine implementations:** Proprietary, all rights reserved

---

## Links

- Website: [jourdanlabs.com](https://jourdanlabs.com)
- Methodology repo: [github.com/jourdanlabs/methodology](https://github.com/jourdanlabs/methodology)
- Contact: leland@jourdanlabs.com
