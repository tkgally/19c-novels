# Looking Around: A Novel — A. S. Roe (1865)

IA: `lookingaroundnov00roeaiala` (University of California Libraries; 324 leaves, numbered `p0001`–`p0320`, `p0322`–`p0325`).
Eligibility: re-checked 2026-12-23: original English novel by A. S. (Azel Stevens) Roe (1798–1886), published 1865 (New York: Carleton, 1 vol., first edition). Complete, crisp 400 ppi University of California Libraries scan on IA (`lookingaroundnov00roeaiala_jp2.zip`, 324 images). Confirmed absent from Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, and Google Search (including quoted-phrase searches of middle and closing text). Open Library (`OL16277130W`, `OL13115081W`) and Google Search show only the 1865 Carleton edition and POD scan replicas; no post-1914 reset print edition. Author died 1886 (>70 years ago; Rule 5 met).

## Status
Stage reached: Ready to publish (`preflight.py` PASS, 0 to fix, 0 waived; `worddiff.py` 0 dropped lines/words; HTML preview inspected) | Next step: `@publisher` independent verification and publication.

## Page map
- `p0001`: front cover (blind-stamped cloth, Carleton emblem, no title)
- `p0002`: UCLA library bookplate
- `p0003`–`p0005`: front flyleaves (blank; pencil “1st edition” on `p0003`)
- `p0006`: publisher’s advertisement facing title page (“A. S. Roe’s Popular Novels”, with decorative headpiece `p0006-1.jpg`; JSON only)
- `p0007`: title page (*Looking Around. A Novel.* by A. S. Roe, Carleton’s Arabic-calligraphy publisher device `p0007-1.jpg`, New York: Carleton, Publisher, 413 Broadway, 1865; also used as `images/cover.jpg`)
- `p0008`: copyright verso (Entered 1865 by G. W. Carleton)
- `p0009`–`p0316`: novel text, printed pp. [5]–312 (308 pages; `printed_page = leaf_num - 4`; unnumbered top-of-page chapter openings on `p0009`, `p0022`, `p0119`, `p0170`, `p0199`, `p0225`, `p0278`), Chapters I–XVIII + author’s closing note on p. 312 (`p0316`):
  - Ch. I `p0009` (p. [5]) · Ch. II `p0022` (p. [18]) · Ch. III `p0039` (p. 35) · Ch. IV `p0075` (p. 71) · Ch. V `p0086` (p. 82) · Ch. VI `p0106` (p. 102) · Ch. VII `p0114` (p. 110) · Ch. VIII `p0119` (p. [115]) · Ch. IX `p0154` (p. 150) · Ch. X `p0160` (p. 156) · Ch. XI `p0170` (p. [166]) · Ch. XII `p0199` (p. [195]) · Ch. XIII `p0215` (p. 211) · Ch. XIV `p0225` (p. [221]) · Ch. XV `p0246` (p. 242) · Ch. XVI `p0278` (p. [274]) · Ch. XVII `p0288` (p. 284) · Ch. XVIII `p0300` (p. 296) · Author’s closing note `p0316` (p. 312)
- `p0317`: blank back flyleaf
- `p0318`: UCLA date-due slip
- `p0319`: UCLA barcode and book pocket
- `p0320`: blank back endpaper
- `p0322`–`p0323`: colour cards (`p0321` absent from IA JP2 numbering)
- `p0324`–`p0325`: blank trailing frames

Transcribed range: `p0006`–`p0316` (311 leaves; 118,596 reading words, 118,663 total words; 19 reading divisions + 1 non-reading advertisement division).
Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and 15 full-size leaves (`p0001`, `p0006`, `p0007`, `p0008`, `p0009`, `p0050`, `p0100`, `p0150`, `p0200`, `p0237`, `p0238`, `p0250`, `p0300`, `p0315`, `p0316`) inspected 2026-12-23; pure-PIL pixel-extent height scan across all 308 body leaves (`p0009`–`p0316`) found 0 short/torn/outlier leaves (median size 1067×1800, median ink span 1512 px); printed pagination runs continuously without omission or duplication from [5] to 312. Problems: none.

