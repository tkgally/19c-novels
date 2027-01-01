# Almack’s — Marianne Spencer Hudson (1827)

IA: `almacksnovel01hudsuoft`, `almacksnovel02hudsuoft`, `almacksnovel03hudsuoft` (Robarts - University of Toronto; 1,210 leaves total: 414 + 362 + 434).
Eligibility: re-checked 2027-01-01; `check_duplicate.py` PASS (0 matches >= 10.0% across 416 published novels; highest: `at-home-burdett` 0.01% (16/156718 shared 8-word sequences)).

## Status
Stage reached: Stage 1 (fetched, prepped, inspected all 31 contact sheets + 13 full-size leaves, cover cropped, Drive cache packing) | Next step: Stage 2 Pro drafting

## Page map
- **Volume I** (`almacksnovel01hudsuoft`, offset 0, 414 images: `p0001`–`p0410`, `p0412`–`p0415`; IA `scandata.xml` `hidden_leaves: [412, 413, 414, 415]`):
  - `p0001`–`p0004`: inside cover/barcode, handwritten flyleaf, blanks (skipped)
  - `p0005`: Title page (Vol. I) — also cropped in colour as `images/cover.jpg`
  - `p0006`: library stamp verso (skipped)
  - `p0007`: Dedication
  - `p0008`: blank verso (show-through only, skipped)
  - `p0009`–`p0014`: Preface (6 pages; `p0014` closing epigraph)
  - `p0015`–`p0404`: Text, pp. 1–390 (`END OF THE FIRST VOLUME.`)
  - `p0405`–`p0410`: blanks, library card pocket (skipped)
  - `p0412`–`p0415`: IA hidden leaves (skipped)
- **Volume II** (`almacksnovel02hudsuoft`, offset 1000, 362 images: `p1001`–`p1358`, `p1360`–`p1363`; IA `scandata.xml` `hidden_leaves: [360, 361, 362, 363]`):
  - `p1001`–`p1006`: barcode, blanks (skipped)
  - `p1007`: Title page (Vol. II, `reading: false`)
  - `p1008`: library stamp verso (skipped)
  - `p1009`–`p1354`: Text, pp. 1–346 (`END OF THE SECOND VOLUME.`)
  - `p1355`–`p1358`: blanks, library card pocket (skipped)
  - `p1360`–`p1363`: IA hidden leaves (skipped)
- **Volume III** (`almacksnovel03hudsuoft`, offset 2000, 434 images: `p2001`–`p2430`, `p2432`–`p2435`; IA `scandata.xml` `hidden_leaves: [432, 433, 434, 435]`):
  - `p2001`–`p2006`: barcode, blanks (skipped)
  - `p2007`: Title page (Vol. III, `reading: false`)
  - `p2008`: library stamp verso (skipped)
  - `p2009`–`p2421`: Text, pp. 1–413 (`END OF THE THIRD VOLUME.`)
  - `p2422`–`p2430`: blanks, library card pocket, marbled endpaper (skipped)
  - `p2432`–`p2435`: IA hidden leaves (skipped)

Total pages to transcribe: 1,159 (Vol. I: 398, Vol. II: 347, Vol. III: 414).
Scan check: all 31 contact sheets and 13 full-size leaves (`p0005`–`p0009`, `p0015`, `p0404`, `p1007`, `p1009`, `p1354`, `p2007`, `p2009`, `p2421`) inspected 2027-01-01; pixel dimension outliers checked (0 in Vol. I, 0 in Vol. III, only hidden cards `p1360`–`p1361` in Vol. II); problems: none. No illustrations or ornaments. No long `ſ`, no catchwords.

## Decisions
- Outer binding/front covers have no readable title; Vol. I title page (`p0005`) extracted in colour as `images/cover.jpg`.
- `source.hidden_leaves` / `source.items[*].hidden_leaves` set strictly from IA `scandata.xml` (`addToAccessFormats="false"`).
- Note: `p0005`, `p1007`, `p2007` print `ALMACK’S` (no period), `IN THREE VOLUMES. / SECOND EDITION.`, `SAUNDERS AND OTLEY, / PUBLIC LIBRARY, CONDUIT STREET. / 1827.`

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
