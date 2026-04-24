# CITADEL — Corporate Hierarchy Reconstruction

**Task:** Reconstruct corporate subsidiary hierarchies from SEC Exhibit 21 filings  
**Headline result:** Micro F1 = 0.6161 (Checkpoint E.2, sealed 2026-04-23)  
**Corpus:** 400 entities · 66,639 non-ambiguous ground truth relationships  
**Domain:** Financial compliance, corporate intelligence, regulatory reporting

---

## Quick results

| Checkpoint | Micro F1 | Delta | Notes |
|-----------|----------|-------|-------|
| D (baseline) | 0.6025 | — | Initial reconstruction, 5 sessions |
| E | 0.5774 | −0.0251 | Normalization regression introduced |
| E.1 | 0.5826 | +0.0052 | Class A parser fix |
| **E.2 (current)** | **0.6161** | **+0.0335** | Class B document finder port |

**Corpus SHA-256 (E.2):** `a6a98dbb30794fb98413129c3a9855af2214f840b1a1fe74e5175485dab99d81`  
**Ground truth SHA-256:** `4911f15899f4a9b6fa342de27470c828887569320b9c7f9da231d516e86cf54c`

---

## What this benchmark tests

Can a deterministic pipeline reconstruct the corporate subsidiary tree for a Fortune 500 company from public SEC filings — without LLM inference, without guessing, and with honest reporting of what it doesn't know?

Every US public company above a revenue threshold must file Exhibit 21 with their 10-K, listing significant subsidiaries. These filings are public via SEC EDGAR. The data is unstructured. CITADEL reconstructs the hierarchy from HTML tables, plain-text exhibits, and multi-fallback document finding.

The metric is Micro F1 on parent→subsidiary relationship extraction, compared against a SHA-sealed ground truth assembled from the same EDGAR source via an independent reference implementation.

---

## Checkpoint E.2 primary metrics

| Metric | Value | 95% CI (BCa, B=2000) |
|--------|-------|----------------------|
| Micro F1 | 0.6161 | [0.5282 – 0.6740] |
| Micro Precision | 0.6523 | — |
| Micro Recall | 0.5836 | — |
| Macro F1 | 0.5936 | [0.5551 – 0.6251] |
| Entities scored | 342 | of 400 in corpus |
| Entities with ≥1 TP | 290 | — |
| TP / FP / FN | 23,999 / 12,791 / 17,120 | — |

---

## Reproduce

```bash
# Install
pip install -r requirements.txt

# Verify corpus SHA
python scoring/verify_corpus.py

# Run baselines (no API key required)
python scoring/score.py --predictions baselines/gleif_only.jsonl

# Run full COSMIC pipeline (requires API key)
COSMIC_API_KEY=your_key python pipeline/run.py
python scoring/score.py --predictions pipeline/outputs/predictions.jsonl
```

See [REPRODUCIBILITY.md](./REPRODUCIBILITY.md) for full instructions.

---

## Known limitations (GAPS.md summary)

- **42 systematic zero-TP entities**: pipeline extracts 0 TPs despite ground-truth relationships existing. Documented in `GAPS.md`.
- **HCA Healthcare (2,578 GT relationships, 0 TP)**: Exhibit 21 is PDF-embedded or non-standard layout. Class C1 structural issue.
- **SEC Rule 601(b)(21)(ii)**: Companies filing abbreviated exhibits (significant subsidiaries only) will have correctly sparse corpus coverage that diverges from more comprehensive GT sources.
- **Coverage ceiling ~F1 0.62**: Class C structural issues are the ceiling without new data sources.

Full limitations: [GAPS.md](./GAPS.md)

---

## Methodology arc (transparent iteration)

CITADEL's improvement from Checkpoint D to E.2 shows three diagnostics identified by VANTAGE:

**Class A — Normalization mismatch (95% confidence):** `_INLINE_JUR` regex failed on `(a Delaware corporation)` patterns. Fixed in E.1.

**Class B — Silent extraction failure (88% confidence):** Session 4 document finder returned `None` for 24% of valid 10-K filings. Fixed in E.2 by porting the canonical 3-fallback finder.

**Class C — Under-extraction (structural, 75–80% confidence):** Abbreviated exhibits and REIT disclosure patterns. Not fixable without new data sources.

---

## Data licensing

- **Corpus data:** SEC EDGAR Exhibit 21 filings are public-domain government data (17 C.F.R. § 232.406). The reconstructed corpus is CC BY 4.0.
- **Ground truth:** Same source, same license.
- **Scoring harness:** Apache 2.0

---

## Links

- [Website writeup](https://jourdanlabs.com/research/citadel)
- [Methodology](https://jourdanlabs.com/methodology)
- [Request evaluation API](mailto:leland@jourdanlabs.com?subject=COSMIC%20Evaluation%20API%20Key%20—%20CITADEL)
