# Northern Memoirs: or, The History of a Scotch Family — Mrs. A. Woodfin (1756)

IA: `bim_eighteenth-century_northern-memoirs-or-th_woodfin-mrs_1756_1` (Harvard College Library via Internet Archive microfilm `IA40312801-60`; 224 leaves) and `bim_eighteenth-century_northern-memoirs-or-th_woodfin-mrs_1756_2` (212 leaves); 436 leaves total.
Eligibility: re-checked 2026-12-05 (confirming `data/queue.json` check of 2026-12-04): complete 800 ppi microfilm scans on IA with `_jp2.zip` in both volumes (0 `Delete` flags in `_scandata.xml`); original 1756 English novel by Mrs. A. Woodfin (fl. 1756–64), published anonymously ("Written by a LADY") in London by F. and J. Noble (advertised Dec. 1756); no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, or A Celebration of Women Writers (only subscription ECCO); no post-1914 non-POD print edition; pre-1914 public domain.

## Status
Stage reached: Stage 5 complete (blind Pro audit 30/30, 0 real errors; `preflight.py` PASS; HTML preview verified) | Next step: READY TO PUBLISH (`publish.py`, `carousel.py add --kind title`)

## Page map
- **Volume I (`p0000`–`p0223`, 224 leaves; 0 hidden leaves):**
  - `p0000`: Title page (Vol. I: *Northern Memoirs: or, The History of a Scotch Family. Written by a LADY. In Two Volumes. VOL. I. LONDON: Printed for F. Noble… and J. Noble… (Price Six-Shillings bound.)*) — used for `images/cover.jpg` (540×1000)
  - `p0001`: Blank verso (Harvard College Library stamp `JAN 13 1921` and manuscript shelfmark omitted)
  - `p0002`–`p0003`: Contents of the First Volume (Ch. I–XI, pp. 1–191)
  - `p0004`–`p0034`: Chap. I, pp. [1]–31 (decorative floral head-piece cropped as `images/p0004-1.jpg`, 600×90; drop-head title `MEMOIRS OF A CERTAIN SCOTCH FAMILY.` omitted)
  - `p0035`–`p0044`: Chap. II, pp. 32–41
  - `p0045`–`p0053`: Chap. III, pp. 42–50
  - `p0054`–`p0072`: Chap. IV, pp. 51–69
  - `p0073`–`p0088`: Chap. V, pp. 70–85
  - `p0089`–`p0105`: Chap. VI, pp. 86–102
  - `p0106`–`p0123`: Chap. VII, pp. 103–120
  - `p0124`–`p0155`: Chap. VIII, pp. 121–152
  - `p0156`–`p0168`: Chap. IX, pp. 153–165
  - `p0169`–`p0193`: Chap. X (printed `CHAP. VII.` in error on p. 166; Contents lists `CHAP. X.`), pp. 166–190
  - `p0194`–`p0221`: Chap. XI (printed `CHAP. X.` in error on p. 191; Contents lists `CHAP. XI.`), pp. 191–218 (`End of the FIRST VOLUME.`)
  - `p0222`–`p0223`: Publisher’s advertisements (F. and J. Noble: *The History of Miss Katty N----.* and *The Muse in Good Humour* Vol. II; `reading: false`)
