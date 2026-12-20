# The Precipitate Choice — Anonymous (1772)

IA: `bim_eighteenth-century_the-precipitate-choice-_lady_1772_1` (Vol. I, 223 leaves, `p0000`–`p0222`) and `bim_eighteenth-century_the-precipitate-choice-_lady_1772_2` (Vol. II, 197 leaves, `p1000`–`p1196`), digitized from British Museum copy (`12612 df 17`, `IA40310718-06`).
Eligibility: 1772 English epistolary novel ("By a Lady"), 2 volumes, complete BIM scans on IA (`_jp2.zip`), no free digital reading edition or post-1914 print edition.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, HTML preview verified, ready to publish) | Next step: `tools/publish.py precipitate-choice-anon` by coordinator.

## Page map
- **Volume I (`p0000`–`p0222`, 223 leaves):**
  - `p0000` half-title · `p0001` blank verso (`[[blank]]`) · `p0002` title page · `p0003` blank verso (`[[blank]]`)
  - `p0004`–`p0222` text, Letters I–XXI, printed pp. [1]–219 (`leaf - 3 = printed page`, ending `THE END OF VOL. I.` on `p0222`).
- **Volume II (`p1000`–`p1196`, 197 leaves):**
  - `p1000`–`p1001` duplicate scans of circulating-library bookplate (`No. 110 / J. G. Goodwyn`, excluded from transcription)
  - `p1002` half-title · `p1003` blank verso (`[[blank]]`) · `p1004` title page · `p1005` blank verso (`[[blank]]`)
  - `p1006`–`p1189` text, Letters I–XXIV, printed pp. [1]–184 (`leaf - 1005 = printed page`, ending `FINIS.` on `p1189`)
  - `p1190`–`p1196` publisher’s advertisements (7 pp., T. and B. Jones / *The Voyages and Adventures of the Chevalier Dupont*).
- **Transcribed leaf ranges (`0,2,4-222,1002,1004,1006-1196`):** 414 transcribed leaves + 4 blank verso files (`p0001`, `p0003`, `p1003`, `p1005`) = 418 page files (48 reading divisions: Title Page, Volume I + Letters I–XXI, Volume II + Letters I–XXIV; 3 JSON-only divisions: Vol. I half-title, Vol. II front matter, rear publisher’s advertisements; 39,657 reading words).
- **Scan check (2026-12-20):** All 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), 16 full-size leaves across both volumes (`p0000`, `p0002`, `p0004`, `p0040`, `p0063`, `p0120`, `p0221`, `p0222`, `p1002`, `p1004`, `p1006`, `p1066`, `p1081`, `p1150`, `p1189`, `p1190`), `_scandata.xml` (0 `Delete` leaves), and a PIL dimension/ink-extent scan across all 420 leaves (0 dimension outliers, 0 short/torn pages) verified. Note: IA’s `_scandata.xml` mis-assigned automated page numbers at the end of Vol. I (`213, 213, 214, 215, 216`), but visual inspection confirms printed pages run continuously 213–219 (`p0216`–`p0222`) with 0 missing, duplicated, clipped, or unreadable pages.

## Decisions
- Eighteenth-century printing with long `ſ`, running titles, printer’s signatures, and bottom-right catchwords; modernized long `ſ` to `s` and omitted running titles, signatures, and catchwords.
- No outer cover in scan; `images/cover.jpg` (581×1000 px) cropped from `--full` leaf `p0002` (Vol. I title page). No interior illustrations (stock printer’s-flower rules on `p0000` omitted).
- Publisher on both title pages is `T. and B. Jones` (London, 1772).
- Direct Pro drafting hit recitation blocks after 74 pages; remaining 340 pages drafted via `tools/ocr_fallback.py` (local `tesseract` + Gemini Pro JSONL corrections, 0 skipped patches after fixing 10 minor find-string mismatches) and recorded in `draft/fallback.json` and `book.json` `notes_on_text`.
- All 45 letter openings normalized to full capitals (`NOW`, `YES`, `HARDLY`, etc.) matching the 1772 drop-cap + full-capitals typography.
- `keep_hyphens: ["p0129"]` (`free-agent`).
- **8 scan-verified `[[corr]]` printer’s errors:** `p0055` (`contenance`→`countenance`), `p0063` (`Leteer`→`Letter` in `# Letter VII.`), `p0156` (`beauty`→`beauty.`), `p0164` (`Week`→`Weak`), `p0190` (`my-`→`myself`, compositor omitted `self` at top of p. 188 despite catchword `self`), `p0200` (`Marmontll`→`Marmontel`), `p1189` (`Chrisstians`→`Christians`, `C<sc>aarles</sc>`→`C<sc>harles</sc>`).
- Verified all 19 `rare-forms`, 2 `quote-balance`, 2 `accents`, 1 `catchwords` (`p1186`→`p1187` genuine repeated `farewel,`), and `worddiff.py` (0 dropped lines across both volumes) against scans.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-20 | Gemini Pro | 74 | Direct Pro drafting before systematic recitation blocks |
| Draft (fallback) | 2026-12-20 | Tesseract + Gemini Pro | 340 | `ocr_fallback.py` (10 tasks, 0 skipped patches after fixing 10 find-string mismatches); 414/414 complete; 30 files normalized |
| Verify | 2026-12-20 | Gemini Flash | 414 | 17 batches; 66 corrections applied, 0 skipped; 3 unjudged markup/`[[cont]]` edits (`p0041`, `p0048`, `p1045`) verified on scan |
| Blind judge | 2026-12-20 | Gemini Pro | 26 | 26 spots on 26 pages (`verified: 17`, `draft: 9`); all 14 `judge/report.txt` items verified on scans (fixed `p0016` `necesfary`→`necessary`, `p0091` catchword `Adieu!`, `p0219` `received,` comma) |
| Stage 4 QA | 2026-12-20 | Gemini + tools | 418 | Long-`ſ` `f↔s` sweep, `worddiff.py` (both vols, 0 dropped lines), 8 `[[corr]]` marked on zoomed crops, 2 kept catchwords removed (`p0157`, `p1023`), 25 letter openings normalized, HTML preview verified, `preflight.py` PASS |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-20 | `preflight PASS: precipitate-choice-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 13, folios 1, quote-balance 2, accents 2, rare-forms 19, catchwords 1 — tools@a8591a695 2026-12-20` | — | Ready to publish (`epubcheck` 0/0/0, LibreOffice ODT ok) |
