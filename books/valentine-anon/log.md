# Valentine: A Novel — Anonymous (1790)

IA: `bim_eighteenth-century_valentine-a-novel-in-t_1790_1` (Vol. I, 166 leaves) and `bim_eighteenth-century_valentine-a-novel-in-t_1790_2` (Vol. II, 175 leaves) — Internet Archive Eighteenth Century microfilm (British Library copy, acquisition date stamp `4 DE 58`); 341 leaves total.
Eligibility: re-checked 2026-12-06:
- Complete, readable `_jp2.zip` scans for both volumes; Vol. I / Vol. II order matches IA identifiers.
- Original English novel published 1790 by W. Lane, Leadenhall-Street, London (`M DCC XC.`). Confirmed original English (not a translation from French or German): the Preface (pp. [i]–iv) is written in the persona of a retired English lawyer from Lincoln’s-Inn dining with a friend in the Temple, citing Parliament, St. James’s, Drury-Lane, Covent-Garden, and Edward Young; the title-page epigraph is English verse; neither title page, preface, nor bibliographic records mention any foreign original.
- No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or A Celebration of Women Writers (only George Sand’s unrelated 1832 *Valentine* is on Gutenberg).
- No real print edition after 1914 (only Gale ECCO / Kessinger scan reprints).

## Status
Stage reached: Stage 5 complete — **READY TO PUBLISH** (`preflight PASS`, blind Pro audit 30/30 recall / 0 real errors, HTML preview verified) | Next step: `@coordinator` to publish (`publish.py valentine-anon` + `carousel.py add valentine-anon --kind title`).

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
- Stage 4 harmonization & scan-crop verification:
  - Harmonized all 23 italic-wrapped `# ` letter headings to plain title case across both volumes; moved parentheses outside `<i>…</i>` on `p0076` `(<i>Inclosed in the foregoing Letter</i>)`; changed uniform-height capitals `S<sc>ir</sc>,` to `SIR,` on `p1003` and `p1004`.
  - `worddiff.py` across Vol. I (`p0`) and Vol. II (`p1`) confirmed 0 dropped lines or words.
  - Corpus-backed `f↔s` and OOV proper-name sweep + magnified crops caught 2 real transcription errors (`p0017` `Nackbod`→`Nackhod`, `p1172` `miglit`→`might`), confirmed 18th-c variants (`Buckendoff` on `p0074`/`p0075`/`p0143`, `Inhalt` on `p1063`, `Neisso` on `p1107`, `Rivchanaw` on `p0072`, `archieves`, `exceded`, `proceded`, `alloted`), and identified 15 additional unmistakable 1790 printer’s errors (total 18 `[[corr]]` across the novel, all crop-verified).
  - Checked all preflight observe lists on crops: `hyphen-joins` (all 12 ordinary words, 0 hyphens to keep), `folios` (`p0018` prints `3` for `13`; `p1003` Vol. II start), `quote-balance` (10 18th-c unclosed quotes preserved as printed; `p0091` missing closing quote + comma marked `[[corr be,|be.”]]`), `catchwords` (`p0003`→`p0004` genuine authorial repetition `No, never; never will`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-06 | — | 341 fetched / 340 queued | Cached to Drive, 2 crops verified, 14 draft batches prepared |
| Stage 2 draft | 2026-12-06 | Gemini Pro | 340/340 | All 14 batches direct, 0 recitation blocks; `normalize.py` changed 0 files |
| Stage 3 verify | 2026-12-06 | Gemini Flash | 340/340 | 13 corrections applied, 0 skipped, 0 length outliers; 2 unjudged checked on scans |
| Stage 3 judge | 2026-12-06 | Gemini Pro (blind) | 11 spots / 11 pages | 9 verified, 2 draft; 4 report items crop-checked (`p0027` marked `[[corr fought|sought]]`) |
| Stage 4 preflight & sweeps | 2026-12-06 | — | 340 | Heading harmonization, `worddiff.py`, `f↔s`/OOV sweep, 2 transcription fixes, 18 total `[[corr]]` |
| Stage 5 audit | 2026-12-06 | Gemini Pro (blind) | 6 pages | `p0137`, `p0155`, `p1025`, `p1039`, `p1095`, `p1144`: 30/30 (100%) recall, 0 candidates / 0 real errors |
| Stage 5 final preflight & HTML | 2026-12-06 | — | 340 | `preflight PASS` (0 to fix, 0 waived; epubcheck 0/0/0, ODT OK); HTML preview (69 reading divisions) verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-06 | `tools@f13e1bfa 2026-12-06` | 30/30 recall (6 pp.), 0 real errors, 0 fixed | First publication (2 vols combined, 340 transcribed leaves, 18 `[[corr]]`, 1 ornament) |
| 2 | 2026-12-06 | `preflight PASS: valentine-anon v2 — 0 to fix, 0 waived; to look at: hyphen-joins 12, folios 3, quote-balance 10, serial-commas 1, catchwords 1 — tools@8a88514b 2026-12-07` | Corpus `audit-002` (5 pp., 3 errors fixed) | Restored three printed 2-em dashes (`——`) on Vol. I p. 134 (`p0139`) |
