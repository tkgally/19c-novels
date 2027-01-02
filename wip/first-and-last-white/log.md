# First and Last: A Novel — F. Vernon White (1873)

IA: `firstlastnovel01whit` (vol. 1, 318 leaves in `_jp2.zip` / `_scandata.xml`, 400 ppi) and `firstlastnovel02whit` (vol. 2, 310 leaves in `_jp2.zip` / `_scandata.xml`, 400 ppi); University of Illinois Urbana-Champaign.
Eligibility: re-checked 2027-01-02 (`check_duplicate.py` PASS: 0 matches ≥ 10.0% across 451 published novels; highest: `sedgeborough-world-farebrother` at 0.02%, 16/81841 shared 8-word sequences).

## Status
Stage reached: Stage 1 (fetch, prep, visual check, images, Drive cache) | Next step: Stage 2 Pro drafting.

## Page map
### Volume I (`firstlastnovel01whit`, offset 0, 318 leaves: `p0000`–`p0317`)
- `p0000` blank/dark (`Delete`, `addToAccessFormats="false"`)
- `p0001` front cover (blind-stamped Samuel Tinsley monogram; no printed title)
- `p0002` front pastedown (UIUC bookplate `823 W5832f v.1`)
- `p0003` front flyleaf (pencilled `823 W5832f v.2`)
- `p0004` IA digitization notice
- `p0005`–`p0006` blank flyleaves
- `p0007` half-title (`FIRST AND LAST.`)
- `p0008` blank verso
- `p0009` title page (`VOL I.`; used for `images/cover.jpg`)
- `p0010` printer’s imprint (`MANCHESTER: JOHN HEYWOOD, EXCELSIOR PRINTING WORKS, HULME HALL ROAD.`)
- `p0011` Contents (Ch. I–XVI; printed typo: Ch. VII listed as `185` for `135`)
- `p0012` blank verso
- `p0013`–`p0292` body text, printed pp. [1]–280 (Ch. I–XVI, continuous; colophon at foot of `p0292`; Ch. I headpiece ornament cropped as `images/ornament-headpiece.jpg`)
- `p0293`–`p0308` Samuel Tinsley’s New Publications (March, 1873), 16 pp. (not transcribed)
- `p0309`–`p0311` blank flyleaves/endpapers
- `p0312` back cover (UIUC barcode)
- `p0313` blank/dark (`Delete`, `addToAccessFormats="false"`)
- `p0314`–`p0315` color cards (`addToAccessFormats="false"`)
- `p0316`–`p0317` white cards (`addToAccessFormats="false"`)

### Volume II (`firstlastnovel02whit`, offset 1000, 310 leaves: `p1000`–`p1309`)
- `p1000` blank/dark (`Delete`, `addToAccessFormats="false"`)
- `p1001` front cover (blind-stamped Samuel Tinsley monogram)
- `p1002` front pastedown (UIUC bookplate `823 W5832f v.2`)
- `p1003` front flyleaf (pencilled `823 W5832f v.2`)
- `p1004` IA digitization notice
- `p1005`–`p1006` blank flyleaves
- `p1007` half-title (`FIRST AND LAST.`)
- `p1008` blank verso
- `p1009` title page (`VOL II.`)
- `p1010` printer’s imprint (`MANCHESTER: JOHN HEYWOOD, EXCELSIOR PRINTING WORKS, HULME HALL ROAD.`)
- `p1011` Contents (Ch. I–XXIV)
- `p1012` blank verso
- `p1013`–`p1227` body text, printed pp. [1]–215
- `p1228`–`p1229` duplicate uncropped/skewed scans of pp. 216–217 (`Delete`, `addToAccessFormats="false"`; replaced cleanly by `p1230`–`p1231`)
- `p1230`–`p1284` body text, printed pp. 216–270 (ends `THE END.` + printer colophon)
- `p1285`–`p1300` Samuel Tinsley’s New Publications (March, 1873), 16 pp. (not transcribed)
- `p1301`–`p1303` blank flyleaves/endpapers
- `p1304` back cover (UIUC barcode)
- `p1305` blank/dark (`Delete`, `addToAccessFormats="false"`)
- `p1306`–`p1307` color cards (`addToAccessFormats="false"`)
- `p1308`–`p1309` white cards (`addToAccessFormats="false"`)

Drafting ranges:
- Vol. 1: `p0007,p0009-p0011,p0013-p0292` (284 leaves)
- Vol. 2: `p1007,p1009-p1011,p1013-p1227,p1230-p1284` (274 leaves)
- Total: 558 leaves.

Scan check: all 16 contact sheets (`sheet-01.jpg`–`sheet-16.jpg`) and 15 full-size leaves (`p0001`, `p0009`, `p0010`, `p0011`, `p0013`, `p0150`, `p0292`, `p1009`, `p1010`, `p1011`, `p1013`, `p1228`, `p1230`, `p1231`, `p1284`) checked 2027-01-02; problems: none (Vol. 2 `p1228`–`p1229` are UIUC `Delete` duplicates replaced cleanly by `p1230`–`p1231`).

## Decisions
- `images/cover.jpg` cropped from Vol. I title page `p0009` (colour, 615×1000) because the cloth cover `p0001` carries only the blind-stamped publisher monogram and no title.
- `images/ornament-headpiece.jpg` cropped from `p0013` (greyscale, 600×211); winged dragons headpiece ornament used on Chapter I openings.
- Printed typo on Vol. I Contents (`p0011`): Ch. VII listed as `185` (actual printed page `135`). Keep as printed in JSON (`[[corr 185|135]]` to be decided during Stage 2/3 review).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1 (fetch/prep/cache) | 2027-01-02 | worker `book-firstlast` | 628 | Both vols fetched, prepped, checked; `cover.jpg` and `ornament-headpiece.jpg` saved. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
