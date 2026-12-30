# Strive and Thrive: A Tale — Mary Howitt (1849; 1st ed. 1840)

IA: strivethrivetal00howi (Robarts - University of Toronto; 202 leaves).
`hidden_leaves` (from `_scandata.xml` `addToAccessFormats="false"`): `[0, 170, 171, 197, 198, 199, 200, 201]`.

## Status
Stage reached: Stage 4 (structure, crop checks, preflight PASS, worddiff OK) | Next step: Stage 5 (publish)

## Page map
- `p0000` deleted blank/scan border (hidden)
- `p0001` dark embossed cloth front cover with Robarts barcode sticker (title not clearly readable; title page `p0011` used for `cover.jpg`)
- `p0002` blank endpaper
- `p0003` endpaper with handwritten inscription (`... 1851 ...`)
- `p0004`–`p0007` blank leaves
- `p0008` frontispiece steel engraving (`Franklin, del` / `Davenport, fc.`) → cropped as `images/p0008-1.jpg` (775×1000, greyscale)
- `p0009` engraved vignette title page (`NEW YORK / D. APPLETON & CO. 200 BROADWAY.`) → vignette cropped as `images/p0009-1.jpg` (818×1000, greyscale)
- `p0010` IA digitization notice (University of Toronto, 2010; marked `[[blank]]`)
- `p0011` printed title page (`STRIVE AND THRIVE: A TALE.. BY MARY HOWITT`, New York & Philadelphia, D. Appleton & Co. / George S. Appleton, MDCCCXLIX; pencil cataloguer marks) → cropped as `images/cover.jpg` (610×1000, colour)
- `p0012` verso of title page (University of Toronto Library stamp, `SEP 1 1966`, `1116362`; no copyright notice; marked `[[blank]]`)
- `p0013` printed Contents (`CHAP. I.` through `XVII.` and `Conclusion`, pp. 1–172)
- `p0014` blank verso of Contents (marked `[[blank]]`)
- `p0015`–`p0169` main text, printed pp. [1]–155 (Chapters I–XVI)
- `p0170` zoomed-out duplicate scan of printed p. 156 (IA `Delete`, hidden — skipped)
- `p0171` zoomed-out duplicate scan of printed p. 157 (IA `Delete`, hidden — skipped)
- `p0172`–`p0191` main text, printed pp. 156–175 (Chapters XVI–XVII and Conclusion, ending `THE END.`)
- `p0192`–`p0194` blank endpapers
- `p0195` Robarts library pocket (`H&SS A 3766`)
- `p0196` back cover
- `p0197` deleted dark edge (hidden)
- `p0198`–`p0199` colour cards (hidden)
- `p0200`–`p0201` white cards (hidden)

Scan check: all 6 contact sheets, pixel-extent height scan (all 202 leaves 1083–1200×1800, zero aspect-ratio outliers), and full-size inspection of `p0001`, `p0008`, `p0009`, `p0011`, `p0012`, `p0013`, `p0015`, `p0025`, `p0055`, `p0085`, `p0115`, `p0145`, `p0169`–`p0173`, `p0185`, `p0191` checked 2026-12-30. Problems: `p0170`–`p0171` are duplicate zoomed-out scans of pp. 156–157 (properly flagged `Delete`/hidden in IA scandata; clean full-frame scans are `p0172`–`p0173`). Lightly worn ink on left margin of `p0025` (p. 11), fully legible. Printed title page `p0011` has double period `A TALE..` and pencil cataloguer marks.

## Transcription range
`--pages p0011,p0013,p0015-p0169,p0172-p0191` (177 drafted pages; plus `p0008.txt`, `p0009.txt` for frontispiece/vignette and `p0010.txt`, `p0012.txt`, `p0014.txt` marked `[[blank]]` = 182 page files total).

## Decisions
- Front cover `p0001` is dark embossed cloth with a library barcode and no clearly legible title, so the printed title page `p0011` is used for `images/cover.jpg`.
- Frontispiece (`p0008`) renamed to `images/p0008-1.jpg` (matching `frontispiece: "p0008-1"` in `book.json`) and engraved vignette (`p0009`) kept as `images/p0009-1.jpg`.
- Duplicate zoomed-out leaves `p0170` and `p0171` are omitted from transcription.
- Removed drop-head title `STRIVE AND THRIVE` above `# Chapter I.` on `p0015`.
- Added `"p0046"` (`thirty-|five`) to `keep_hyphens`; `p0127` (`warm-|est`) and `p0186` (`com-|plaining`) join cleanly without hyphens.
- Stage 4 magnified crop checks:
  - `p0027` (`béauty`): unmistakably printed with acute accent `é` (wrong-sort type) → `[[corr béauty|beauty]]`.
  - `p0138` (`brother`): worn/ink-dropped `h` ascender → keep `brother`.
  - `p0153` (`fellow`): worn/broken first `l` stem → keep `fellow`.
  - `p0143` (`Farewell!`): upright roman.
  - `p0155` (`was`, `brandy`): both upright roman.
  - `p0191` (`rrght`): wrong-sort `r` for `i` → `[[corr rrght|right]]`.
  - `p0089` (`fire. and,`) and `p0139` (`Museum. and`): period printed before lowercase `and` → `[[corr fire.|fire,]]` and `[[corr Museum.|Museum,]]`.
  - Quote errors confirmed on scans (`p0042` stray `”`, `p0045` missing opening `“`, `p0076` missing opening `“`, `p0100` `“` for `”`, `p0115` missing opening `“`, `p0130` `”` for `“`, `p0178` `‘` for `“`) → marked with `[[corr]]`.
  - `p0011` title page `A TALE..` → `[[corr A TALE..|A TALE.]]`.
  - Total `[[corr]]` markers: **12**.
  - Remaining `quote-balance` looks (`p0039`, `p0117`, `p0163`, `p0169`) verified as valid page-turn continuations or original multi-clause indirect speech.
- `worddiff.py`: `worddiff (p0): djvu=37974 ours=36878 flagged=4` — all 4 flags are IA front/back matter noise or garbled OCR headers (`p0011`, `p0013`, `p0044`, `p0191`); 0 dropped text lines.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | book-howitt | 177 todo | IA fetch, prep, contact sheets, Drive cache (5 parts), crops, prepare-draft (8 batches) |
| 4 | 2026-12-30 | book-howitt | 182 files | Crop checks, 12 `[[corr]]`, metadata/summary, worddiff OK, preflight PASS |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: strive-and-thrive-howitt v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, quote-balance 4, serial-commas 4 — tools@49ebb166f 2026-12-30` | — | epubcheck 0/0/0; ODT LibreOffice OK |
