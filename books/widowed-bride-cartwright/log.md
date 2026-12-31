# The Widowed Bride: or, Lamia — Mrs. Robert Cartwright (1851)

IA: `widowedbrideorla00cartrich` (University of California Libraries, Berkeley; 582 leaves, 500 ppi, single scan containing BOTH Volume I and Volume II bound together; leaves numbered `p0001`–`p0583`, with `p0579` absent from the IA archive).
Note on scandata: no standalone `_scandata.xml` exists in the IA item (only a 101 MB `scandata.zip` Scribe archive, not downloaded). `hidden_leaves` is therefore `[]`.
Eligibility: checked 2026-12-30 (see `data/queue.json`): IA scan `widowedbrideorla00cartrich` complete through Vol. II p. 280 (`THE END.` + Schulze and Co. presswork line); no free digital reading edition on PG/Wikisource/Standard Ebooks/Faded Page/Penn Online Books Page; no post-1914 print edition (Open Library `OL10330513W`: 1851 Henry Colburn only); English novel, 1851.

## Status
Stage reached: Phase 1 prep complete (Drive uploaded, 23 draft batches prepared) | Next step: Draft batches (Pro) — waiting for @coordinator wave go-ahead

## Page map
- `p0001` front cover (plain dark library rebinding cloth, no title)
- `p0002` inside front cover / pastedown
- `p0003`–`p0005` blank flyleaves
- `p0006` IA digitization stamp (Microsoft / 2008)
- `p0007` Vol. I title page (`THE WIDOWED BRIDE: / OR, / LAMIA. / A NOVEL. / IN TWO VOLUMES. / VOL. I. / LONDON: / HENRY COLBURN, PUBLISHER, / GREAT-MARLBOROUGH-STREET. / 1851.`) — source of `images/cover.jpg`
- `p0008` blank verso
- `p0009`–`p0012` Preface (printed pp. [iii]–vi; `p0009` has handwritten UC call number `PR4452 / C69 W5 / 1851 / MAIN` and barcode `M585644` in margins)
- `p0013`–`p0014` Preliminary poem (printed pp. vii–viii, running head `PREFACE.`)
- `p0015`–`p0290` **Volume I** text (printed pp. [1]–276; exact 1:1 correspondence `leaf - 14 = p`)
  - Ch. I `p0015` (p. [1]) · Ch. II `p0051` (p. 37) · Ch. III `p0088` (p. 74) · Ch. IV `p0118` (p. 104) · Ch. V `p0155` (p. 141) · Ch. VI `p0187` (p. 173) · Ch. VII `p0213` (p. 199) · Ch. VIII `p0241` (p. 227) · Ch. IX `p0267` (p. 253) · `p0290` (p. 276: `END OF VOL. I.` + `Printed by Schulze and Co., 13, Poland Street.`)
- `p0291` Vol. II title page (`reading: false` in `book.json`, JSON only)
- `p0292` blank verso
- `p0293`–`p0572` **Volume II** text (printed pp. [1]–280; exact 1:1 correspondence `leaf - 292 = p`)
  - Ch. I `p0293` (p. [1]) · Ch. II `p0313` (p. 21) · Ch. III `p0344` (p. 52) · Ch. IV `p0367` (p. 75) · Ch. V `p0393` (p. 101) · Ch. VI `p0424` (p. 132) · Ch. VII `p0445` (p. 153) · Ch. VIII `p0469` (p. 177) · Ch. IX `p0496` (p. 204) · Ch. X `p0509` (p. 217) · Ch. XI `p0556` (p. 264)
  - Appendix `p0567`–`p0572` (pp. 275–280): `SANTA MARIA MAGDALENA. A MUSICAL POEM.` (`p0572`: `THE END.` + `Printed by Schulze and Co., 13, Poland Street.`)
- `p0573`–`p0575` blank flyleaves
- `p0576` UC Berkeley Loan Dept. due-date slip
- `p0577` blank endpaper
- `p0578` inside back cover / pastedown
- (`p0579` absent from IA archive)
- `p0580`–`p0581` colour cards
- `p0582`–`p0583` back cover / dark end leaves

Scan check: all 15 contact sheets (`sheet-01.jpg`–`sheet-15.jpg`) and 10 full-size leaves (`p0001`, `p0005`, `p0007`, `p0009`, `p0013`, `p0015`, `p0140`, `p0289`, `p0290`, `p0291`, `p0292`, `p0293`, `p0430`, `p0567`, `p0572`) inspected 2026-12-31. Pixel-dimension check on all 582 prepared leaves: median `1043x1800`, min `1043x1800`, max `1108x1800`, 0 outliers (>8% from median). Problems: none. No missing, duplicated, torn, clipped, or obscured text leaves. No illustrations, plates, or ornaments.

## Decisions
- Cover image: `images/cover.jpg` cropped from full-colour Vol. I title page `p0007` (box `0.04,0.07,0.98,0.97`, `605x1000`, 59 KB) because front cover `p0001` is a plain dark library rebinding with no title.
- Single scan holds both volumes; published as a single digital volume with `Volume I` (`before: p0015`) and `Volume II` (`before: p0293`) `parts`, keeping Vol. II title page `p0291` in JSON only (`reading: false`).
- `p0567`–`p0572` (*Santa Maria Magdalena: A Musical Poem*) included as a `back` division right after Ch. XI because it is referenced on p. 274 (`p0566`) and concludes with `THE END.` and the printer's colophon on p. 280 (`p0572`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

## Status

Ready to publish v1 (2026-12-31).
- Draft: 566 pages (Vol. I & II bound in one scan), direct Gemini Pro (`0` recitation blocks, `0` OCR fallback).
- Second pass: Gemini Flash verified 566/566 pages (9 corrections applied, 0 skipped).
- Blind judge: 7 spots on 7 pages judged by fresh Gemini Pro (`judge/report.txt`).
- Word-stream check (`worddiff.py` vs. IA `_djvu.txt`): 71,733 DJVU vs. 70,117 ours; all 5 flagged items inspected (running-head OCR noise and back library loan slip, zero dropped body text).
- Printer's errors marked `[[corr]]`: 4 (`p0225` `bewteen`, `p0481` `improye`, `p0504` `fo`, `p0506` `mother’`).
- Drop-head titles `LAMIA.` removed on `p0015` and `p0293`; `p0009` Preface set to `kind: "preface"`.
- Preflight: `preflight PASS: widowed-bride-cartwright v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, folios 1, quote-balance 1, verse-joins 11, accents 6, rare-forms 4, serial-commas 3, missing-stop 1, lowercase-after-stop 1 — tools@3d977db81 2026-12-31`
