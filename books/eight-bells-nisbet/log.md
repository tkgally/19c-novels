# Eight Bells: A Tale of the Sea and of the Cannibals of New Guinea — Hume Nisbet (1892)

IA: `eightbellstaleof00nisb` (Fisher - University of Toronto; 354 leaves, 360 ppi, `eightbellstaleof00nisb_jp2.zip`).
Eligibility: re-checked 2026-12-30: complete 354-leaf scan with `_jp2.zip`; English novel published 1892 (third edition; first published 1889); not found on Project Gutenberg, Standard Ebooks, Wikisource, or Faded Page; no post-1914 scholarly or reset print edition found; author (1849–1923) died >70 years ago.

## Status
Status: ready to publish
Stage reached: Stage 4 complete (`preflight.py` PASS, 0 to fix, 0 waived) | Next step: `@publisher` publish & carousel (`--kind cover`)

## Page map
- `p0000`: colour calibration card (`hidden_leaves`: 0)
- `p0001`: front cover (colour; cropped as `images/cover.jpg`, carousel kind `cover`)
- `p0002`–`p0004`: front advertisements (Rowlands’ Odonto / Mellin’s Food, Eno’s Fruit Salt, Beetham’s)
- `p0005`–`p0006`: blank
- `p0007`: half-title (`EIGHT BELLS.`)
- `p0008`: printer’s imprint (`PRINTED BY / SPOTTISWOODE AND CO., NEW-STREET SQUARE / LONDON`)
- `p0009`: title page (vignette signed `Hume Nisbet` cropped as `images/p0009-1.jpg`; `THIRD EDITION.`, `1892.`)
- `p0010`: blank verso of title page
- `p0011`–`p0012`: Contents (unnumbered p. [v], printed `vi`)
- `p0013`–`p0346`: novel text, printed pp. [1]–334 (12 chapters; `p0346` includes printer’s colophon; handwritten pencil note `Glasgow, August 1892` omitted)
- `p0347`–`p0348`: blank
- `p0349`–`p0351`: publisher’s advertisements (Ward & Downey)
- `p0352`: inside back cover advertisement (Aspinall’s Enamel)
- `p0353`: colour calibration card (`hidden_leaves`: 353)

Chapter openings:
- Ch. I `p0013` (p. 1) · Ch. II `p0042` (p. 30) · Ch. III `p0069` (p. 57) · Ch. IV `p0096` (p. 84) · Ch. V `p0120` (p. 108) · Ch. VI `p0158` (p. 146) · Ch. VII `p0188` (p. 176) · Ch. VIII `p0214` (p. 202) · Ch. IX `p0241` (p. 229) · Ch. X `p0266` (p. 254) · Ch. XI `p0290` (p. 278) · Ch. XII `p0317` (p. 305)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and 12+ full-size leaves inspected 2026-12-30; `scandata.xml` numeric gaps: none. Slight edge cropping on `p0296` (right) and `p0297` (left) noted in `notes_on_text`.

## Decisions
- Drive cache uploaded to subfolder `eight-bells-nisbet` (`10QJWOAN0ZURL3r86In5ismsnS82U1UnE`, 14 parts, 105.2 MB).
- `source.hidden_leaves` strictly `[0, 353]` per `scandata.xml` `addToAccessFormats="false"`.
- Front matter `p0007`–`p0012` drafted directly by Pro; body `p0013`–`p0346` (334 pages) routed to `ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + 4 Pro JSONL helpers, 0 blocks; 4 skipped fallback patches checked/resolved).
- Decorative chapter head-pieces and tail-pieces omitted (21 uncropped `[[image:]]` tags removed); signed title-page vignette `images/p0009-1.jpg` retained.
- Restored 3 italics wrongly stripped by Flash (`p0128` *persuade*, `p0207` *you*, `p0299` *débris*).
- Marked 3 confirmed printer’s typos with `[[corr]]` after inspecting magnified crops: `p0257` `yon|you`, `p0260` `clould|could`, `p0302` `slighest|slightest`.
- Omitted repeated drop-head title above `# Chapter I.` on `p0013`. Added `"keep_hyphens": ["p0157"]` for `twin-brothers`.
- Verified observe lists: `rare-forms` (Ah Lee’s dialect + `taro-beds`), `accents` (`cap-à-pie`), `missing-stop` (reverential `He`), `quote-balance` (multi-paragraph quotes), `catchwords` (dialogue `“...out of it.” | It was a...`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (front) | 2026-12-30 | Gemini Helium (Medium) | 6 (`p0007`–`p0012`) | Direct Pro; `p0013`+ hit recitation filter |
| Draft (fallback) | 2026-12-30 | Tesseract 5.3.4 + 4 Pro JSONL helpers | 334 (`p0013`–`p0346`) | 0 blocks; 4 skipped patches resolved |
| Verify | 2026-12-30 | Gemini Flash (`gemini-3.8-flash-tiered`) | 340 (`p0007`–`p0346`) | 53 corrections applied, 0 skipped, 0 length outliers |
| Judge | 2026-12-30 | Gemini Helium (Medium) | 34 pages / 38 spots | 21 draft, 17 verified; 27 report items checked |
| Worddiff | 2026-12-30 | `tools/worddiff.py` vs `_djvu.txt` | 340 | `djvu=100781 ours=96404 flagged=53` (all OCR noise/running heads, 0 dropped lines) |
| Preflight | 2026-12-30 | `tools/preflight.py` | 340 | PASS: 0 to fix, 0 waived; epubcheck 0/0/0; ODT OK |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: eight-bells-nisbet v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, quote-balance 2, accents 1, rare-forms 9, serial-commas 3, missing-stop 2, catchwords 1 — tools@0998147c1 2026-12-30` | — | Ready to publish |
