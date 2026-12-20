# The Precipitate Choice — Anonymous (1772)

IA: `bim_eighteenth-century_the-precipitate-choice-_lady_1772_1` (Vol. I, 223 leaves, `p0000`–`p0222`) and `bim_eighteenth-century_the-precipitate-choice-_lady_1772_2` (Vol. II, 197 leaves, `p1000`–`p1196`), digitized from British Museum copy (`12612 df 17`, `IA40310718-06`).
Eligibility: 1772 English epistolary novel ("By a Lady"), 2 volumes, complete BIM scans on IA (`_jp2.zip`), no free digital reading edition or post-1914 print edition.

## Status
Stage reached: Stage 2a (draft complete: 74 direct Pro + 340 Tesseract/Pro fallback = 414/414 pages, normalized; 17 Flash verify batches prepared) | Next step: Flash second-pass proofreading.

## Page map
- **Volume I (`p0000`–`p0222`, 223 leaves):**
  - `p0000` half-title · `p0001` blank verso · `p0002` title page · `p0003` blank verso
  - `p0004`–`p0222` text, Letters I–XXI, printed pp. [1]–219 (`leaf - 3 = printed page`, ending `THE END OF VOL. I.` on `p0222`).
- **Volume II (`p1000`–`p1196`, 197 leaves):**
  - `p1000`–`p1001` duplicate scans of circulating-library bookplate (`No. 110 / J. G. Goodwyn`, excluded from transcription)
  - `p1002` half-title · `p1003` blank verso · `p1004` title page · `p1005` blank verso
  - `p1006`–`p1189` text, Letters I–XXIV, printed pp. [1]–184 (`leaf - 1005 = printed page`, ending `FINIS.` on `p1189`)
  - `p1190`–`p1196` publisher’s advertisements (7 pp., T. and B. Jones / *The Voyages and Adventures of the Chevalier Dupont*).
- **Transcribed leaf ranges (`0,2,4-222,1002,1004,1006-1196`):** 414 leaves (221 in Vol. I, 193 in Vol. II).
- **Scan check (2026-12-20):** All 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), 16 full-size leaves across both volumes (`p0000`, `p0002`, `p0004`, `p0040`, `p0063`, `p0120`, `p0221`, `p0222`, `p1002`, `p1004`, `p1006`, `p1066`, `p1081`, `p1150`, `p1189`, `p1190`), `_scandata.xml` (0 `Delete` leaves), and a PIL dimension/ink-extent scan across all 420 leaves (0 dimension outliers, 0 short/torn pages) verified. Note: IA’s `_scandata.xml` mis-assigned automated page numbers at the end of Vol. I (`213, 213, 214, 215, 216`), but visual inspection confirms printed pages run continuously 213–219 (`p0216`–`p0222`) with 0 missing, duplicated, clipped, or unreadable pages.

## Decisions
- Eighteenth-century printing with long `ſ`, running titles, printer’s signatures, and bottom-right catchwords; drafters must modernize long `ſ` to `s` and omit running titles, signatures, and catchwords.
- No outer cover in scan; `images/cover.jpg` cropped from `--full` leaf `p0002` (Vol. I title page). No interior illustrations.
- Publisher on both title pages is `T. and B. Jones` (London, 1772).
- Direct Pro drafting hit recitation blocks after 74 pages; remaining 340 pages drafted via `tools/ocr_fallback.py` (local `tesseract` + Gemini Pro JSONL corrections, 0 skipped patches after fixing 10 minor find-string mismatches) and recorded in `draft/fallback.json`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-20 | Gemini Pro | 74 | Direct Pro drafting before systematic recitation blocks |
| Draft (fallback) | 2026-12-20 | Tesseract + Gemini Pro | 340 | `ocr_fallback.py` (10 tasks, 0 skipped patches after fixing 10 find-string mismatches); 414/414 complete; 30 files normalized |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
