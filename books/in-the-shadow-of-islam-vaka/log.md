# In the Shadow of Islam — Demetra Vaka (1911)

IA: `inshadowofislam00vaka` (Boston Public Library; 356 leaves, 360 ppi, `_jp2.zip` 169.4 MB).
Eligibility: re-checked 2026-12-30: English novel (Houghton Mifflin Company, The Riverside Press Cambridge, 1911; copyright 1911 by Demetra Vaka Kenneth-Brown). Complete scan through `THE END` (p. 315, `p0341`) and Riverside Press colophon (`p0342`). No free digital reading edition on Project Gutenberg (`pg_catalog.csv`, web search), English Wikisource, Standard Ebooks, Faded Page, or Penn Online Books Page (HathiTrust page images only). No reset post-1914 print edition (Open Library lists POD scan replicas only).

## Status
Stage reached: Stage 1–4 complete and `preflight.py PASS` | Next step: `@coordinator` to run `publish.py` and `carousel.py`.

## Page map
- `p0000`: colour card (`hidden_leaves`, `addToAccessFormats="false"`)
- `p0001`: front cover (cropped in colour to `images/cover.jpg`)
- `p0002`–`p0006`: library reference slip, bookplate, blank endpapers, library stamp (skipped)
- `p0007`: half-title (`IN THE SHADOW OF ISLAM`)
- `p0008`: blank verso (`[[blank]]`)
- `p0009`: blank recto (back of frontispiece; `[[blank]]`)
- `p0010`: frontispiece plate (`Did I frighten you?`, cropped to `images/p0010-1.jpg`)
- `p0011`: tissue guard over title page (`hidden_leaves`, `addToAccessFormats="false"`)
- `p0012`: tissue guard over frontispiece (`hidden_leaves`, `addToAccessFormats="false"`)
- `p0013`: title page (`IN THE SHADOW OF ISLAM / BY / DEMETRA VAKA / (MRS. KENNETH-BROWN) / WITH ILLUSTRATIONS BY / E. POLLAK-OTTENDORFF / BOSTON AND NEW YORK / HOUGHTON MIFFLIN COMPANY / The Riverside Press Cambridge / 1911`; emblem cropped to `images/p0013-1.jpg`)
- `p0014`: copyright page (`COPYRIGHT, 1911, BY DEMETRA VAKA KENNETH-BROWN / Published October 1911`)
- `p0015`: dedication (`TO ANNA FULLER...`)
- `p0016`: blank verso (`[[blank]]`)
- `p0017`–`p0018`: contents (pp. [vii]–viii; 45 chapters: I–XLV)
- `p0019`: list of illustrations (p. [ix]; 4 plates)
- `p0020`: blank verso (p. [x]; `[[blank]]`)
- `p0021`–`p0086`: text pp. 1–66
- `p0087`: plate `I salute my Sultana` (facing p. 67; cropped to `images/p0087-1.jpg`)
- `p0088`: blank verso of plate (`[[blank]]`)
- `p0089`–`p0174`: text pp. 67–152 (`p0174` caught by `worddiff.py` and transcribed via Tesseract OCR + JSONL corrections against `p0174.jpg`)
- `p0175`: plate `Why did I do it?` (facing p. 152; cropped to `images/p0175-1.jpg`)
- `p0176`: blank verso of plate (`[[blank]]`)
- `p0177`–`p0266`: text pp. 153–242
- `p0267`: plate `Comme les eaux blondes d’une cascade` (facing p. 242; cropped to `images/p0267-1.jpg`)
- `p0268`: blank verso of plate (`[[blank]]`)
- `p0269`–`p0341`: text pp. 243–315 (`THE END` on `p0341`)
- `p0342`: Riverside Press colophon
- `p0343`–`p0351`: publisher advertisements (skipped)
- `p0352`–`p0354`: library barcode/endpaper/back cover (skipped)
- `p0355`: colour card (`hidden_leaves`, `addToAccessFormats="false"`)

`scandata.xml` `hidden_leaves` (`addToAccessFormats="false"`): `[0, 11, 12, 355]`.
Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and full-size sample leaves checked 2026-12-30; pixel dimensions uniform (height 1800 px, width 1137–1201 px). All printed text pp. 1–315 run continuously.

## Decisions
- `images/cover.jpg`: cropped from the dark-blue/teal/cream cloth front cover (`p0001`), where the title and author are clearly legible.
- Four full-page plates by E. Pollak-Ottendorff cropped cleanly without captions: `p0010-1.jpg` (frontispiece), `p0087-1.jpg`, `p0175-1.jpg`, `p0267-1.jpg`. Title-page emblem cropped in greyscale to `p0013-1.jpg`.
- Publisher advertisements (`p0343`–`p0351`) omitted from transcription.
- Preflight observe items checked: `p0096` (`and. wait.` → `and wait.`), `p0143` (`salt. or` → `salt or`), `p0250` (`on. him.` → `on him.`) fixed as scan ink specks; `p0021` repeated drop-head title removed; `p0051` (`à propos`) genuine French; `p0055` (`ORKHAN EFFENDI`) and `p0096`/`p0102`/`p0105`/`p0108`/`p0114` verified as full-capital chapter openings; `p0291→p0292` dialogue dash not a catchword; `p0040`/`p0151`/etc. drop-cap opening quotes omitted by printer.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Direct draft | 2026-12-30 | Gemini Pro | 20 | `p0007`, `p0013`–`p0015`, `p0017`–`p0019`, `p0021`–`p0028`, `p0039`–`p0043`; rest hit recitation filter |
| OCR fallback | 2026-12-30 | Tesseract + Gemini Pro | 303 | 16 JSONL batches; 2 skipped patches (`p0067`, `p0204`) fixed manually; `p0174` caught by `worddiff.py` & patched |
| Second pass | 2026-12-30 | Gemini Flash | 323 | 22 corrections applied, 0 skipped, 0 outliers; `p0080`/`p0089`/`p0332` confirmed on scans |
| Blind judge | 2026-12-30 | Gemini Pro | 10 spots / 10 pages | `{'neither': 1, 'draft': 7, 'verified': 2}`; `p0055`, `p0096`, `p0128`, `p0304` verified on scans |
| Worddiff | 2026-12-30 | — | full vol | `djvu=70922`, `ours=68121`, 38 flags (running heads, library stamps, garbled TOC OCR, skipped ads) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: in-the-shadow-of-islam-vaka v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, quote-balance 6, openings 6, accents 1, serial-commas 1, catchwords 1 — tools@dc81562f0 2026-12-31` | — | Ready for publish |
