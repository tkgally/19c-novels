# Valentine: A Novel — Anonymous (1790)

IA: `bim_eighteenth-century_valentine-a-novel-in-t_1790_1` (Vol. I, 166 leaves) and `bim_eighteenth-century_valentine-a-novel-in-t_1790_2` (Vol. II, 175 leaves) — Internet Archive Eighteenth Century microfilm (British Library copy, acquisition date stamp `4 DE 58`); 341 leaves total.
Eligibility: re-checked 2026-12-06:
- Complete, readable `_jp2.zip` scans for both volumes; Vol. I / Vol. II order matches IA identifiers.
- Original English novel published 1790 by W. Lane, Leadenhall-Street, London (`M DCC XC.`). Confirmed original English (not a translation from French or German): the Preface (pp. [i]–iv) is written in the persona of a retired English lawyer from Lincoln’s-Inn dining with a friend in the Temple, citing Parliament, St. James’s, Drury-Lane, Covent-Garden, and Edward Young; the title-page epigraph is English verse; neither title page, preface, nor bibliographic records mention any foreign original.
- No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or A Celebration of Women Writers (only George Sand’s unrelated 1832 *Valentine* is on Gutenberg).
- No real print edition after 1914 (only Gale ECCO / Kessinger scan reprints).

## Status
Stage reached: Stage 2 complete (340/340 Pro direct drafts checked & normalized, 14 Flash verify batches prepared) | Next step: Stage 3 Flash verification (`wip/valentine-anon/verify/batches/batch-01.md`–`batch-14.md`).

## Page map
- Volume I (`bim_eighteenth-century_valentine-a-novel-in-t_1790_1`, `p0000`–`p0165`, 166 leaves):
  - `p0000`: Vol. I title page (`VALENTINE. / A NOVEL. / [epigraph] / IN TWO VOLUMES. / VOL. I. / LONDON: / Printed for W. LANE, Leadenhall-Street. / M DCC XC.`)
  - `p0001`: blank verso of title page (British Museum stamp)
  - `p0002`–`p0005`: Preface, pp. [i]–iv (printed in italic; `p0005` ends with decorative floral garland tailpiece `images/p0005-1.jpg`)
  - `p0006`–`p0165`: Body of Volume I, pp. [1]–160 (opens `p0006` with drop-head `VALENTINE, / A NOVEL.` and `A SOLILOQUY, WHICH COMMENCES THE TALE.`; mixed epistolary letters and third-person narrative sections; ends `p0165` with `END OF THE FIRST VOLUME.` and BM stamp `4 DE 58`). Note: on `p0018` (p. 13), the leading `1` of the folio `13` is faint/missing in print (reads `3`), but pagination is continuous (`p0017` = 12, `p0018` = 13, `p0019` = 14).
- Volume II (`bim_eighteenth-century_valentine-a-novel-in-t_1790_2`, `p1000`–`p1174`, 175 leaves):
  - `p1000`: Vol. II title page (`VOL. II.`)
  - `p1001`: blank verso of Vol. II title page
  - `p1002`–`p1173`: Body of Volume II, pp. [1]–172 (opens `p1002` with drop-head `VALENTINE, / A NOVEL.` and letter `BERTHA, TO ISABELLA.`; mixed letters and narrative sections; ends `p1173` with `FINIS.` and BM stamp `4 DE 58`)
  - `p1174`: blank verso of p. 172 (excluded from transcription)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and 20 full-size leaves (`p0000`, `p0002`, `p0005`, `p0006`, `p0018`, `p0024`, `p0032`, `p0045`, `p0106`, `p0107`, `p0118`, `p0147`, `p0165`, `p1000`, `p1002`, `p1034`, `p1074`, `p1157`, `p1165`, `p1173`) visually inspected 2026-12-06; pagination continuous across both volumes (`[i]`–iv, `[1]`–160; `[1]`–172); problems: none (zero missing, duplicated, clipped, or illegible leaves; occasional minor ink blot/show-through, all text crisp and readable).

## Decisions
- Drive cache: 341 leaves packed into 12 zip parts and uploaded to Drive subfolder `1xAVArJUMJWYsBLg-aoH7_HstdKPXQXK8` (`valentine-anon`).
- Images cropped and visually verified: `images/cover.jpg` (585×1000, Vol. I title page `p0000`, no outer cover in microfilm scan) and `images/p0005-1.jpg` (600×275, floral garland tailpiece at end of Preface `p0005`).
- Transcription leaf range: `p0000-p0165,p1000-p1173` (340 leaves; trailing blank `p1174` omitted).
- Typography notes for drafters:
  - Long `ſ` throughout → modern `s` (watch proper names such as `Waesneri`/`Wasneri`, `Woolstan`, `Isabella`, `Kesselsdorf`, `Staudents`/`Staudenz`).
  - Omit bottom-right catchwords, running heads (`VALENTINE.`, `PREFACE.`), drop-head titles (`VALENTINE, / A NOVEL.` on `p0006` and `p1002`), printer’s signatures (`a`, `VOL. I. B`, `C 2`, `VOL. II. B`, etc.), press figures (`17`), and British Museum date stamps (`4 DE 58`).
  - Opening words with a two-line drop initial followed by full capitals (`THESE`, `AND`, `THAT`, `THE`, `OH`, `IN`, `O PARDON`) stay in full capitals, not `<sc>`.
  - Preface (`p0002`–`p0005`) is printed entirely in italic (transcribe with `<i>…</i>` as printed; `render_html` will render long italic passages in roman automatically in reading editions while preserving italics in JSON).
  - Include `[[image: Decorative floral garland tailpiece]]` at the bottom of `p0005`.
- Stage 4 harmonization checklist: harmonize `# ` letter/section heading italic wrapping across batches (`b04`, `b11`–`b13` wrapped `# ` headings in `<i>…</i>` while others omitted `<i>`), and run `f↔s` proper-name / rare-word sweep + `_djvu.txt` worddiff.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-06 | — | 341 fetched / 340 queued | Cached to Drive, 2 crops verified, 14 draft batches prepared |
| Stage 2 draft | 2026-12-06 | Gemini Pro | 340/340 | All 14 batches direct, 0 recitation blocks; `normalize.py` changed 0 files |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
