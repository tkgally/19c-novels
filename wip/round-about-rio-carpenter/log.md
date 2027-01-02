# Round about Rio — Frank D. Y. Carpenter (1884)

IA: `roundaboutrionov00carprich` (University of California Libraries; 432 leaves, 500 ppi; `scandata.xml` inside `scandata.zip`).
Eligibility: re-checked 2027-01-02 (`data/queue.json`): English novel by Frank D. Y. Carpenter (Chicago: Jansen, McClurg & Company, 1884; copyright 1883). Complete 500 ppi scan with `_jp2.zip` (432 leaves; text runs continuously from printed p. [5] on `p0011` to printed p. 415 on `p0421`). `check_duplicate.py` PASS: 0 matches ≥ 10.0% across 451 published novels (highest: `tremaine-ward`: 0.01%, 8/105,537 shared 8-word sequences).

## Status
Stage reached: Stage 1 complete (scans vetted, cover cropped, Drive cache uploaded) | Next step: Stage 2 Pro draft (`--pages p0007-p0421`)

## Page map
- `p0001`: front cover (dark green cloth, gilt title “ROUND ABOUT RIO.”, palm alley; cropped to `images/cover.jpg`)
- `p0002`: front pastedown (Bancroft Library bookplate)
- `p0003`–`p0005`: blank front flyleaves / endpapers
- `p0006`: IA digitization stamp (Microsoft / Internet Archive, 2007)
- `p0007`: title page (`ROUND ABOUT RIO. / BY / FRANK D. Y. CARPENTER. / CHICAGO: / JANSEN, McCLURG & COMPANY. / 1884.`; handwritten pencil “De Yeaux” over “D. Y.” ignored)
- `p0008`: copyright page (`COPYRIGHT, / BY JANSEN, McCLURG & CO. / 1883.`; printer’s mark `PRESS OF KNIGHT & LEONARD, CHICAGO`; handwritten call number `F2509 / .1 / .C3`)
- `p0009`: Contents (printed p. [3], Chapters I–XX)
- `p0010`: Contents cont. (printed p. 4, Chapters XXI–XXXV)
- `p0011`–`p0421`: body text, Chapters I–XXXV (printed pp. [5]–415, continuous with no gaps or duplicates)
- `p0422`–`p0426`: blank rear flyleaves / endpapers
- `p0427`: rear pastedown (UC Berkeley barcode slip `C035185121`)
- `p0428`: back cover
- `p0429`: absent in `_jp2.zip` and `scandata.xml`
- `p0430`–`p0431`: colour cards (`addToAccessFormats="false"`)
- `p0432`–`p0433`: white cards (`addToAccessFormats="false"`)

No internal `[[blank]]` versos, no plates or in-text illustrations, no `Delete` duplicates, no torn or obscured pages.
Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`) and 14 full-size leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0010`, `p0011`, `p0045`, `p0101`, `p0158`, `p0209`, `p0285`, `p0355`, `p0416`, `p0421`) inspected 2027-01-02; problems: none.

## Decisions
- `cover.jpg` cropped from full-size colour `p0001.jpg` (640×1000 px, 116 KB).
- Ignore handwritten library annotations (“De Yeaux” on title page, call number on copyright page, “Bancroft Library” stamp on Contents).
- `source.hidden_leaves`: `[430, 431, 432, 433]` (only `addToAccessFormats="false"` leaves from `scandata.xml`).
- No illustrations inside the body; small Knight & Leonard printer’s mark on `p0008` is omitted from reading editions.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1. Prep & vet | 2027-01-02 | — | `p0001`–`p0433` (432 leaves) | Clean 500 ppi UC scan; `check_duplicate` PASS (0.01%) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
