# The College Chums — Charles Lister (1845)

IA: `collegechumsnove01list` (Vol. I, 310 leaves), `collegechumsnove02list` (Vol. II, 302 leaves); University of California Libraries; 612 leaves total (574 text/title/colophon leaves).
Eligibility: re-checked 2026-12-13 (`data/queue.json`): original English novel published in 1845 (London: T. C. Newby, 2 vols., first ed.); complete 400 ppi University of California Libraries scans with `_jp2.zip`; no free digital reading edition elsewhere; no post-1914 trade/scholarly print edition; published before 1914.

## Status
Stage reached: Stage 4 (`preflight PASS`, ready for publication) | Next step: `@coordinator` publication

## Page map
- Volume I (`collegechumsnove01list`, offset 0, 310 leaves `p0000`–`p0309`):
  - `p0000` hidden delete · `p0001` library cloth front cover (no readable title) · `p0002` UCLA bookplate · `p0003` marbled endpaper · `p0004` IA digitization notice · `p0005`–`p0006` blank flyleaves
  - `p0007` Vol. I title page (*THE COLLEGE CHUMS. A NOVEL, IN TWO VOLUMES. BY CHARLES LISTER, ESQ. VOL. I. LONDON: T. C. NEWBY, 72, MORTIMER ST CAVENDISH SQ. 1845.*) · `p0008` blank verso (`[[blank]]`)
  - `p0009`–`p0298` Vol. I text, pp. [1]–290 (Chapters I–XVIII, ending `THE END OF VOL. I.` on `p0298`)
  - `p0299`–`p0301` blank endpapers · `p0302` UCLA date-due slip · `p0303` marbled endpaper · `p0304` back cover · `p0305`–`p0309` hidden delete/color/white cards
- Volume II (`collegechumsnove02list`, offset 1000, 302 leaves `p1000`–`p1301`):
  - `p1000` hidden delete · `p1001` library cloth front cover · `p1002` UCLA bookplate · `p1003` marbled endpaper · `p1004` IA digitization notice · `p1005`–`p1006` blank flyleaves
  - `p1007` Vol. II title page · `p1008` blank verso (`[[blank]]`)
  - `p1009`–`p1289` Vol. II text, pp. [1]–281 (Chapters I–IX, XI–XII, XIV–XVII [printed numbering skips X and XIII], ending `THE END.` on `p1289`)
  - `p1290` printer’s colophon (`T. C. Newby, Printer, 72, Mortimer Street, Cavendish Square.`)
  - `p1291`–`p1293` blank endpapers · `p1294` UCLA date-due slip · `p1295` marbled endpaper · `p1296` back cover · `p1297`–`p1301` hidden delete/color/white cards
- Text leaves transcribed (574 leaves): `p0007,p0009-p0298,p1007,p1009-p1290` (+ 2 `[[blank]]` verso leaves `p0008`, `p1008` = 576 page files).
- Scan check: all 16 contact sheets (`sheet-01.jpg`–`sheet-16.jpg`), pixel-extent height/tear scan across all 612 leaves, `scandata.xml` pagination continuity check, and 14 full-size leaves (`p0007`, `p0008`, `p0009`, `p0148`, `p0298`, `p0299`, `p1007`, `p1008`, `p1009`, `p1013`, `p1173`, `p1285`, `p1289`, `p1290`) checked 2026-12-13; problems: none (0 missing, duplicated, torn, clipped, or unreadable leaves; no illustrations or ornaments).

## Decisions
- Cover image: Vol. I full-colour title page (`p0007`) cropped to `images/cover.jpg` (594×1000; front cover `p0001` is plain library rebinding without title).
- Library pencil call numbers (`PR 4889 L6886c v.1/v.2`) and stamped accession numbers (`824236`/`824237`) on `p0009` and `p1009`, plus drop-head running titles (`THE COLLEGE CHUMS.`), are omitted.
- Vol. II title page (`p1007`) and colophon (`p1290`) are transcribed and preserved in JSON only (`reading: false`).
- Vol. II printed chapter numbering skips Chapters X and XIII (`IX → XI`, `XII → XIV`); printed numbers are retained and documented in `notes_on_text`.
- `keep_hyphens: ["p0079", "p0081"]` (`one-tenth`, `to-morrow`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-13 | `gemini-4-neon-medium` | 574/574 | 23 batches across 8 helpers (`cdraft-1..8`), 0 recitation blocks; `check-draft` clean; `normalize.py` changed 283 files |
| Verify | 2026-12-13 | `gemini-3.8-flash-tiered` | 574/574 | 23 batches across 8 helpers (`cver-1..8`), strict 5-page groups; 41 corrections applied, 1 skipped (`p0083` already normalized), 0 length outliers, 0 `[[cont]]` edits; 4 unjudged italic edits checked on scans (3 false removals reverted on `p0121`, `p0179`, `p1233`; 1 valid kept on `p0256`) |
| Judge | 2026-12-13 | `gemini-4-neon-medium` | 31/31 | 32 spots on 31 pages (`draft: 18, verified: 14`); uncertain/misprint items in `judge/report.txt` checked on scans (`p0184` `I’lll`, `p0199` `I I`, `p0226`/`p0261` phantom ink-speck commas fixed) |
| Stage 4 | 2026-12-13 | `gemini-4-neon-medium` | 576 | All `preflight.py` `observe` lists checked on magnified crop sheets (`obs_1a/1b/2/3a/3b.jpg` + full scans): 35 confirmed printer’s errors marked with `[[corr]]` (incl. 3 page-break repeated words `p0225`/`p1034`/`p1144`), 1 dust-speck accent (`p0029` `hé`→`he`) fixed, 2 drop-head titles removed (`p0009`, `p1009`), 2 blank versos (`p0008`, `p1008`) added; `worddiff.py` on both volumes confirmed 0 dropped lines/sentences; rendered HTML (37 files) visually inspected |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-13 | `preflight PASS: college-chums-lister v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, folios 1, quote-balance 13, accents 1, rare-forms 4, serial-commas 4, missing-stop 2 — tools@c08441780 2026-12-13` | — | First publication (`epubcheck` 0/0/0, LibreOffice ODT OK) |
