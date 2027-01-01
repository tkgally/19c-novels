# Leola — John A. Griffin (1890)

IA: `leolaanovel00grif` (The Library of Congress; 114 leaves, 300 ppi).
Eligibility: re-checked 2027-01-01: English novel in one volume by John A. Griffin (Troy, N.Y.: Published by the author, 1890). No duplicate author or title in `data/queue.json`; `check_duplicate.py` PASS (0 matches ≥ 10.0% across 426 published novels; highest: `saint-leger-kimball` at 0.05%, 9/16408 shared 8-word sequences).

## Status
Stage reached: Pro draft normalized (89/89, 0 blocks); verify batches prepared | Next step: Flash second-pass verify (`wip/leola-griffin/verify/batches/batch-01.md`–`batch-04.md`).

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover cloth (LC call-number label)
- `p0002`–`p0006`: blank endpapers/flyleaves
- `p0007`: illustrated front paper wrapper (“LEOLA. A Great Novel By John A. Griffin.”) — used for `images/cover.jpg`
- `p0008`: local advertisement leaf (Max Grimm, J. H. Van Hoevenbergh) — not transcribed
- `p0009`: half-title (“LEOLA.”)
- `p0010`: blank verso
- `p0011`: title page (“LEOLA. —BY— JOHN A. GRIFFIN, TROY, N. Y. PUBLISHED BY THE AUTHOR.”)
- `p0012`: copyright verso (“COPYRIGHT, 1890, BY JOHN A. GRIFFIN.”)
- `p0013`–`p0014`: contents (pp. [ix]–x)
- `p0015`–`p0097`: novel text (pp. [11]–93, offset +4; Chapters I–XIV, ending “THE END.” on `p0097`)
  - Ch. I `p0015`–`p0022` (pp. 11–18)
  - Ch. II `p0023`–`p0032` (pp. 19–28)
  - Ch. III `p0033`–`p0035` (pp. 29–31)
  - Ch. IV `p0036`–`p0041` (pp. 32–37)
  - Ch. V `p0042`–`p0045` (pp. 38–41)
  - Ch. VI `p0046`–`p0051` (pp. 42–47)
  - Ch. VII `p0052`–`p0057` (pp. 48–53)
  - Ch. VIII `p0058`–`p0064` (pp. 54–60)
  - Ch. IX `p0065`–`p0068` (pp. 61–64)
  - Ch. X `p0069`–`p0075` (pp. 65–71)
  - Ch. XI `p0076`–`p0081` (pp. 72–77)
  - Ch. XII `p0082`–`p0092` (pp. 78–88)
  - Ch. XIII `p0093`–`p0095` (pp. 89–91)
  - Ch. XIV `p0096`–`p0097` (pp. 92–93; printed contents mistakenly gives 92–100)
- `p0098`–`p0106`: local Troy/Albany/Rutland business advertisements — not transcribed
- `p0107`–`p0111`: blank leaves
- `p0112`: back cover with LC barcode label
- `p0113`: colour card (`hidden_leaves`)

Scan check: all 3 contact sheets (`sheet-01.jpg`–`sheet-03.jpg`) and full-size sample leaves (`p0007`, `p0011`, `p0012`, `p0013`, `p0014`, `p0015`, `p0055`, `p0097`) checked 2027-01-01. Height uniformly 1800 px, width 1023–1067 px (except colour cards 1200×1800). No missing, duplicated, clipped, or torn pages. No interior illustrations or ornaments.

## Decisions
- `source.hidden_leaves`: `[0, 113]` (only IA `addToAccessFormats="false"` colour cards).
- `images/cover.jpg` cropped from full-colour `p0007` (593×1000, 121 KB), illustrated front paper wrapper with clearly readable title and author.
- Transcribed range: `p0009`–`p0097` (89 leaves: half-title through `THE END.`); outer covers and local business ads (`p0008`, `p0098`–`p0106`) are omitted.
- Drive cache folder `leola-griffin`: `137qTXRCzbnfc7D2pVJtu_1FXsZKWvw1R` (3 zip parts, 22.0 MB).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2027-01-01 | Gemini Pro | `p0009`–`p0097` (89) | 89/89 complete, 0 recitation blocks; `normalize.py` changed 35 files. Drafter flags to check: `p0093`–`p0094` letter formatting; `p0018` `ax`, `p0027` `accouchment`, `p0031` `good look`, `p0038` `saphires`, `p0057` `tranformed`, `p0069` `straihgt`/`lieing`. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