- **Volume II (`p1000`–`p1211`, 212 leaves; 0 hidden leaves):**
  - `p1000`: Title page (Vol. II; prints `(Price Six-Shilligns bound.)`; `reading: false`)
  - `p1001`: Blank verso (Harvard College Library stamp omitted)
  - `p1002`–`p1003`: Contents of the Second Volume (Ch. I–IX + Chap. the last, pp. 1–192)
  - `p1004`–`p1015`: Chap. I, pp. [1]–12 (decorative floral head-piece cropped as `images/p1004-1.jpg`, 600×96; drop-head title omitted)
  - `p1016`–`p1037`: Chap. II, pp. 13–34
  - `p1038`–`p1054`: Chap. III, pp. 35–51
  - `p1055`–`p1084`: Chap. IV, pp. 52–81
  - `p1085`–`p1104`: Chap. V, pp. 82–101 (ends at top of `p1105`, p. 102)
  - `p1105`–`p1124`: Chap. VI (begins mid-page on p. 102, printed `CHAP. VII.` in error; Contents lists `CHAP. VI.`), pp. 102–121
  - `p1125`–`p1147`: Chap. VII (printed `CHAP. VIII.`), pp. 122–144
  - `p1148`–`p1165`: Chap. VIII (printed `CHAP. IX.`), pp. 145–162
  - `p1166`–`p1194`: Chap. IX (printed `CHAP. X.`), pp. 163–191
  - `p1195`–`p1210`: Chap. The last, pp. 192–207 (`FINIS.`)
  - `p1211`: Publisher’s advertisement (F. and J. Noble: *The Muse in a Moral Humour*; `reading: false`)

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`) and 29 full-size leaves (`p0000`–`p0005`, `p0035`, `p0048`–`p0049`, `p0089`, `p0124`, `p0169`, `p0194`, `p0219`–`p0223`, `p1000`, `p1002`–`p1004`, `p1090`, `p1105`, `p1117`, `p1141`, `p1195`, `p1210`–`p1211`) checked 2026-12-05; problems: none (continuous pagination throughout both volumes, 0 missing/duplicated/clipped/obscured leaves; `p1117` has a very tight right gutter touching the final letter on 2–3 lines, legible/inferable; no illustrations beyond the two volume-opening floral headpieces).

## Decisions
- Combined two-volume edition: Volume I’s title page (`p0000`) opens the reading editions; Volume II’s title page (`p1000`), both volumes’ printed contents (`p0002`–`p0003`, `p1002`–`p1003`), blank title-page versos (`p0001`, `p1001`), and publisher’s advertisements (`p0222`–`p0223`, `p1211`) are preserved in JSON only. Volume I (`before: p0004`) and Volume II (`before: p1004`) are `part` divisions keeping each volume’s own chapter numbering underneath.
- `images/cover.jpg` cropped from full-resolution Volume I title page (`p0000`, 540×1000, `--gray`). Carousel recommendation: `--kind title`.
- Two matching floral printer’s headpieces cropped from full-resolution `p0004` (`images/p0004-1.jpg`, 600×90) and `p1004` (`images/p1004-1.jpg`, 600×96) and listed in `book.json` `ornaments`.
- Drive cache uploaded to subfolder `northern-memoirs-woodfin` (`1KThz9WFoklY31yTwC8rQhw6kVGjin1sl`, 18 parts, 134.8 MB).
- Special 1756 typography: long `ſ` → `s`; omit catchwords, signatures, press figures, running heads, drop-head titles, and repeated left-margin quotation marks; keep drop-cap + full-cap chapter openers in full caps; original misnumbered chapter headings (`p0169` `CHAP. VII.` → `X.`, `p0194` `CHAP. X.` → `XI.`, Vol. II `p1105`–`p1166` `CHAP. VII.`–`X.` → `VI.`–`IX.`) corrected with `[[corr]]` in agreement with the printed tables of contents and noted in `notes_on_text`. Added `"toc": {"subtitles": "all"}` so Vol. I Chap. I and Vol. II Chap. The last display their full subtitles in the TOC alongside all other chapters.
- Redacted-name dashes (`G---`, `M---`, `D---`, `S---`, `L---`, `N----`, `Lady ----`) standardized to em-dashes (`<i>G—</i>`, `<i>M—</i>`, `<i>D—</i>`, `<i>S—</i>`, `<i>L—</i>`, `<i>Katty N—</i>`, `Lady —`) with upright roman `’s` outside `<i>…</i>` (`<i>D—</i>’s`), matching `normalize.py` and the 1755–1807 published editions; `p0088` solid 2-em dash kept as `<i>B——</i>`.
- Recitation-filter OCR fallback: 1 advertisement leaf (`p0222`, F. & J. Noble’s *The History of Miss Katty N----.* with Nicholas Rowe verse epigraph) hit the recitation filter during Pro drafting and was drafted via `tools/ocr_fallback.py` (Tesseract + Pro JSONL corrections, 0 skipped patches), independently verified by Flash (0 errors) and line-by-line against `p0222.jpg`; noted in `notes_on_text`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-05 | Gemini Pro (`pro`) | 435/436 | 18 batches (`p0000`–`p0223`, `p1000`–`p1211`); 1 recitation block (`p0222`) |
| Draft fallback | 2026-12-05 | Tesseract + Gemini Pro | 1 (`p0222`) | `ocr_fallback.py` JSONL patch (0 skipped); 436/436 complete; `normalize.py` (149 changed) + 17 redacted-name dash stragglers cleaned |
| Verify | 2026-12-05 | Gemini Flash (`flash`) | 436/436 | 18 batches; 34 changes applied, 0 skipped (23 markup, 4 punctuation, 7 words; 2 `[[cont]]` removals). All 23 unjudged markup & 2 `[[cont]]` edits checked on crops: confirmed `p0164`, `p1003`, `p1120`, `p1125`, `p1148`, `p1195`; reverted 14 false `’s</i>` edits (`p1106`–`p1125`), `p0002` `MR.`, `p0021` `<i>impossible`, and `p1194` `[[cont]]` |
| Judge | 2026-12-05 | Gemini Pro (`pro`, blind) | 11 spots / 11 pp | 10 verified, 1 draft; all 11 checked on crops: reverted `p1167` medium-sure `”`→`’`; marked `[[corr]]` on `p0030` `His.`, `p0048` `’The`, `p1207` `Sornow` |
| Stage 4 checks | 2026-12-05 | Main session (crops) | 436 | `worddiff.py` on Vol. I & II (0 dropped lines); 1756 `f↔s` sweep; all `preflight.py` observe items checked on crops; 27 `[[corr]]`, 1 `[[supplied]]` (`p0202` blot `[[supplied that]]`), 0 `[[gap]]`, 0 `〓`; `p0119` broken comma fixed; `p1211` italic brackets fixed; front matter, chapter headings, letter (`p1169`–`p1170`), ad leaves, and HTML preview verified |
| Audit | 2026-12-05 | Gemini Pro (`pro`, blind) | 6 (`p0017`, `p0058`, `p0098`, `p0161`, `p1052`, `p1157`) | `--min-chars 450`; 30/30 planted errors found (100%: capital 5/5, dropped word 6/6, letter 6/6, modernized 1/1, punctuation 6/6, real word 6/6); 0 candidates / 0 real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-05 | `preflight PASS: northern-memoirs-woodfin v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, folios 1, rare-forms 1 — tools@d4c0db08 2026-12-05` | 6 pp, 30/30 (100%), 0 real errors | Ready to publish; 2 vols. combined (436 leaves, 24 reading / 29 total divisions, 58,954 words, 27 `[[corr]]`, 1 `[[supplied]]`, 2 headpieces) |
