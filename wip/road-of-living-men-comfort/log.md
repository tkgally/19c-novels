# The Road of Living Men: A Novel — Will Levington Comfort (1913)

IA: `roadoflivingmenn00comfiala` (University of California Libraries / UCLA; 334 leaves, 400 ppi), patched on `p0021`–`p0022` (printed pp. 17–18) from `roadlivingmenan01comfgoog` (New York Public Library / Google Books, 600 ppi, leaves 23–24, identical 1913 Lippincott typesetting).
Eligibility: checked 2026-12-21 (per `data/queue.json`): original English novel published in March 1913 (Philadelphia & London: J. B. Lippincott Company, 1 vol., with frontispiece by M. Leone Bracker; by Will Levington Comfort, 1878–1932); complete readable scan via UCLA `roadoflivingmenn00comfiala` with pp. 17–18 supplied from NYPL `roadlivingmenan01comfgoog` (both `_jp2.zip`); not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Penn Online Books Page, or Google quoted-phrase search; no post-1914 real print edition (only Kessinger POD scan replicas). Publication before 1914 satisfies Rule 5.

## Status
Stage reached: Stage 1 complete (fetch, prep, scan check + pp. 17–18 patch, Drive cache, crops, initial `book.json` & `log.md`, draft batches prepared) | Next step: Stage 2 (Pro drafting across 13 batches `p0006`–`p0326`)

## Page map
- `p0001`: untitled dark cloth front cover
- `p0002`: front pastedown (UCLA Southern Branch bookplate)
- `p0003`: library due-date slip / stamp
- `p0004`–`p0005`: blank front endpapers
- `p0006`: colour frontispiece by M. Leone Bracker (“THE ONE DREAD THING HAS HAPPENED” / `Page 52`)
- `p0007`: title page (`The Road of Living Men / A Novel / By Will Levington Comfort ... With a Frontispiece by M. Leone Bracker / [Lippincott DROIT ET AVANT emblem] / Philadelphia & London / J. B. Lippincott Company / 1913`)
- `p0008`: copyright and printer’s imprint (`COPYRIGHT, 1913, BY J. B. LIPPINCOTT COMPANY / PUBLISHED, MARCH, 1913 / PRINTED BY J. B. LIPPINCOTT COMPANY AT THE WASHINGTON SQUARE PRESS PHILADELPHIA, U. S. A.`)
- `p0009`: dedication (`To M. S.`, signed `WILL LEVINGTON COMFORT`)
- `p0010`: blank verso
- `p0011`: Contents (`PART I / YELLOW RIVER ... 9`, `PART II / LONG ISLAND ... 75`, `PART III / LOST VALLEY ... 161`)
- `p0012`: blank verso
- `p0013`: Part I half-title (`I / YELLOW RIVER`, p. [9])
- `p0014`: blank verso (p. [10])
- `p0015`–`p0078`: Part I: Yellow River (pp. [11]–74; numbered sections 1–11, often starting mid-page; `p0021`–`p0022` / pp. 17–18 patched from `roadlivingmenan01comfgoog` leaves 23–24)
- `p0079`: Part II half-title (`II / LONG ISLAND`, p. [75])
- `p0080`: blank verso (p. [76])
- `p0081`–`p0164`: Part II: Long Island (pp. [77]–160; numbered sections 1–15)
- `p0165`: Part III half-title (`III / LOST VALLEY`, p. [161])
- `p0166`: blank verso (p. [162])
- `p0167`–`p0326`: Part III: Lost Valley (pp. [163]–322; numbered sections 1–21; ends `THE END.` on `p0326`)
- `p0327`–`p0328`: blank rear endpapers
- `p0329`: rear pastedown (UCLA library barcode `A 000 930 749 7`)
- `p0330`: untitled rear cloth cover
- `p0332`–`p0335`: color/white calibration cards (`p0331` absent from `_jp2.zip`; no `scandata.xml`)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), pixel-extent scan across all 334 leaves (widths 1038–1232, height 1800, 0 dimension outliers), and 14+ full-size leaves (`p0006`, `p0007`, `p0008`, `p0009`, `p0011`, `p0015`, `p0019`, `p0020`, `p0021`, `p0022`, `p0080`, `p0081`, `p0165`, `p0167`, `p0245`, `p0326`) checked 2026-12-21.
Problems found & resolved:
- `p0021`/`p0022` (pp. 17–18) in `roadoflivingmenn00comfiala` had a torn lower-outer corner patched with translucent tissue, missing ~13 lines on each side. Replaced in `$B/pages/` with crisp, identical-typesetting leaves 23–24 from `roadlivingmenan01comfgoog` (NYPL/Google, 600 ppi) prior to Drive upload and draft batch preparation; recorded in `source.json` and `book.json` under `extra_leaves`.
- `p0019` (p. 15) has translucent repair tape over the lower right, but all text is intact and legible.
- All remaining text leaves run continuously pp. [11]–322 (`offset = leaf - 4`), ending cleanly with `THE END.` on `p0326`.

## Decisions
- `images/cover.jpg` (613×1000 RGB): cropped from full-colour red-and-black title page (`p0007`) with bottom library stamp cropped out, because front cloth cover (`p0001`) has no readable title.
- `images/p0006-1.jpg` (722×1000 RGB): cropped from full-colour frontispiece (`p0006`), linked via `frontispiece: "p0006-1"`.
- `images/p0007-1.jpg` (369×363 greyscale): cropped from title-page Lippincott “DROIT ET AVANT” publisher’s emblem (`p0007`), listed in `ornaments`.
- Draft range set to `p0006`–`p0326` (321 leaves -> 13 batches of 25, last batch 21) in `wip/road-of-living-men-comfort/draft/batches`.
- Drive cache uploaded to folder `1L3mqMcSnR_zZPS-eiIQbvs4-nOeydJYM` (12 parts, `pages-001.zip`–`pages-012.zip`, including patched `p0021.jpg` and `p0022.jpg`).
- Divisions: Frontispiece (`p0006`), Title page (`p0007`), Copyright/imprint (`p0008`, `reading: false`), Dedication (`p0009`, `kind: "dedication"`), Contents (`p0011`, `reading: false`), and three `part` divisions (`p0013` Part I: Yellow River, `p0079` Part II: Long Island, `p0165` Part III: Lost Valley). Within each part, numbered sections (`1`, `2`, `3`, …) are set inline/mid-page without chapter heads (per Comfort’s dedication).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, scan check + pp. 17–18 patch, Drive cache, crops, draft prep) | 2026-12-21 | comfort | p0001–p0335 (text p0006–p0326) | 334 leaves from `roadoflivingmenn00comfiala` + `p0021`–`p0022` patched from `roadlivingmenan01comfgoog`; Drive folder `1L3mqMcSnR_zZPS-eiIQbvs4-nOeydJYM` (12 parts); 13 draft batches |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