## Decisions
- Front cover (`p0001`) has only a blind-stamped Carleton emblem and no title, so `images/cover.jpg` is cropped from the full-colour title page (`p0007`, `carousel.py --kind title`).
- Transcribed `p0006`–`p0316` (311 leaves), keeping `p0006` (publisher’s advertisement facing the title page) in JSON only (`kind: "advertisements"`).
- Cropped two ornaments: `p0006-1.jpg` (advertisement headpiece) and `p0007-1.jpg` (Carleton publisher’s device on title page).
- Removed drop-head book title `LOOKING AROUND.` above `# Chapter I.` on `p0009`; kept uniform all-caps display line on `p0007` (`AUTHOR OF ...`) per zoomed crop; wrapped Mr. Blanchard’s short note on `p0289` and the wedding advertisement on `p0315` in `<blockquote>`.
- Verified all 5 `judge/report.txt` spots, all 25 preflight `accents`/`misprints`/`rare-forms`/`lowercase-after-stop` items, all 37 `quote-balance` items, and all corpus-wide doubled words on scan crops: fixed OCR speck `p0159` (`of. the` → `of the`) and broken-tailed `y` on `p0253` (`understandinglv` → `understandingly`), and marked 67 scan-confirmed printer’s errors `[[corr printed|corrected]]` (26 letter/word typos, 3 doubled words, 2 periods set for commas, 36 quotation-mark slips including 6 continuation paragraphs of multi-paragraph speeches/letters on `p0031`, `p0084`, `p0085`, `p0274`, `p0276`, `p0277`).
- Full-volume `worddiff.py` against `lookingaroundnov00roeaiala_djvu.txt`: `djvu=122801 ours=120229 flagged=2` (only the UCLA bookplate before `p0006` and the UCLA date-due slip after `p0316`; 0 dropped lines or words).
- Rendered HTML preview to `/tmp/novels/looking-around-roe/preview` and inspected `index.html`, `01.html` (title page + ornament + copyright verso), `02.html` (Ch. I), `15.html` (verse), `18.html` (letter blockquote), and `19.html` (wedding notice + author’s closing note).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-23 | Gemini Pro | 14 | `p0006`–`p0008`, `p0056`–`p0057`, `p0081`–`p0089`; recitation filter triggered on 4 tested batches |
| Draft (`ocr_fallback.py`) | 2026-12-23 | Tesseract + Gemini Pro | 297 | `p0009`–`p0055`, `p0058`–`p0080`, `p0090`–`p0316`; 9 chunks × 33 pp., 0 skipped patches, 0 blocks; `check-draft` 311/311 complete, normalized |
| Verify (2nd pass) | 2026-12-23 | Gemini Flash | 311 | 13 batches × 25 pp.; `apply-verify` 311/311, 55 corrections applied, 1 skipped (already-applied duplicate `<i>Take</i>` on `p0315`), 0 length outliers, 0 `[[cont]]` changes; both inline-markup edits (`p0161`, `p0315`) verified on scan |
| Blind judge | 2026-12-23 | Gemini Pro | 17 | 18 spots (`verified`: 16, `draft`: 2; 15 high, 3 medium); all 5 `judge/report.txt` items verified on zoomed crops (`p0044` `of`→`[[corr of|off]]`, `p0253` broken-tailed `y` → `understandingly`) |
| Spot-reads & preflight | 2026-12-24 | Main + tools | 311 | All observe lists & doubled-word sweep verified on scans; 67 `[[corr]]`; `worddiff.py` 0 dropped; `epubcheck` 0/0/0; LibreOffice ODT ok; HTML preview verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | `preflight PASS: looking-around-roe v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, quote-balance 2, rare-forms 3, serial-commas 3, missing-stop 9 — tools@0f2182c3e 2026-12-24` | — | First publication (118,596 reading words, 311 pages, 19 reading divisions, 67 `[[corr]]`). |
