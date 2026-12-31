# vigor-scoville — *Vigor* (Joseph Alfred Scoville, 1864)

- **IA identifier:** `vigornovel00scoviala` (University of California Libraries / UCLA, 400 ppi, `_jp2.zip` 219.6 MB, `_djvu.txt` 1.2 MB, no `_scandata.xml`).
- **Edition:** New York: Carleton, Publisher, 413 Broadway, MDCCCLXIV (1864). Published under the pseudonym “Walter Barrett, Clerk.” Copyright notice on p0010 reads “in the year 1863.”
- **Prepared leaves:** 448 greyscale JPEGs (height 1800 px, width 1090–1190 px, 152.1 MB total), packed into 20 zip parts in Google Drive subfolder `vigor-scoville`.
- **Contact sheets:** All 12 sheets (`sheet-01.jpg`–`sheet-12.jpg`) inspected visually, plus full-size inspections of `p0001`, `p0009`, `p0010`, `p0011`, `p0013`, `p0014`, `p0016`, `p0100`, `p0200`, `p0300`, `p0400`, `p0434`, and `p0435`. Zero height outliers (>10% from median). Print is clear and continuous with no missing, duplicated, clipped, or obscured text pages.
- **Note on leaf numbering:** IA’s jp2 archive skips `p0445` (between back board `p0444` and colour card `p0446`), so the 448 leaves are numbered `p0001`–`p0444` and `p0446`–`p0449`.

## Leaf / page map

| Leaves | Printed pages | Contents |
|---|---|---|
| `p0001` | — | Outer front board (dark cloth, blind-stamped Carleton device, no title) |
| `p0002` | — | Inside front board / pastedown |
| `p0003`–`p0004` | — | Front flyleaf with handwritten ownership signature (1865); blank verso |
| `p0005`–`p0006` | — | Second front flyleaf with handwritten notes; blank verso (show-through) |
| `p0007`–`p0008` | — | Blank leaf; blank verso (show-through) |
| `p0009` | [1] / [3] | Title page: *VIGOR. A Novel.* by Walter Barrett, Clerk (used for `images/cover.jpg`) |
| `p0010` | [2] / [4] | Copyright notice (Geo. W. Carleton, 1863) |
| `p0011` | [5] | Dedication to James Gordon Bennett, Esq. (dated Feb. 22, 1864) |
| `p0012` | [6] | Blank verso |
| `p0013`–`p0434` | [7]–428 | Novel text (`printed_page = leaf - 6`), Chapters I–LXVII, ending `THE END` on p0434 (p. 428) |
| `p0435`–`p0440` | [1]–6 (ads) | Back publisher’s advertisements (Carleton, 413 Broadway, New York) |
| `p0441` | — | Blank rear endpaper |
| `p0442` | — | UCLA Southern Regional Library Facility non-renewable slip |
| `p0443` | — | Inside back board / pastedown with library barcodes |
| `p0444` | — | Outer back board (dark cloth, blind-stamped Carleton device) |
| `p0446`–`p0447` | — | Colour calibration cards |
| `p0448`–`p0449` | — | Blank white end leaves |

## Special leaves & images

- `hidden_leaves`: `[]` (no `_scandata.xml` on IA)
- Plates / illustrations: none
- `images/cover.jpg`: full-size colour title page `p0009` resized to 606 × 1000 px (outer cloth board carries no book title). Visually verified.

## Status

Ready to publish v1 (2026-12-31).
- Draft: 432 pages, direct Gemini Pro (`0` recitation blocks, `0` OCR fallback).
- Second pass: Gemini Flash verified 432/432 pages (39 corrections applied, 0 skipped, including restoring a dropped line on `p0217`).
- Blind judge: 38 spots on 27 pages judged by fresh Gemini Pro (`judge/report.txt`: 37 verified, 1 draft, 0 low-confidence).
- Word-stream check (`worddiff.py` vs. IA `_djvu.txt`): 189,147 DJVU vs. 186,486 ours; only 2 flagged items (worn italic chapter subtitle OCR noise on `p0153` and `p0160`, zero dropped body text).
- Printer's errors marked `[[corr]]`: 25 (`p0013` `occnpied`, `p0057` `adviee`, `p0059` `informtion`, `p0071` `deseended`, `p0083` `sqandered`, `p0084` `bnt`, `p0087` `youself`, `p0113` `oue`, `p0115` `sinee`, `p0149` `shonld`, `p0151` `occupaut`, `p0154` `thouands`, `p0161` `bè`, `p0190` `earestly`, `p0196` `wiil`, `p0216` `aud`, `p0223` `louger`, `p0271` `iu`, `p0295` `aughing`, `p0298` `sfter`, `p0334` `vacaut`, `p0341` `surrouded`, `p0350` `hosom`, `p0385` `respose` and `repeiled`).
- Added `divisions` (`p0009` titlepage, `p0011` dedication, `p0013` chapter, `p0435` ads `reading: false`); removed publisher device tags on `p0009`/`p0435` and redundant drop-head `VIGOR.` on `p0013`.
- Preflight: `preflight PASS: vigor-scoville v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, folios 3, quote-balance 13, verse-joins 1, rare-forms 3, serial-commas 2, missing-stop 3, lowercase-after-stop 8, catchwords 1 — tools@c9a3ed7df 2026-12-31`
