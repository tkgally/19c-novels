# Leola — John A. Griffin (1890)

IA: `leolaanovel00grif` (The Library of Congress; 114 leaves, 300 ppi).
Eligibility: re-checked 2027-01-01: English novel in one volume by John A. Griffin (Troy, N.Y.: Published by the author, 1890). No duplicate author or title in `data/queue.json`; `check_duplicate.py` PASS (0 matches ≥ 10.0% across 426 published novels; highest: `saint-leger-kimball` at 0.05%, 9/16408 shared 8-word sequences).

## Status
Stage reached: Ready to publish (`preflight PASS`, v1) | Next step: `@publisher` runs `tools/publish.py leola-griffin`, `carousel.py`, `notes/metrics.md`, `notes/sessions.md`, commit/push.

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
| Draft | 2027-01-01 | Gemini Pro | `p0009`–`p0097` (89) | 89/89 complete, 0 recitation blocks; `normalize.py` changed 35 files. Drafter flags checked in Stage 4. |
| Verify | 2027-01-01 | Gemini Flash | `p0009`–`p0097` (89) | 89/89 complete, 2 corrections applied (`p0085`, `p0090`), 0 skipped, 0 unapplied, 0 `[[cont]]`/markup changes. |
| Judge | 2027-01-01 | Gemini Pro | `p0085`, `p0090` (2 spots) | Both settled for `verified` (medium); hi-res JP2 crops then confirmed `p0085` prints a wrong-sort period (`gorgeous[[corr .\|,]] beautiful`) while `p0090` has only a faint paper speck after `the` (period removed). |
| Stage 4 | 2027-01-01 | main + crops | `p0009`–`p0097` (89) | Crop-verified and applied: `p0024` (joined broken speech paragraph), `p0025` (`[[corr \|”]]`), `p0027` (`[[corr accouchment\|accouchement]]`), `p0031` (`[[corr look\|luck]]`), `p0038` (`[[corr saphires\|sapphires]]`), `p0057` (`[[corr tranformed\|transformed]]`), `p0069` (`[[corr straihgt\|straight]]`; `lieing` left as printed), `p0077` (`[[corr \|”]]`), `p0085` (`[[corr .\|,]]`), `p0090` (removed speck). `worddiff.py`: 0 dropped words/lines (`djvu=16430`, `ours=15273`, 4 flagged = wrapper/LC stamp/omitted back ads). `compile_book.py`: 17 divisions, 89 pages, 3 hyphen joins (`Lydewood`, `Montrose`, `unrivalled`). `preflight.py` PASS (epubcheck 0/0/0, ODT ok). |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: leola-griffin v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, contents 12, serial-commas 3 — tools@0b2d7224b 2027-01-01` | — | 8 `[[corr]]` markers; ~15,703 words. |
