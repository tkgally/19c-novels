# Ned Fortescue: or, Roughing It Through Life: A Story Founded on Fact — E. W. Forrest (1869)

IA: `nedfortescueorro00forr` (Fisher - University of Toronto; 252 leaves, 500 ppi).
Eligibility: checked 2026-12-15: original English military adventure novel published in 1869 (Ottawa and Toronto: Hunter, Rose & Company, 1 vol.; by Edmund William Forrest, d. 1880, late of Her Majesty’s Indian Army). Complete, crisp 500 ppi scan on IA (`_jp2.zip`; continuous pp. [1]–232, 0 gaps, 0 internal Deletes); not on PG, Standard Ebooks, Wikisource, Faded Page, or Penn OBP; no post-1914 non-POD print edition.

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: Stage 5 publication (`publish.py`, `carousel.py`)

## Page map
- `p0000`: colour card (`hidden_leaves`: `[0, 251]`, omitted)
- `p0001`: front cover (plain pebbled cloth, no lettering; omitted)
- `p0002`–`p0006`: front endpapers and blank flyleaves (omitted)
- `p0007`–`p0008`: Half-title (`NED FORTESCUE.`) and blank verso (`reading: false`)
- `p0009`–`p0010`: Title page (with Hunter, Rose & Company monogram `p0009-1`; also source for `images/cover.jpg`) and Copyright verso (`1869`, Ottawa: Hunter, Rose & Co.)
- `p0011`–`p0012`: Preface (`PREFACE.`, signed `THE AUTHOR.`) and blank verso
- `p0013`–`p0244`: Body text, Chapters I–XXI, pp. `[1]`–`232`, ending cleanly on `p0244` with closing paragraph and wavy rule:
  - Ch. I `p0013` (p. `[1]`), Ch. II `p0023` (p. 11), Ch. III `p0034` (p. 22), Ch. IV `p0044` (p. 32), Ch. V `p0055` (p. 43), Ch. VI `p0065` (p. 53), Ch. VII `p0077` (p. 65), Ch. VIII `p0087` (p. 75), Ch. IX `p0100` (p. 88), Ch. X `p0111` (p. 99), Ch. XI `p0123` (p. 111), Ch. XII `p0138` (p. 126), Ch. XIII `p0148` (p. 136), Ch. XIV `p0159` (p. 147), Ch. XV `p0168` (p. 156), Ch. XVI `p0178` (p. 166), Ch. XVII `p0187` (p. 175), Ch. XVIII `p0196` (p. 184), Ch. XIX `p0206` (p. 194), Ch. XX `p0220` (p. 208), Ch. XXI `p0231` (p. 219)
- `p0245`–`p0249`: rear blank flyleaves/endpapers (`p0248` has faint pencil; omitted)
- `p0250`: rear board (omitted)
- `p0251`: colour card (`hidden_leaves`, omitted)

Exact `--pages` range transcribed: `7-244` (238 leaves: `p0007`–`p0244`).
Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), 14 full-size leaves (`p0007`, `p0009`, `p0010`, `p0011`, `p0013`, `p0034`, `p0065`, `p0100`, `p0124`, `p0136`, `p0168`, `p0196`, `p0220`, `p0244`), and a PIL pixel-extent height/width scan across all 232 body leaves (`median img_h=1800`, `ink_h=1656`, `ink_w=1025`, 0 short/clipped outliers) verified 2026-12-16; problems: none.

