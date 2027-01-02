# Ballantyne — Helen Campbell (1901)

IA: `ballantyneanovel00camprich` (University of California Libraries; 384 leaves; Boston: Little, Brown and Company, 1901; green cloth binding designed by Will Bradley).
Eligibility: re-checked 2027-01-02: `check_duplicate.py PASS` (0 matches >= 10.0% across 451 published novels; highest: `inlander-robertson` at 0.00%, 3/61392 shared 8-word sequences). Complete 500 ppi scan; no `_scandata.xml` file in IA item (`scandata.zip` present, no loose XML). Author Helen Stuart Campbell (1839–1918) and binding designer Will Bradley (1868–1962) both pre-1914 Rule 5 compliant.

## Status
Stage reached: Stage 1 complete (IA fetched, scan checked, cover cropped, metadata initialized, Drive cached) | Next step: Stage 2 Pro draft batches (`p0007-p0009,p0011-p0371`, omitting blank verso `p0010` during drafting and restoring as `[[blank]]` in Stage 4).

## Page map
- `p0001`: front cover (deep green cloth with lighter green Art Nouveau botanical border and gilt title/author, designed by Will Bradley) — cropped to `images/cover.jpg` (644×1000, full colour, 138 KB)
- `p0002`: inside front paste-down (University of California Ex Libris, "GIFT OF Elizabeth Whitney Putman")
- `p0003`: front flyleaf (handwritten "Clara Churchill Putnam / May 1901")
- `p0004`: blank verso
- `p0005`: front flyleaf (handwritten "Sent by some unknown friend from Boston")
- `p0006`: blank verso
- `p0007`: title page ("BALLANTYNE / A NOVEL / By HELEN CAMPBELL / ... / BOSTON · LITTLE, BROWN AND COMPANY · MDCCCCI")
- `p0008`: copyright page ("COPYRIGHT, 1901, BY LITTLE, BROWN, AND COMPANY" / "UNIVERSITY PRESS · JOHN WILSON AND SON · CAMBRIDGE, U.S.A.")
- `p0009`: dedication ("To Paulina / Critic, Helper, and Friend / Well Beloved / THIS BOOK")
- `p0010`: blank verso (`[[blank]]`)
- `p0011`–`p0371`: novel text, printed pp. [1]–361 (continuous offset `leaf - 10`; no printed Table of Contents; Book I Chapters First–Eleventh starting at `p0011`, Book II Chapters First–Twelfth starting at `p0184`; ends on `p0371` with "such solving as man may know would be together." — no printed "THE END.")
- `p0372`: blank verso
- `p0373`–`p0376`: publisher's advertisements ("NEW FICTION", 4 pp., Little, Brown, & Co.)
- `p0377`–`p0378`: blank back flyleaves
- `p0379`: library date-due slip / stamps
- `p0380`: UC Berkeley library pocket / slip
- (`p0381`: absent from IA `_jp2.zip` — skipped blank back flyleaf)
- `p0382`–`p0383`: blank inside back endpapers / paste-down
- `p0384`: back cover (cloth)
- `p0385`: back cover edge / spine

Scan check: all 10 contact sheets (`sheet-01.jpg`..`sheet-10.jpg`), pixel-extent dimension scan (n=384, median 1050×1800, min 1001×1800, max 1179×1800; only cover/endpaper leaves `p0001`, `p0382`, `p0383` exceed 8% from median), and 12 full-size leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0011`, `p0012`, `p0099`, `p0183`, `p0261`, `p0344`, `p0371`, `p0373`) checked 2027-01-02; problems: none. Very crisp, clean, evenly lit print throughout. Faint blind-perforation "UNIV. OF CALIFORNIA" stamp appears in top/middle margins of early leaves (`p0007`, `p0008`, `p0011`, `p0012`) without obscuring any text.

## Decisions
- `hidden_leaves`: `[]` (no loose `_scandata.xml` with `addToAccessFormats="false"` in IA item).
- Cover image: `images/cover.jpg` extracted in full RGB from `ballantyneanovel00camprich_0001.jp2` and cropped (`0,0,1,1`, `--max 1000`, 644×1000, 138 KB). No interior plates or illustrations present; only typographic chapter rules and tiny title-page leaf ornament (omitted). **Recommended to feature** in the cover carousel (distinctive Will Bradley green/gilt Art Nouveau binding).
- Draft `--pages` range: `p0007-p0009,p0011-p0371` (364 pages: title page `p0007`, copyright `p0008`, dedication `p0009`, novel text `p0011`–`p0371`). Blank verso `p0010` omitted from drafting and to be added as `[[blank]]` in Stage 4 (365 page files total). Publisher ads `p0373`–`p0376` omitted from drafting.
- Note on `p0007` title page: check `MDCCCCI` vs `1901`; note on `p0184` (Book II, Chapter First): confirm part division during Stage 4.
- Drive cache: 10 parts (75.7 MB) uploaded to `19C Novels/ballantyne-campbell` (folder id `1974TtaVduxd6De8X2toBcoBvJ2ykHjZh`), recorded in `source.json`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2027-01-02 | book-ballantyne | 384 leaves (364 to draft) | IA fetched, `check_duplicate` PASS (0.00%), all 10 contact sheets + 12 full-size leaves verified, `cover.jpg` cropped, metadata initialized, Drive cache uploaded |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
