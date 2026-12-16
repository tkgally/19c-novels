# Partners Three: A Novel — Victor Mapes (1909)

IA: `partnersthreenov00mape` (The Library of Congress; 282 leaves, 300 ppi).
Eligibility: checked 2026-12-16 (complete LoC scan with `_jp2.zip`; original English novel published April 1909 by Frederick A. Stokes Company, New York; no free digital reading edition elsewhere — PG #61673 is an unrelated novel of the same title by Ralph Henry Barbour; no post-1914 print edition; author Victor Mapes, 1870–1943, died >70 years ago).

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS, `worddiff.py` verified, HTML inspected) | Next step: `@coordinator` publication (`tools/publish.py`).

## Page map
- `p0000` colour card (hidden, `addToAccessFormats=false`)
- `p0001` front cover (navy cloth stamped in yellow, blue-grey, and black; signed George W. Hood; used for `images/cover.jpg`)
- `p0002`–`p0006` endpapers / blank flyleaves (LoC bookplate on `p0002`)
- `p0007` half-title (`PARTNERS THREE`)
- `p0008` blank
- `p0009` title page (`PARTNERS THREE / A NOVEL / BY / VICTOR MAPES / Author of “Don Cæsar’s Return,” “Capt. Barrington,” “The Undercurrent,” etc. / [ornament: p0009-1] / NEW YORK / FREDERICK A. STOKES COMPANY / PUBLISHERS`)
- `p0010` copyright page (`COPYRIGHT, 1909, BY / FREDERICK A. STOKES COMPANY / All rights reserved / April, 1909`, plus LoC deposit stamp `MAR 30 1909`)
- `p0011` dedication (`TO / A. L. M.`)
- `p0012` blank
- `p0013` second half-title (`PARTNERS THREE`)
- `p0014` blank
- `p0015`–`p0272` body text, printed pages 1–258 (258 leaves, continuous with 0 gaps or duplicates, ending `THE END` on `p0272` / p. 258):
  - `p0015` (p. 1) CHAPTER I · `p0026` (p. 12) CHAPTER II · `p0039` (p. 25) CHAPTER III · `p0052` (p. 38) CHAPTER IV · `p0060` (p. 46) CHAPTER V · `p0070` (p. 56) CHAPTER VI · `p0080` (p. 66) CHAPTER VII · `p0089` (p. 75) CHAPTER VIII · `p0098` (p. 84) CHAPTER IX · `p0108` (p. 94) CHAPTER X · `p0127` (p. 113) CHAPTER XI · `p0138` (p. 124) CHAPTER XII · `p0151` (p. 137) CHAPTER XIII · `p0168` (p. 154) CHAPTER XIV · `p0179` (p. 165) CHAPTER XIV (duplicate chapter number in print) · `p0191` (p. 177) CHAPTER XV · `p0209` (p. 195) CHAPTER XVI · `p0217` (p. 203) CHAPTER XVII · `p0221` (p. 207) CHAPTER XVIII · `p0226` (p. 212) CHAPTER XIX · `p0232` (p. 218) CHAPTER XX · `p0243` (p. 229) CHAPTER XXI · `p0252` (p. 238) CHAPTER XXII · `p0256` (p. 242) CHAPTER XXIII · `p0262` (p. 248) CHAPTER XXIV · `p0265` (p. 251) CHAPTER XXV · `p0267` (p. 253) CHAPTER XXVI · `p0271` (p. 257) CHAPTER XXVII
- `p0273`–`p0279` blank endleaves (`MAR 30 1909` stamp on `p0278`)
- `p0280` back cover (LoC barcode)
- `p0281` colour card (hidden, `addToAccessFormats=false`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), PIL vertical ink-extent scan across all 258 body leaves (`p0015`–`p0272`), and 14 full-size leaves (`p0001`, `p0007`, `p0009`, `p0010`, `p0011`, `p0013`, `p0015`, `p0069`, `p0088`, `p0138`, `p0168`, `p0179`, `p0226`, `p0272`) inspected 2026-12-16; problems: none (crisp typography, zero missing, duplicated, torn, clipped, or obscured pages; only short body pages are natural chapter ends `p0088` and `p0097`).

