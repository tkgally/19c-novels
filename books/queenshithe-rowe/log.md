# Queenshithe — Henrietta Gould Rowe (1895)

IA: `queenshitheanove00rowe` (Library of Congress; 196 leaves; offset 0).
Eligibility: re-checked 2027-01-01; `check_duplicate.py --ia queenshitheanove00rowe` PASS (0 matches >= 10.0% across 416 published novels; highest `baron-stiegel-stine`: 0.01% (7/47022 shared 8-word sequences)).
`_scandata.xml` `addToAccessFormats="false"`: `[0, 195]`.

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS) | Next step: `@publisher` to publish

## Page map
- `p0000`: colour card (`addToAccessFormats="false"`)
- `p0001`: front cover (cloth, floral border, "QUEENSHITHE / HENRIETTA G. ROWE.") — used for `images/cover.jpg` (726×1000)
- `p0002`: inside front cover with Library of Congress bookplate
- `p0003`–`p0007`: blank endpapers / flyleaves
- `p0008`: "By the same author" box ("Re-told Tales of the Hills and Shores of Maine") (`reading: false`)
- `p0009`: title page (`QUEENSHITHE / BY / HENRIETTA G. ROWE / ... / BUFFALO / CHARLES WELLS MOULTON / 1895`) with publisher's device cropped to `images/p0009-1.jpg` (491×538)
- `p0010`: copyright page (`COPYRIGHT BY / MRS. HENRIETTA G. ROWE. / 1895.`) (`reading: false`)
- `p0011`: `CONTENTS.` (Chapters I–X, pp. 9–167) (`kind: "contents"`)
- `p0012`: blank verso
- `p0013`–`p0188`: body text, printed pp. 9–184 (Chapter I starts on `p0013` = p. 9; Chapter X ends on `p0188` = p. 184 with `THE END.`)
- `p0189`–`p0193`: blank endpapers / flyleaves
- `p0194`: inside back cover with barcode
- `p0195`: colour card (`addToAccessFormats="false"`)

Scan check: all 5 contact sheets (`sheet-01.jpg`–`sheet-05.jpg`) and 12 full-size leaves (`p0001`, `p0008`, `p0009`, `p0010`, `p0011`, `p0013`, `p0045`, `p0063`, `p0083`, `p0111`, `p0148`, `p0188`) checked 2027-01-01; image dimensions uniform (`w=1166..1308`, `h=1800`, only cover `p0001` wider); zero page-number gaps; no missing, duplicated, clipped, or torn pages.

## Decisions
- Cover: `p0001` (front cover) in full colour — title and author clearly readable with floral border.
- Publisher's device on `p0009` cropped to `images/p0009-1.jpg` (491×538, visually verified with `view_file`).
- Transcribed page range: `p0008`–`p0188` (181 pages; `p0012` is `[[blank]]`; `p0000`–`p0007` and `p0189`–`p0195` are colour cards, outer covers, paste-downs, and blank endpapers).
- `source.hidden_leaves`: strictly `[0, 195]` per IA `_scandata.xml`.
- Recitation fallback: `p0013`–`p0018` and `p0033`–`p0042` hit automated recitation-filter refusals during direct Gemini Pro drafting, so `p0013`–`p0188` (176 pages) were drafted via parallel `OMP_THREAD_LIMIT=1` Tesseract OCR (`84.0s`) + 6 Gemini Pro JSONL correction tasks (`ocr_fallback.py`).
- Chapter openings: all 10 chapters use two-line drop capitals followed by full capitals; standardized all 10 to full capitals (`“WELL`, `WHAT`, `THAT`, `SOMEWHAT`, `DURING`, `THE`, `“THE`, `AT`, `“OH`, `“WELL`).
- Verified compositor errors marked `[[corr printed|corrected]]` on magnified crops: `forsee` (`p0028`), missing `”` after `fun,` (`p0052`), `remonstance` and doubled `the the` (`p0059`), `myrads` and `listfess` (`p0062`), `hurricdly` (`p0071`), wrong-sort `1ittle` (`p0080`), `linng` (`p0091`), `world. that` (`p0098`), `sne` (`p0116`), broken single quote `Seems to me,’` (`p0144`), `myterious` (`p0152`), wrong-sort `aᴅout` (`p0158`), `rougish` (`p0168`), missing apostrophe `fr` (`p0171`). Dialect/intentional spellings kept unmarked.
- `worddiff.py` against `queenshitheanove00rowe_djvu.txt`: `djvu=47277 ours=46393 flagged=9` (0 dropped body lines; all 9 flagged items are running heads, table of contents, or cover/bookplate OCR noise).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2027-01-01 | Gemini Pro | `p0008`–`p0012` | Front matter + blank verso; `batch-01`/`batch-02` hit recitation filter on body pages |
| Draft (fallback) | 2027-01-01 | Tesseract + Gemini Pro | `p0013`–`p0188` | 176 pages via 6 JSONL correction tasks; 5 skipped patches checked (`p0156` fixed `us ’ll` & `<i>ruther</i>`) |
| Verify | 2027-01-01 | Gemini Flash | `p0008`–`p0188` | 181/181 pages, 23 corrections (7 words, 8 markup, 8 punctuation), 1 skipped (`p0104`), 0 length outliers |
| Judge | 2027-01-01 | Gemini Pro (blind A/B) | 13 pages (15 spots) | `verified: 10, draft: 5`; all low/medium spots checked on magnified scan crops |
| Spot-reads & fixes | 2027-01-01 | Main session (crops) | 17+ pages | 5 unjudged markup edits (`p0050` restored space), rare-forms, `lowercase-after-stop`, chapter openings |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: queenshithe-rowe v1 — 0 to fix, 0 waived; to look at: quote-balance 11, rare-forms 19, serial-commas 5 — tools@ceaabf050 2027-01-01` | — | First publication; `ocr_fallback.py` used on `p0013`–`p0188`. |
