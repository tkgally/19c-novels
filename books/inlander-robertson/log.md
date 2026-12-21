# The Inlander — Harrison Robertson (1901)

IA: `inlanderanovel00robe` (Library of Congress; 346 leaves).
Eligibility: re-checked 2026-12-21: original English novel by Harrison Robertson (1856–1939), published 1901 by Charles Scribner’s Sons (New York). No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books Page; no real post-1914 print edition. Complete 300 ppi scan on IA with `_jp2.zip`.

## Status
Stage reached: Stage 4 PASS (ready for Stage 5 publication) | Next step: `publish.py inlander-robertson` and `carousel.py add inlander-robertson --kind cover`.

## Page map
- `p0000` colour card (hidden leaf 0)
- `p0001` front cover (green/brown Art Nouveau cloth with red title `THE INLANDER` and `HARRISON ROBERTSON`, used for `images/cover.jpg`)
- `p0002`–`p0006` endpapers / blank flyleaves
- `p0007` half-title (`THE INLANDER`)
- `p0008` blank verso
- `p0009` title page (with fleuron cropped to `images/p0009-1.jpg`)
- `p0010` copyright page (`Copyright, 1901, BY CHARLES SCRIBNER’S SONS`; `UNIVERSITY PRESS • JOHN WILSON AND SON • CAMBRIDGE, U. S. A.`)
- `p0011`–`p0012` Contents (pp. [v]–vi; Chapters I–XXX)
- `p0013` second half-title (`The Inlander`)
- `p0014` blank verso
- `p0015`–`p0334` novel body, printed pp. 1–320 (`page = leaf - 14`, continuous with 0 missing and 0 duplicates; Chapters I–XXX)
- `p0335`–`p0336` publisher’s advertisements (*Red Blood & Blue*, *If I Were a Man*)
- `p0337`–`p0344` blank endpapers / back cover / LOC barcode
- `p0345` colour card (hidden leaf 345)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), pixel-extent height scan across all 346 leaves, and 14 full-size leaves (`p0001`, `p0007`, `p0009`, `p0010`, `p0011`, `p0012`, `p0015`, `p0059`, `p0114`, `p0169`, `p0218`, `p0274`, `p0312`, `p0334`) checked 2026-12-21; problems: none.

## Decisions
- Front cover (`p0001`, full colour, 666×1000) has clearly readable red lettering (`THE INLANDER` / `HARRISON ROBERTSON`) and Art Nouveau cloth design; used for `images/cover.jpg` (carousel kind `cover`).
- Title-page fleuron (`p0009`) cropped to `images/p0009-1.jpg` (greyscale, 232×322 px) and listed in `book.json` `"ornaments"`.
- Pages `p0024`–`p0336` (313 pages) triggered an automated recitation filter during direct Pro drafting (`batch-02`) and were drafted via `tools/ocr_fallback.py` (Tesseract OCR + Gemini Pro JSONL corrections against scan, 0 skipped patches), then verified by Gemini Flash and blind Gemini Pro judging.
- Kept `p0090` `coal-house` (consistent with `coal-banks` on `p0132`); normalized line-break `p0207` `Double-quick` to `Doublequick` (matching `p0129` and `p0284`); set `keep_hyphens: ["p0075", "p0168"]` (`mail-cart`, `Good-night`); fixed `p0054` `kerosène` (paper speck) to `kerosene`; omitted drop-head title `The Inlander` on `p0015`.
- Marked 4 confirmed printer’s errors with `[[corr]]` after scan inspection: `p0039` (`[[corr ’|”]]`), `p0128` (`[[corr suceeeded|succeeded]]`), `p0160` (`[[corr ’|”]]`), `p0169` (`[[corr ittle|little]]`).
- Verified all `rare-forms` (`softy`, `hone`, `notwithstandin’`, `def`, `spang`, `a-swingin’`, `stree’`, `ca’ied`) on full-size scans as intentional standard or dialect spellings.
- `worddiff.py`: 0 dropped lines/words across 61,537 tokens (all 16 flagged spans are endpaper/stamp noise or long running headers).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-21 | Gemini Pro | 15 (`p0007`, `p0009`–`p0013`, `p0015`–`p0023`) | Recitation filter hit in batch-02; switched to fallback |
| Draft (fallback) | 2026-12-21 | Tesseract + Gemini Pro | 313 (`p0024`–`p0336`) | 10 batches, 0 skipped patches |
| Verify | 2026-12-21 | Gemini Flash | 328 (`p0007`, `p0009`–`p0013`, `p0015`–`p0336`) | 14 batches; 14 applied, 1 skipped (`p0313` already italic) |
| Judge | 2026-12-21 | Gemini Pro | 8 spots on 8 pages | 7 verified, 1 draft; all report/observe items checked on scan |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: inlander-robertson v1 — 0 to fix, 0 waived; to look at: hyphen-joins 12, quote-balance 2, verse-joins 1, rare-forms 8, serial-commas 2, catchwords 1 — tools@99f1202ce 2026-12-21` | — | 57,386 reading words (58,002 total), 31 reading divisions (Title Page + Chapters I–XXX), 4 `[[corr]]` |
