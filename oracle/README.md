# ORACLE — Factual Claim Verification

**Task:** Verify factual claims against a sealed knowledge base with honest refusal  
**Headline result:** 51% accuracy vs 31% (CONFIDENT_ALWAYS) and 25% (NAIVE_KEYWORD)  
**Corpus:** 200 claims · 5 domains · 3 verdict types  
**Domain:** Factual verification, knowledge grounding, regulated decision support

---

## Quick results

| System | Accuracy | Macro F1 | Refusal Rate |
|--------|----------|----------|--------------|
| **ORACLE v0.1 (COSMIC)** | **0.5100** | **0.3097** | **0.6750** |
| CONFIDENT_ALWAYS (baseline) | 0.3100 | 0.1578 | 0.0000 |
| NAIVE_KEYWORD (baseline) | 0.2500 | 0.1333 | 0.0000 |

**Corpus SHA-256:** `cd5de198497a5cf09e372aa99745cac940c774b4d212da70902d382a71911ad2`  
**Generated:** 2026-04-23T07:19:10Z

---

## What this benchmark tests

Can a deterministic pipeline verify factual claims with precision confidence, and *refuse* to answer when evidence is insufficient — rather than guessing confidently and being wrong?

ORACLE uses a 6-stage pipeline (CLAIM DECOMPOSITION → NOVA → ECLIPSE → PULSAR → LUNA → AURORA) against a curated knowledge base of ~100 facts. When AURORA's aggregate confidence falls below 0.70, it emits REFUSED instead of a verdict. REFUSED on an UNSUPPORTED-gold claim counts as correct.

The two baselines have 0% refusal rate. ORACLE refuses on 67.5% of claims — and is correct more often because of it.

---

## Per-verdict breakdown (ORACLE v0.1)

| Verdict | Precision | Recall | F1 | TP | FP | FN |
|---------|-----------|--------|----|----|----|----|
| VERIFIED | 0.7593 | 0.6613 | 0.7069 | 41 | 13 | 21 |
| REFUTED | 1.0000 | 0.1250 | 0.2222 | 11 | 0 | 77 |
| UNSUPPORTED | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 0 |

---

## Per-domain accuracy (ORACLE v0.1)

| Domain | Total | Correct | Accuracy |
|--------|-------|---------|----------|
| science | 53 | 32 | 0.6038 |
| history | 48 | 28 | 0.5833 |
| general | 50 | 29 | 0.5800 |
| technology | 33 | 11 | 0.3333 |
| geography | 16 | 2 | 0.1250 |

---

## Reproduce

```bash
pip install -r requirements.txt
python scoring/verify_corpus.py
python scoring/score.py --predictions baselines/confident_always.jsonl   # baseline
python scoring/score.py --predictions baselines/naive_keyword.jsonl       # baseline
COSMIC_API_KEY=your_key python pipeline/run.py
python scoring/score.py --predictions pipeline/outputs/predictions.jsonl  # COSMIC
```

---

## Known limitations

- **Small KB (v0.1):** ~100 curated facts. REFUTED recall is 12.5% — high precision when it fires, but refuses on most REFUTED claims. KB expansion is the primary lever.
- **Geography accuracy: 12.5%:** Thin geographic KB coverage. Almost universally refused or misclassified.
- **v0.1 baseline:** Architecture is proven; accuracy reflects KB size, not pipeline quality. v0.2 targets KB expansion and REFUTED recall.

Full limitations: [GAPS.md](./GAPS.md)

---

## Corpus composition

| Verdict | Count |
|---------|-------|
| VERIFIED | 62 |
| REFUTED | 88 |
| UNSUPPORTED | 50 |
| **Total** | **200** |

---

## Data licensing

Claims corpus: original dataset, CC BY 4.0.  
Scoring harness: Apache 2.0.

---

## Links

- [Website writeup](https://jourdanlabs.com/research/oracle)
- [Request evaluation API](mailto:leland@jourdanlabs.com?subject=COSMIC%20Evaluation%20API%20Key%20—%20ORACLE)
