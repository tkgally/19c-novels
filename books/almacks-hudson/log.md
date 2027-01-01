# Almack’s — Marianne Spencer Hudson (1827)

IA: `almacksnovel01hudsuoft`, `almacksnovel02hudsuoft`, `almacksnovel03hudsuoft` (Robarts - University of Toronto; 1,210 leaves total: 414 + 362 + 434).
Eligibility: re-checked 2027-01-01; `check_duplicate.py` PASS (0 matches >= 10.0% across 416 published novels; highest: `at-home-burdett` 0.01% (16/156718 shared 8-word sequences)).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, ready to publish) | Next step: `@publisher` runs `publish.py almacks-hudson` and `carousel.py add almacks-hudson --kind title`

## Page map
- **Volume I** (`almacksnovel01hudsuoft`, offset 0, 414 images: `p0001`–`p0410`, `p0412`–`p0415`; IA `scandata.xml` `hidden_leaves: [412, 413, 414, 415]`):
  - `p0001`–`p0004`: inside cover/barcode, handwritten flyleaf, blanks (skipped)
  - `p0005`: Title page (Vol. I) — also cropped in colour as `images/cover.jpg`
  - `p0006`: library stamp verso (`[[blank]]`)
  - `p0007`: Dedication
  - `p0008`: blank verso (`[[blank]]`, show-through only)
  - `p0009`–`p0014`: Preface (6 pages; `p0014` closing epigraph)
  - `p0015`–`p0404`: Text, pp. 1–390 (`END OF THE FIRST VOLUME.`)
  - `p0405`–`p0410`: blanks, library card pocket (skipped)
  - `p0412`–`p0415`: IA hidden leaves (skipped)
- **Volume II** (`almacksnovel02hudsuoft`, offset 1000, 362 images: `p1001`–`p1358`, `p1360`–`p1363`; IA `scandata.xml` `hidden_leaves: [360, 361, 362, 363]`):
  - `p1001`–`p1006`: barcode, blanks (skipped)
  - `p1007`: Title page (Vol. II, `reading: false`)
  - `p1008`: library stamp verso (`[[blank]]`)
  - `p1009`–`p1354`: Text, pp. 1–346 (`END OF THE SECOND VOLUME.`)
  - `p1355`–`p1358`: blanks, library card pocket (skipped)
  - `p1360`–`p1363`: IA hidden leaves (skipped)
- **Volume III** (`almacksnovel03hudsuoft`, offset 2000, 434 images: `p2001`–`p2430`, `p2432`–`p2435`; IA `scandata.xml` `hidden_leaves: [432, 433, 434, 435]`):
  - `p2001`–`p2006`: barcode, blanks (skipped)
  - `p2007`: Title page (Vol. III, `reading: false`)
  - `p2008`: library stamp verso (`[[blank]]`)
  - `p2009`–`p2421`: Text, pp. 1–413 (`END OF THE THIRD VOLUME.`)
  - `p2422`–`p2430`: blanks, library card pocket, marbled endpaper (skipped)
  - `p2432`–`p2435`: IA hidden leaves (skipped)

Total page files: 1,163 (1,159 transcribed + 4 `[[blank]]` versos: `p0006`, `p0008`, `p1008`, `p2008`).
Scan check: all 31 contact sheets and 13 full-size leaves (`p0005`–`p0009`, `p0015`, `p0404`, `p1007`, `p1009`, `p1354`, `p2007`, `p2009`, `p2421`) inspected 2027-01-01; pixel dimension outliers checked (0 in Vol. I, 0 in Vol. III, only hidden cards `p1360`–`p1361` in Vol. II); problems: none. No illustrations or ornaments. No long `ſ`, no catchwords.

## Decisions
- Outer binding/front covers have no readable title; Vol. I title page (`p0005`) extracted in colour as `images/cover.jpg`.
- `source.hidden_leaves` / `source.items[*].hidden_leaves` set strictly from IA `scandata.xml` (`addToAccessFormats="false"`).
- Note: `p0005`, `p1007`, `p2007` print `ALMACK’S` (no period), `IN THREE VOLUMES. / SECOND EDITION.`, `SAUNDERS AND OTLEY, / PUBLIC LIBRARY, CONDUIT STREET. / 1827.`
- Removed repeated drop-head titles `ALMACK’S.` above `# Chapter I.` on `p0015`, `p1009`, `p2009`.
- Compositor errors confirmed on full scans / 3× crops and marked `[[corr printed|corrected]]` (6 pages, 7 corrections):
  - `p0398`: `hrough` → `through`
  - `p0399`: `doctor.` → `doctor,`
  - `p1180`: `It it` → `It is`; `tbe` → `the`
  - `p1242`: `swcetest` → `sweetest`
  - `p2022`: `aud` → `and`
  - `p2122`: `sung-froid` → `sang-froid`
- Reverted ink-speck readings on 3× crops: `p0123` (`thoróugh-bred.` → `thorough-bred.`), `p2234` (`it’s` → `its`). Confirmed comma on `p2123` (`Pray, set`).
- Verified `p1228` unindented continuation (`[[cont]]` kept); cleaned stray/mid-page/table-cell `[[cont]]` on `p0221`, `p0309`, `p0384`, `p1072`, `p1073`, `p2010`, `p2065`, `p2175`, `p2189`, `p2247`, `p2282`, `p2382`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2027-01-01 | Gemini Pro | 1,159 | 47 batches, 0 blanks, 0 refusals; `normalize.py` changed 565 files |
| Verify | 2027-01-01 | Gemini Flash | 1,159 | 47 batches, 36 corrections (`punctuation: 9, words: 7, markup: 21`), 1 skipped (`p2254` already applied), 0 length outliers |
| Judge | 2027-01-01 | Gemini Pro (blind) | 16 (16 spots) | `verified: 13, draft: 3`; all 6 report items + 8 scan-list items inspected on full/3× crops |
| Worddiff | 2027-01-01 | script | 3 vols | Vol. I `djvu=63284 ours=61895 flagged=3`; Vol. II `djvu=58516 ours=57082 flagged=3`; Vol. III `djvu=67832 ours=66006 flagged=12` (0 dropped body lines) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: almacks-hudson v1 — 0 to fix, 0 waived; to look at: hyphen-joins 27, joins 2, folios 2, quote-balance 51, verse-joins 4, accents 70, rare-forms 3, serial-commas 4, missing-stop 1, lowercase-after-stop 5, catchwords 2 — tools@23b1a53bc 2027-01-01` | — | First publication (`epubcheck` 0/0/0, ODT OK) |
