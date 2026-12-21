# The Martyred Fool — David Christie Murray (1895)

IA: `martyredfoolnove00murr` (University of California Libraries / CDL; 286 scan leaves, 284 access images).
Eligibility: re-checked 2026-12-21: Rule 1: complete 400 ppi CDL scan on IA with `_jp2.zip` (continuous pp. 1–265 with 0 gaps, 0 missing/duplicated/clipped/torn text pages, ends “THE END” on p. 265). Rule 2: original English novel published in 1895 (New York: Harper & Brothers; copyright 1894; by David Christie Murray, 1847–1907). Rule 3: no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books Page. Rule 4: no post-1914 trade or scholarly print edition found (only 1895 edition and modern POD scan replicas). Rule 5: published before 1914.

## Status
Stage reached: Stage 4 complete — READY TO PUBLISH | Next step: `tools/publish.py martyred-fool-murray` and `tools/carousel.py add martyred-fool-murray --kind cover`

## Page map
- `p0000`: scan backdrop (Delete, `access=false`)
- `p0001`: front cover (*THE MARTYRED FOOL / DAVID CHRISTIE MURRAY*, cloth cover with bomb/sunburst emblem)
- `p0002`: front pastedown / blank endpaper
- `p0003`: front flyleaf (manuscript ownership inscription, “Jan 14/97”)
- `p0004`: blank verso of flyleaf
- `p0005`: title page (*THE MARTYRED FOOL / A Novel / BY / DAVID CHRISTIE MURRAY / ... / NEW YORK / HARPER & BROTHERS PUBLISHERS / 1895*, with Harper & Brothers torch device `images/p0005-1.jpg`)
- `p0006`: copyright page (“Copyright, 1894, by HARPER & BROTHERS. / All rights reserved.”)
- `p0007`: contents page (*CONTENTS*: Book First, The Sowing of the Seed, p. 1; Book Second, The Reaping of the Harvest, p. 117)
- `p0008`: blank verso of contents (`[[blank]]`)
- `p0009`–`p0124`: Book First (*The Sowing of the Seed*), printed pp. 1–116 (10 chapters: Ch. I `p0009` p. 1, Ch. II `p0020` p. 12, Ch. III `p0032` p. 24, Ch. IV `p0044` p. 36, Ch. V `p0056` p. 48, Ch. VI `p0067` p. 59, Ch. VII `p0079` p. 71, Ch. VIII `p0091` p. 83, Ch. IX `p0103` p. 95, Ch. X `p0116` p. 108)
- `p0125`–`p0273`: Book Second (*The Reaping of the Harvest*), printed pp. 117–265 (12 chapters: Ch. I `p0125` p. 117, Ch. II `p0139` p. 131, Ch. III `p0154` p. 146, Ch. IV `p0169` p. 161, Ch. V `p0180` p. 172, Ch. VI `p0194` p. 186, Ch. VII `p0208` p. 200, Ch. VIII `p0222` p. 214, Ch. IX `p0234` p. 226, Ch. X `p0245` p. 237, Ch. XI `p0257` p. 249, Ch. XII `p0265` p. 257; ends “THE END” on `p0273` p. 265)
- `p0274`: blank verso of p. 265
- `p0275`–`p0277`: publisher’s advertisements (*By David Christie Murray*, *William Black’s Novels*, etc.)
- `p0278`–`p0279`: rear endpaper and UCSB library bookplate/barcode
- `p0280`: rear cover
- `p0281`–`p0285`: scan backdrop, colour cards, white cards (`access=false`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), ink-extent scan across all 286 leaves, and 14 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0009`, `p0045`, `p0085`, `p0125`, `p0126`, `p0169`, `p0208`, `p0245`, `p0265`, `p0273`) checked 2026-12-21; problems: none (continuous printed pp. 1–265, sharp 400 ppi scan, no missing, duplicated, clipped, or torn text pages).

## Decisions
- Transcription range: `p0005`–`p0273` (269 page files including blank verso `p0008.txt`; 268 transcribed pages: title page `p0005`, copyright `p0006`, contents `p0007`, body `p0009`–`p0273`).
- Cover image: `images/cover.jpg` (643×1000 px, cropped from full-colour front cloth cover `p0001`, visually verified). Carousel kind: `cover`.
- Title-page publisher device: `images/p0005-1.jpg` (335×424 px, cropped from Harper & Brothers torch emblem on `p0005`, visually verified).
- Omitted drop-head title `THE MARTYRED FOOL` above `# Book First` on `p0009`.
- `keep_hyphens`: `["p0133"]` (`book-rest` at `p0132`→`p0133` page break).
- Six scan-verified original printer’s errors marked `[[corr printed|corrected]]`:
  - `p0045` (p. 37): `child’so riginal` → `child’s original`
  - `p0060` (p. 52): `be` → `he`
  - `p0200` (p. 192): `fancied,` → `fancied.`
  - `p0251` (p. 243): `outlines,` → `outlines.`
  - `p0255` (p. 247): `distictness` → `distinctness`
  - `p0261` (p. 253): `Christmas,` → `Christmas.`
- Two scan-verified OCR dust-speck errors fixed: `p0047` `hád` → `had`; `p0079` `might. very` → `might very`.
- All 14 remaining `rare-forms` (Welsh/Scottish/colloquial dialect `drownd`, `’undred`, `apusing`, `riting-stick`, `prings`, `hass`, `hanked`, `reaty`, `fulfillin’`, `maddenin’`; bird `shrike`; French `varie`, `hein`; foundry `duct`), `accents` (`escapé`, `hôtel`, `mère`, `à`, `nôtre`), `judge/report.txt` items (`p0023` `fore-finger`, `p0162` `made up a number`), and `p0264` `[[cont]]` verified on magnified scan crops and kept as printed.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (prep) | 2026-12-21 | — | 286 leaves (268 to transcribe) | IA fetch, prep, visual check, Drive cache (`1EKpzyzgvUuSlOpKAMztkwxNHwPLK06uR`), crops, draft batches prepared |
| Stage 2 (draft) | 2026-12-21 | Gemini Pro + `ocr_fallback.py` | 268 (`p0005`–`p0007` direct; `p0009`–`p0273` fallback) | 0 skipped patches after fixing 12 `.corr` files; unwrapped prose wraps; `check-draft` 268/268; normalized |
| Stage 3 (verify + judge) | 2026-12-21 | Gemini Flash + blind Gemini Pro | 268 | Flash verify 268/268, 35 corrections, 0 skipped; blind Pro judge 14/14 (11 verified, 3 draft) |
| Stage 4 (spot-reads + preflight) | 2026-12-21 | — | 269 (`p0005`–`p0273`) | Checked all 6 judge report items + `p0264` + 18 preflight `look` items on magnified crops; `worddiff.py` 83,856 words (0 dropped lines/sentences); HTML check in `/tmp/novels/martyred-fool-murray/html_check`; `preflight PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: martyred-fool-murray v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, accents 5, rare-forms 14, serial-commas 2, catchwords 2 — tools@0646e5a12 2026-12-21` | — | Ready to publish (83,856 words, 6 `[[corr]]`, 25 reading divisions) |
