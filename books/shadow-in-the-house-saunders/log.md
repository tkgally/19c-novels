# The Shadow in the House: A Novel — John Saunders (1861)

Slug: `shadow-in-the-house-saunders`
IA: `shadowinhousenov00saun` (Library of Congress, 414 leaves, 1 vol., New York: M. Doolady, 49 Walker Street, 1861)

## Status
Stage 1 (scan verification & Drive cache) complete; preparing Stage 2 Pro draft (393 pages: `p0009,p0011-p0013,p0015-p0403`).

## Leaf / page map
- `p0000`: Color card (skip)
- `p0001`–`p0008`: Boards / blank endpapers / flyleaves (skip)
- `p0009`: Title page (`THE SHADOW IN THE HOUSE. / A Novel. / BY JOHN SAUNDERS. / NEW YORK: / M. DOOLADY, 49 WALKER STREET. / 1861.`) — also used as `images/cover.jpg`
- `p0010`: Blank verso (skip)
- `p0011`–`p0013`: Contents (pp. [iii]–v)
- `p0014`: Blank verso (skip)
- `p0015`–`p0403`: Body text, Chapter I–Chapter XXXI, printed pp. [7]–395 (`p0403` ends `THE END.`) — wait, confirm printed folio on `p0403` during draft/preflight
- `p0404`–`p0411`: Blank flyleaves / endpapers (skip)
- `p0412`: Library of Congress barcode (skip)
- `p0413`: Color card (skip)

Total pages to transcribe: **393** (`p0009`, `p0011`–`p0013`, `p0015`–`p0403`).

## Scan completeness check
- Inspected all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`) and full-size leaves `p0009`, `p0015`, `p0403`, `p0404`.
- `_scandata.xml`: 414 leaves, zero internal Delete leaves (only `p0000` and `p0413` Color Cards), zero page number gaps.
- Clean 19th-century typography, crisp greyscale scan, no illustrations.

## Stage 2–4 verification & preflight
- **Pro draft (`Model: "pro"`):** 393/393 pages transcribed directly from scans across 10 batches (`0` recitation blocks).
- **Flash second pass (`Model: "flash"`):** 393/393 verified, 16 corrections applied, 0 skipped, 0 unjudged `[[cont]]` or markup edits, 0 length outliers.
- **Blind Pro judge (`Model: "pro"`):** 16 spots on 15 pages (`draft: 5, verified: 11`).
- **Scan-crop & preflight edits:**
  - Removed running head `# Contents.` on `p0012`–`p0013` and drop-head book title on `p0015`.
  - Added blank versos `p0010.txt` and `p0014.txt` (`[[page ?]]\n\n[[blank]]\n`).
  - Added `keep_hyphens: ["p0164"]` (`to-night`).
  - Marked 5 crop-verified printer’s errors: `p0260` `opened[[corr .|,]] and`, `p0316` `[[corr bnt|but]]`, `p0336` `[[corr aud|and]]`, `p0366` `[[corr pnt|put]]`, `p0402` `[[corr paùse|pause]]`.
- **`worddiff.py` vs IA `_djvu.txt`:** `djvu=103933 ours=100901 flagged=73` — all flagged items are running headers / title-page OCR noise; 0 dropped lines or words.
- **Preflight stamp:** `preflight PASS: shadow-in-the-house-saunders v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, quote-balance 7, contents 1, verse-joins 1, accents 1, rare-forms 7, serial-commas 4, missing-stop 2, lowercase-after-stop 1, catchwords 1 — tools@745ac03b5 2026-12-25`
