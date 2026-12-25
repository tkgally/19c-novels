# John Temple, Merchant Adventurer, Convict and Conquistador — Ralph Anthony Durand (1911)

Slug: `john-temple-durand`
IA: `johntemplemercha00dura` (Library of Congress, 426 leaves, 1 vol., New York: The Macmillan Company, 1911)

## Status
Stage 1 (scan verification, images, & Drive cache) complete; draft batches prepared (378 text pages + 8 plates + map). Waiting for book 1 Flash wave / book 2 Pro wave.

## Leaf / page map
- `p0000`: Color card (skip)
- `p0001`: Front cloth cover (`JOHN TEMPLE / RALPH DURAND`) — used as `images/cover.jpg`
- `p0002`–`p0010`: Endpapers, half-title (`p0007`), frontispiece plate (`p0010`, `images/p0010-1.jpg`)
- `p0011`: Title page (`JOHN TEMPLE / MERCHANT ADVENTURER, CONVICT / AND CONQUISTADOR / A NOVEL / BY / RALPH DURAND / New York / THE MACMILLAN COMPANY / 1911`)
- `p0012`: Copyright/imprint verso (skip)
- `p0013`: Dedication
- `p0015`–`p0017`: Foreword (pp. vii–ix)
- `p0019`–`p0020`: Contents & List of Illustrations (pp. xi–xii)
- `p0021`: Half-title (skip)
- `p0023`–`p0407`: Body text, Prologue + Chapters I–XXVII, pp. [1]–371 (`p0407` ends `...forgotten.`), interrupted by 7 inserted full-page plates (each with a blank verso):
  - `p0042` (`images/p0042-1.jpg`, verso `p0041` blank)
  - `p0066` (`images/p0066-1.jpg`, verso `p0065` blank)
  - `p0228` (`images/p0228-1.jpg`, verso `p0227` blank)
  - `p0262` (`images/p0262-1.jpg`, verso `p0261` blank)
  - `p0354` (`images/p0354-1.jpg`, verso `p0353` blank)
  - `p0372` (`images/p0372-1.jpg`, verso `p0371` blank)
  - `p0404` (`images/p0404-1.jpg`, verso `p0403` blank)
- `p0409`: Map of South-East Africa (`images/p0409-1.jpg`, verso `p0408` blank)
- `p0411`–`p0425`: Macmillan ads, endpapers, LC barcode, color card (skip)

## Scan completeness check
- Inspected all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`).
- `_scandata.xml`: 426 leaves, zero internal Delete leaves (only `p0000` and `p0425` Color Cards). All 7 apparent folio steps match the 7 inserted full-page illustration plates.
- Clean 1911 typography, crisp LoC scan.

## Stage 2–4 verification & preflight
- **Pro draft + `ocr_fallback.py`:** 24 direct Pro pages + 354 `ocr_fallback.py` Pro JSONL pages (`7` skipped patches out of thousands, surgical Option A + deterministic line-join of 479 blocks).
- **Flash second pass (`Model: "flash"`):** 378/378 verified, 53 corrections applied, 0 skipped, 0 length outliers.
- **Blind Pro judge (`Model: "pro"`):** 15 spots on 15 pages (`verified: 11, draft: 4`), 10 items in `judge/report.txt`.
- **Images:** `images/cover.jpg` (front cloth cover `p0001`), frontispiece (`p0010-1.jpg`), 7 full-page illustration plates (`p0042-1`, `p0066-1`, `p0228-1`, `p0262-1`, `p0354-1`, `p0372-1`, `p0404-1`), and map of South-East Africa (`p0409-1.jpg`).
- **Preflight fixes:** added 13 blank internal versos (`[[page ?]]\n\n[[blank]]\n`), removed drop-head title on `p0023`, added `keep_hyphens: ["p0107"]` (`master-gunner`).
- **Preflight stamp:** `preflight PASS: john-temple-durand v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, quote-balance 6, note-tail 1, drop-head-title 1, rare-forms 7, serial-commas 1, missing-stop 5, lowercase-after-stop 1 — tools@458542428 2026-12-25`
