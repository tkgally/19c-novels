# Looking Around: A Novel — A. S. Roe (1865)

IA: `lookingaroundnov00roeaiala` (University of California Libraries; 324 leaves, numbered `p0001`–`p0320`, `p0322`–`p0325`).
Eligibility: re-checked 2026-12-23: original English novel by A. S. (Azel Stevens) Roe (1798–1886), published 1865 (New York: Carleton, 1 vol., first edition). Complete, crisp 400 ppi University of California Libraries scan on IA (`lookingaroundnov00roeaiala_jp2.zip`, 324 images). Confirmed absent from Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, and Google Search (including quoted-phrase searches of middle and closing text). Open Library (`OL16277130W`, `OL13115081W`) and Google Search show only the 1865 Carleton edition and POD scan replicas; no post-1914 reset print edition. Author died 1886 (>70 years ago; Rule 5 met).

## Status
Stage reached: Stage 2 complete (311/311 draft leaves complete and normalized; 13 Flash verify batches prepared) | Next step: Gemini Flash independent second-pass verification.

## Page map
- `p0001`: front cover (blind-stamped cloth, Carleton emblem, no title)
- `p0002`: UCLA library bookplate
- `p0003`–`p0005`: front flyleaves (blank; pencil “1st edition” on `p0003`)
- `p0006`: publisher’s advertisement facing title page (“A. S. Roe’s Popular Novels”, with decorative headpiece `p0006-1.jpg`; JSON only)
- `p0007`: title page (*Looking Around. A Novel.* by A. S. Roe, Carleton’s Arabic-calligraphy publisher device `p0007-1.jpg`, New York: Carleton, Publisher, 413 Broadway, 1865; also used as `images/cover.jpg`)
- `p0008`: copyright verso (Entered 1865 by G. W. Carleton)
- `p0009`–`p0316`: novel text, printed pp. [5]–312 (308 pages; `printed_page = leaf_num - 4`), Chapters I–XVIII + author’s closing note on p. 312 (`p0316`):
  - Ch. I `p0009` (p. [5]) · Ch. II `p0022` (p. 18) · Ch. III `p0039` (p. 35) · Ch. IV `p0075` (p. 71) · Ch. V `p0086` (p. 82) · Ch. VI `p0106` (p. 102) · Ch. VII `p0115` (p. 111) · Ch. VIII `p0119` (p. 115) · Ch. IX `p0154` (p. 150) · Ch. X `p0160` (p. 156) · Ch. XI `p0170` (p. [166]) · Ch. XII `p0199` (p. [195]) · Ch. XIII `p0215` (p. 211) · Ch. XIV `p0225` (p. [221]) · Ch. XV `p0246` (p. 242) · Ch. XVI `p0278` (p. 274) · Ch. XVII `p0288` (p. 284) · Ch. XVIII `p0300` (p. 296) · Author’s closing note `p0316` (p. 312)
- `p0317`: blank back flyleaf
- `p0318`: UCLA date-due slip
- `p0319`: UCLA barcode and book pocket
- `p0320`: blank back endpaper
- `p0322`–`p0323`: colour cards (`p0321` absent from IA JP2 numbering)
- `p0324`–`p0325`: blank trailing frames

Transcribed range: `p0006`–`p0316` (311 leaves).
Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and 15 full-size leaves (`p0001`, `p0006`, `p0007`, `p0008`, `p0009`, `p0050`, `p0100`, `p0150`, `p0200`, `p0237`, `p0238`, `p0250`, `p0300`, `p0315`, `p0316`) inspected 2026-12-23; pure-PIL pixel-extent height scan across all 308 body leaves (`p0009`–`p0316`) found 0 short/torn/outlier leaves (median size 1067×1800, median ink span 1512 px); printed pagination runs continuously without omission or duplication from [5] to 312. Problems: none.

## Decisions
- Front cover (`p0001`) has only a blind-stamped Carleton emblem and no title, so `images/cover.jpg` is cropped from the full-colour title page (`p0007`, `carousel.py --kind title`).
- Transcribed `p0006`–`p0316` (311 leaves), keeping `p0006` (publisher’s advertisement facing the title page) in JSON only (`kind: "advertisements"`).
- Cropped two ornaments: `p0006-1.jpg` (advertisement headpiece) and `p0007-1.jpg` (Carleton publisher’s device on title page).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-23 | Gemini Pro | 14 | `p0006`–`p0008`, `p0056`–`p0057`, `p0081`–`p0089`; recitation filter triggered on 4 tested batches |
| Draft (`ocr_fallback.py`) | 2026-12-23 | Tesseract + Gemini Pro | 297 | `p0009`–`p0055`, `p0058`–`p0080`, `p0090`–`p0316`; 9 chunks × 33 pp., 0 skipped patches, 0 blocks; `check-draft` 311/311 complete, normalized |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