## Decisions & Typography notes
- `images/cover.jpg` (`623 × 1000` px, 61 KB) cropped from full-colour title page `p0009` (`0.02,0.048,0.96,0.94`, below top-left crossed-out library pencil mark) because the front cover (`p0001`) has no title lettering.
- Hunter, Rose & Company interlaced monogram cropped from `p0009` as `images/p0009-1.jpg` (`458 × 469` px, 37 KB, `--gray`, listed in `ornaments`). No body illustrations.
- Drive cache uploaded to subfolder `ned-fortescue-forrest` (`1ojPhk-dxxf45BiBX7gvBbJRCFnWQ4Fmd`), 10 zip parts (`pages-001.zip`–`pages-010.zip`, 73.4 MB) recorded in `source.json`.
- **Recitation fallback (`ocr_fallback.py`):** 100 pages (`p0027`, `p0040`, `p0054`, `p0084`–`p0106`, `p0108`–`p0131`, `p0165`–`p0181`, `p0192`, `p0201`, `p0214`–`p0244`) hit an automated recitation filter during direct Pro drafting and were drafted via local Tesseract OCR + Gemini Pro JSONL visual corrections against the scans (`0` skipped), then independently proofread by Gemini Flash and verified in Stage 4.
- **Stage 4 crop-verified transcription fixes (3):** `p0069` `vegs` → `pegs` (magnified crop shows broken-descender `p`, reverting judge error); `p0124` `Northumberlandshire,.` → `Northumberlandshire,` (comma + dust speck) and `dream,` → `dream.` (period at end of *Ella’s Dream*).
- **Stage 4 crop-verified printer’s errors (`[[corr]]`, 23):** `p0013` `openingin`→`opening in`, `p0021` `Ts`→`As`, `p0050` `be.`→`be,` and `seemod`→`seemed`, `p0076` `sportman`→`sportsman`, `p0082` `!s`→`is` (upside-down `i`, cleared `spacing` FAIL), `p0088` `scatterd`→`scattered`, `p0091` `effcct`→`effect`, `p0097` `the the`→`the`, `p0109` `het hought`→`he thought`, `p0137` `Thath e`→`That the`, `p0143` `for for`→`for`, `p0159` `a a`→`a`, `p0181` `supples`→`supplies`, `p0186` `isued`→`issued`, `p0189` `opportunty`→`opportunity`, `p0194` `usally`→`usually`, `p0199` `socity`→`society`, `p0207` `conversaticn`→`conversation`, `p0208` `met`→`meet`, `p0233` `scarely`→`scarcely`, `p0235` `revolt`→`revolt.`, `p0240` `heartly`→`heartily`.
- Added `"keep_hyphens": ["p0046"]` for `sergeant-major` (hyphenated 12× elsewhere in the book). All remaining preflight `look` items verified on scans: `p0021` `sighting` and `p0061` `scarps` are genuine words; `p0031`/`p0162` `à` is French `salle à manger`; 8 `quote-balance` items are authentic 1869 printed dialogue/letter quotation quirks.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, inspect, cache, crops) | 2026-12-16 | Gemini (worker `ned`) | 252 scanned / 238 to transcribe (`p0007`–`p0244`) | PASS completeness; 7 sheets + 14 full-size leaves + PIL pixel-extent scan (0 outliers); 10 parts uploaded to Drive `1ojPhk-dxxf45BiBX7gvBbJRCFnWQ4Fmd` |
| Draft | 2026-12-16 | Gemini Pro + `ocr_fallback.py` | 238 (`p0007`–`p0244`) | 138 Pro direct + 100 `ocr_fallback.py` (`0` skipped) |
| Second pass | 2026-12-16 | Gemini Flash | 238 | 11 edits applied |
| Blind judge | 2026-12-16 | Gemini Pro | 9 (10 spots) | 3 draft, 7 verified |
| Stage 4 checks | 2026-12-16 | Gemini (worker `ned`) + tools | 238 | All 10 judge spots + all preflight `FAIL`/`look` items + doubled-word/punctuation sweep checked on magnified crops; 3 transcription fixes + 23 `[[corr]]` marks; `worddiff.py` `djvu=85165 ours=83882 flagged=8` (all 8 running-head noise, 0 dropped words); front matter (`p0007`–`p0012`), epigraph (`p0013`), songs (`p0124`, `p0136`–`p0137`), closing (`p0244`), and rendered HTML preview (`index.html`, `01.html`–`03.html`, `13.html`, `23.html`) verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: ned-fortescue-forrest v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 8, accents 1, rare-forms 2 — tools@e10543cbc 2026-12-16` | — | Ready for Stage 5 publication (23 reading divisions: Title Page + Preface + Chapters I–XXI) |
