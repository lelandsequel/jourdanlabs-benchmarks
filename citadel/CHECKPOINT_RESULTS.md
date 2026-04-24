# CITADEL Checkpoint E.2 — Sealed Results

**Generated:** 2026-04-23  
**Base:** Checkpoint E.1 (Micro F1=0.5826)  
**Fix scope:** Class B — canonical 3-fallback Exhibit 21 document finder  
**Corpus:** `corpus/corpus_v1.jsonl` (E.2 version)  
**Ground truth SHA:** `4911f15899f4a9b6fa342de27470c828887569320b9c7f9da231d516e86cf54c` ✓ (verified)

---

## Cumulative Progress Chain

| Checkpoint | Micro F1 | Delta |
|------------|----------|-------|
| Checkpoint D (baseline) | 0.6025 | — |
| Checkpoint E (regression) | 0.5774 | −0.0251 |
| Checkpoint E.1 (Class A fix) | 0.5826 | +0.0052 |
| **Checkpoint E.2 (Class B fix)** | **0.6161** | **+0.0335** |

---

## Primary Metrics

| Metric | Value | 95% CI (BCa, B=2000) |
|--------|-------|----------------------|
| **Micro Precision** | 0.6523 | — |
| **Micro Recall** | 0.5836 | — |
| **Micro F1** | **0.6161** | [0.5282–0.6740] |
| **Macro Precision** | 0.5969 | — |
| **Macro Recall** | 0.6397 | — |
| **Macro F1** | **0.5936** | [0.5551–0.6251] |

**Total counts:** TP=23,999 | FP=12,791 | FN=17,120  
**Entity-scored count:** 342  
**Entities with ≥1 TP:** 290

---

## Corpus Integrity

| Metric | Value |
|--------|-------|
| Entities in corpus | 400 |
| Edge count (E.2) | 37,669 |
| DAG cycles | 0 — PASS |
| Corpus SHA-256 (E.2) | `a6a98dbb30794fb98413129c3a9855af2214f840b1a1fe74e5175485dab99d81` |

---

## Class B Fix Attribution

Total Micro F1 delta from Class B fix: **+0.0335**  
(Checkpoint E.1: 0.5826 → Checkpoint E.2: 0.6161)

Key entities recovered by porting the 3-fallback Exhibit 21 document finder:
- Abbott Laboratories: 0 TP → 234 TP (F1 0.000 → 0.544)
- Caterpillar: 0 TP → 261 TP (F1 0.000 → 0.696)
- Enterprise Products Partners: 0 TP → 158 TP (F1 0.000 → 0.843)
- Hanesbrands: 0 TP → 122 TP (F1 0.000 → 0.805)

---

## Systematic Zero-TP Entities (42 total)

42 entities scored with 0 TP despite having ground-truth relationships. Root causes documented in GAPS.md. Notable examples:

| Entity | GT Count | Root Cause |
|--------|----------|------------|
| HCA Healthcare | 2,578 | Class C1 — PDF/non-standard Exhibit 21 |
| HUMANA | 272 | Class C1 — structural |
| KROGER | 155 | Class C1 — structural |
| FIS | 153 | Class C1 — structural |

Full list in GAPS.md.

---

## Checkpoint E.1 — Class A Fix (archived)

**Generated:** 2026-04-22  
**Fix scope:** `_INLINE_JUR` regex + `_SKIP` plural + SEC disclaimer filter  
**Corpus SHA (E.1):** `66a54f8dc022bedadbcd8d53b4e84c112ac21457dec44a157a6954939dd98fbf`  
**Micro F1:** 0.5826 | **Macro F1:** 0.5439

Class A fix recovered Centene (240 GT, 189 TP, F1 0.783) and Charles Schwab.
Full per-entity breakdown available in internal records; summary published above.

---

## Checkpoint D (baseline)

**Generated:** 2026-04-21  
**Corpus SHA:** `b242a37a8c801db158bb8e313ce796c95dd883860fdf16c9b719b2489bf75dc1`  
**Ground truth SHA:** `4911f15899f4a9b6fa342de27470c828887569320b9c7f9da231d516e86cf54c` ✓  
**Micro F1:** 0.6025 | **Corpus:** 400 entities | 5 sessions of reconstruction (SAM.gov + EDGAR + GLEIF)