## Decisions
- **Transcription range:** `p0007`–`p0272` (266 leaves: 5 front-matter leaves + 3 blank versos `p0008`, `p0012`, `p0014` + 258 body leaves).
- **Chapter openings:** 3-line drop initial followed by full capitals (e.g. `YESTERDAY`, `I HAVE`, `HAVING`, `ONE`, `AT`, `GEORGE HABLIN`) — transcribe in full capitals, not `<sc>`. Chapter VII (`p0080` / p. 66) opens with drop-cap `PIE,”` with no opening quote, preserved as printed.
- **Duplicate chapter number:** Both `p0168` (p. 154) and `p0179` (p. 165) print `CHAPTER XIV` (no Table of Contents in the book; 28 chapters total, I–XIV, XIV–XXVII). Preserve both as printed and note in `notes_on_text`.
- **Spellings & French:** Although published in New York, the text uses British `-our` and `-ise` spellings (`behaviour`, `honoured`, `neighbourhood`, `realised`); preserve as printed. Keep genuine French and authorial French forms (`hein`, `tout à fait?`, `que pense-tu?`, `vielle`) unmarked. Keep `work-house` hyphenated on `p0258` (matching mid-line `work-house` on `p0153`) and `coarse-looking` via `keep_hyphens: ["p0071"]`.
- **Printer’s errors (`[[corr]]`, 8 total):** all verified on magnified scan crops (`crop_spot.py`): `p0130` (p. 116) `short.`→`short`, `p0162` (p. 148) `difficulies`→`difficulties`, `p0166` (p. 152) `way`→`away`, `p0176` (p. 162) `convined`→`convinced`, `p0186` (p. 172) `see`→`seen`, `p0199` (p. 185) `’`→`”`, `p0212` (p. 198) `‘`→`“`, `p0219` (p. 205) `sacrifive`→`sacrifice`.
- **Images:** `images/cover.jpg` (629×1000 colour front cover from `full/p0001.jpg`) and `images/p0009-1.jpg` (300×373 greyscale title-page ornament from `full/p0009.jpg`), both visually verified. No interior illustrations.
- **Drive cache:** 8 zip parts (61.0 MB) uploaded to Drive subfolder `partners-three-mapes` (`1QxnHjf541Gl5riylDmXl8UFInfQdajav`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-16 | — | 282 leaves (263 to transcribe) | IA fetch, `prep_pages.py`, 8 contact sheets + 14 full-size leaves + ink-extent check PASS, Drive cache 8/8 uploaded, `cover.jpg` + `p0009-1.jpg` cropped & verified. |
| Stage 2 draft | 2026-12-16 | Gemini Pro | 263 leaves (`p0007,p0009-p0011,p0013,p0015-p0272`) | 0 recitation blocks; `ocr_fallback.py` not needed. |
| Stage 3 verify & judge | 2026-12-16 | Gemini Flash + Gemini Pro judge | 263 leaves; 11 judged spots | Blind Pro judge resolved 11 disagreements (9 draft, 1 draft manual fix `p0108`, 1 verified). |
| Stage 4 cleanup & preflight | 2026-12-16 | Gemini | 266 leaves (`p0007`–`p0272`) | Added blank versos `p0008`/`p0012`/`p0014`, fixed `p0108` (`GEORGE HABLIN`), `p0010` (`<sc>by</sc>`), `p0258` (`work-house`), verified `p0237` `[[cont]]` and `keep_hyphens: ["p0071"]`, crop-checked 13 spots & marked 8 `[[corr]]`, spot-read front matter/`p0069`/`p0167`/`p0181`/`p0271`–`p0272`, ran `worddiff.py` (0 body flags across 58,603 words), inspected built HTML, `preflight.py` PASS (`0 to fix, 0 waived`). |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: partners-three-mapes v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, quote-balance 1, accents 1, rare-forms 1, serial-commas 1, catchwords 1 — tools@90854d79d 2026-12-16` | — | Ready for publication. |
