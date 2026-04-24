# CITADEL — Known Limitations and Gaps

This document lists known issues, systematic failures, and structural limitations.
It is a first-class part of the benchmark methodology — not a footnote.

---

## Class A: Normalization Issues (FIXED in E.1)

**Status:** Fixed in Checkpoint E.1.

The `_INLINE_JUR` regex failed on `(a [State] [entity-type])` patterns — e.g., `(a Delaware corporation)`.
The article `a` before the state name prevented the pattern from firing, leaving jurisdiction descriptors
in the normalized key. Result: keys like `absolutetotalcareasouthcarolina` instead of `absolutetotalcare`.

Also fixed: `_SKIP` filter missed `"Subsidiaries of Registrant"` (plural) and the SEC exemption
disclaimer string (~220 characters).

---

## Class B: Silent Extraction Failures (FIXED in E.2)

**Status:** Fixed in Checkpoint E.2.

The session 4 Exhibit 21 document finder returned `None` for 24% of valid 10-K filings (39 of 160 entities).
The root cause: the ad-hoc session 4 script used a single-level fallback; the canonical 3-fallback finder
(JSON index → HTML index text scan → HTML table row scan) was only in the reference implementation.

Fixed by porting the canonical finder into the production reconstruction pipeline.

---

## Class C: Structural Limitations (NOT FIXABLE without new data sources)

### C1: Abbreviated Exhibit 21 (SEC Rule 601(b)(21)(ii))

Some large companies file abbreviated Exhibit 21 lists disclosing only "significant subsidiaries."
The reconstruction correctly reproduces this short list; the ground truth was assembled from a more
comprehensive source. This is a data source limitation, not a pipeline bug.

**Affected entities (confirmed):**

| Entity | GT | Exhibit 21 sub count | Notes |
|--------|-----|----------------------|-------|
| UnitedHealth | 1,966 | 10 | SEC exemption active; only major operating divisions listed |
| Lithia Motors | 558 | 1 | Abbreviated |
| Group 1 Automotive | 285 | 1 | Abbreviated |

### C2: EDGAR Document Not Found, GLEIF-Only Fallback

Entities where `edgar_available: false` but GLEIF returned a small number of LEI-registered direct children.
These entities show high precision / near-zero recall — all GLEIF entries match GT, but GLEIF coverage
is typically 1–15 entries versus hundreds in the GT.

**Affected entities (confirmed):**

| Entity | GT | Pred | TP | Source |
|--------|-----|------|-----|--------|
| CVS Health | 445 | 14 | 10 | GLEIF only (15 children) |
| Duke Energy | 174 | 4 | 4 | GLEIF/SAM only |
| AvalonBay | 602 | 8 | 8 | GLEIF only |

**Fix path:** Improve Exhibit 21 document finder (same as Class B) — once the exhibit is found,
these entities shift from GLEIF-only to EDGAR-complete.

---

## Systematic Zero-TP Entities (42 total, as of E.2)

All entities with ≥3 GT relationships and 0 TP after Checkpoint E.2:

| Entity | CIK | GT Count | Root Cause |
|--------|-----|----------|------------|
| HCA Healthcare | 0000860730 | 2,578 | C1 (PDF embed or non-standard format) |
| HUMANA | 0000049071 | 272 | C1 |
| TransDigm Group | 0001260221 | 193 | C1 |
| KROGER | 0000056873 | 155 | C1 |
| FIS | 0001136893 | 153 | C1 |
| H.B. Fuller | 0000039368 | 127 | C1 |
| Nasdaq | 0001120193 | 117 | C1 |
| Mack-Cali Realty | 0001067063 | 96 | C1 (REIT) |
| AptarGroup | 0000896622 | 90 | C1 |
| Albemarle | 0000915913 | 87 | C1 |
| Sensient Technologies | 0000310142 | 56 | C1 |
| Reliance Steel & Aluminum | 0000861884 | 50 | C1 |
| Daseke | 0001642453 | 48 | C1 |
| Host Hotels & Resorts | 0001070750 | 43 | C1 (REIT) |
| FleetCor Technologies | 0001175454 | 35 | C1 |
| Applied Industrial Technologies | 0000109563 | 31 | C1 |
| MoneyGram International | 0001273931 | 27 | C1 |
| Vanguard Group | 0000005981 | 24 | Vanguard files minimal public disclosures |
| Vistra Energy | 0001692819 | 24 | C1 |
| GameStop | 0001326380 | 21 | C1 |
| Okta | 0001660134 | 21 | C1 |
| Olympic Steel | 0000917470 | 17 | C1 |
| CACI International | 0000016058 | 16 | C1 |
| Pactiv Evergreen | 0001527508 | 16 | C1 |
| Essential Utilities | 0000078128 | 14 | C1 |
| Innospec | 0001054905 | 13 | C1 |
| Publix Super Markets | 0000081061 | 12 | Privately held; minimal public disclosure |
| AllianceBernstein Holding | 0000825313 | 12 | C1 |
| DT Midstream | 0001842022 | 12 | C1 |
| J.B. Hunt Transport Services | 0000728535 | 7 | C1 |
| ATI | 0001018963 | 7 | C1 |
| NEXTERA ENERGY | 0000753308 | 5 | C1 |
| Granite Construction | 0000861459 | 4 | C1 |
| WALMART | 0000104169 | 5 | Preds=17; GT=5; precision issue, normalization |
| TJX Companies | 0000109198 | 5 | Preds=98; GT=5; significant over-extraction |
| TARGET | 0000027419 | 3 | C1 |
| Quaker Chemical | 0000081362 | 114 | C1/C2 (3 preds, 0 TP) |
| Penske Automotive Group | 0001019849 | 6 | GT normalization artifact (EU dealership formats) |
| Regions Financial | 0001281761 | 50 | GT contains empty-string nk entries (GT artifact) |
| LPL Financial Holdings | 0001397911 | 10 | 1 pred, 0 TP |
| MARATHON PETROLEUM | 0001510295 | 36 | 4 preds, 1 TP (F1=0.050) |
| Affiliated Managers Group | 0001004434 | 155 | 6 preds, 4 TP (F1=0.050) |

---

## What a peer reviewer would scrutinize

1. **Ground truth assembled from same source as reconstruction:** Both GT and reconstruction use EDGAR Exhibit 21. Off-EDGAR data (proxy disclosures, prior-year filings) not incorporated. F1 may be optimistic relative to a richer ground truth.

2. **Penske and Regions Financial GT quality:** Both entities have suspected GT normalization artifacts. GT quality is reported honestly but not resolved in this checkpoint.

3. **BCa bootstrap confidence intervals:** Wide CI at entity level ([0.5282–0.6740]) reflects genuine variance in the 342-entity corpus. The population-level number (0.6161) is the reliable figure.

4. **Coverage ceiling:** 42 systematic zero-TP entities represent a hard ceiling at approximately F1 0.62–0.65 without new data sources. Checkpoint F will address Class C2 (GLEIF-only fallback) by improving document finding; Class C1 (PDF embeds, abbreviated exhibits) requires data acquisition.
