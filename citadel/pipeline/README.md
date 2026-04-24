# CITADEL Pipeline Architecture

This directory contains the pipeline runner interface. Engine implementations are proprietary.

---

## Architecture

```
corpus/corpus_v1.jsonl (SHA-verified)
         ↓
      DOLOS          — Entity normalization (deterministic, no ML)
         ↓
      NOVA           — Exhibit 21 document retrieval (3-fallback finder)
         ↓
      ECLIPSE        — Normalization challenge: verify extracted nks against GT patterns
         ↓
      PULSAR         — Aggregation: merge EDGAR + GLEIF sources, resolve conflicts
         ↓
      AURORA         — Confidence gate: refuse extractions below confidence threshold
         ↓
   predictions.jsonl
         ↓
      LUNA           — SHA-chained audit log of this run
```

No LLM calls in this pipeline. All stages are deterministic.

## Public interface

```python
from cosmic import CitadelPipeline  # requires COSMIC_API_KEY

pipeline = CitadelPipeline(api_key=os.environ["COSMIC_API_KEY"])
predictions = pipeline.run(corpus_path="corpus/corpus_v1.jsonl")
pipeline.write_predictions(predictions, "pipeline/outputs/predictions.jsonl")
```

The `cosmic` package is proprietary. Request access: leland@jourdanlabs.com

## What is and is not in this repo

| Included | Not included |
|----------|-------------|
| Scoring harness (`scoring/`) | NOVA engine implementation |
| Baseline implementations (`baselines/`) | ECLIPSE engine implementation |
| Corpus + SHA seals (`corpus/`) | PULSAR aggregation logic |
| Pipeline interface (`pipeline/run.py`) | DOLOS normalization rules |
| Methodology writeup (`README.md`, `GAPS.md`) | AURORA threshold calibration |
