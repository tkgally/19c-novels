# An American in New York — Opie Read (1905)

IA: `cu31924022499721` (Cornell University Library; 378 leaves; 300 ppi, Kirtas APT 2400).
Title page: *An American in New York: A Novel of Today* by Opie Read. Illustrated by Emlen McConnell and Howard Heath. 1905. Thompson & Thomas, Chicago.
Copyright page (`p0009`): Copyright, 1904 by The Curtis Publishing Company; Copyright, 1905 by Opie Read. All Rights Reserved.
Bibliographic note: `6 p. l., 17–356 p. 20 cm`.

## Status
Stage reached: Prep complete (IA fetched, working leaves & contact sheets checked, Drive cached, 10 crops verified, 15 draft batches prepared) | Next step: Draft batches (waiting for coordinator wave go-ahead).
Drive cache: folder `an-american-in-new-york-read` (`1Z9xV7tVLWruiSPIKJS1aQwu6dPcdvtwS`), 10 parts, 75.5 MB.

## Page map
- `p0000`: Front cover (red cloth with stamped title, author, and peacock/figure illustration; used for `images/cover.jpg`)
- `p0001`: Front pastedown with Cornell University Library bookplate (Sage Endowment Fund 1891)
- `p0002`: Front flyleaf with barcode `3 1924 022 499 721` and call number `PS 2679.R6A5 1905`
- `p0003`: Digitization notice
- `p0004`–`p0006`: Blank leaves
- `p0007`: Frontispiece plate — “Bowed with a grace that was not unbecoming.” (`images/plate-frontispiece.jpg`, Howard Heath 1905)
- `p0008`: Title page (note: subtitle printed “A Novel of Today”; IA metadata reads “to-day”)
- `p0009`: Copyright page (`A740049` handwritten above copyright line)
- `p0010`: Autograph Edition leaf with signature “Opie Read” (`images/autograph.jpg`)
- `p0011`: Blank
- `p0012`: Dedication (“To George W. Clawson, of St. Louis…”)
- `p0013`: Blank
- `p0014`–`p0015`: Contents (Chapters I–XXVII and Conclusion)
- `p0016`: List of Illustrations (8 plates)
- `p0017`: Blank
- `p0018`: Half-title (“An American in New York.”)
- `p0019`: Blank
- `p0020`–`p0021`: Text pp. 17–18 (Chapter I opens on `p0020`)
- `p0022`: Plate (facing p. 19) — “In future when you hear me laugh, take to your heels.” (`images/plate-019.jpg`)
- `p0023`: Blank
- `p0024`–`p0031`: Text pp. 19–26
- `p0032`: Plate (facing p. 26) — “I shall not forget the smile on the face of a brute, sitting at a table.” (`images/plate-026.jpg`, Emlen McConnell 1904)
- `p0033`: Blank
- `p0034`–`p0037`: Text pp. 27–30
- `p0038`: Plate (facing p. 31) — “Will size you up as a cheap man.” (`images/plate-031.jpg`, Emlen McConnell)
- `p0039`: Blank
- `p0040`–`p0087`: Text pp. 31–78
- `p0088`: Plate (facing p. 79) — “Been a widow long, ma’am?” (`images/plate-079.jpg`, Howard Heath 1905)
- `p0089`: Blank
- `p0090`–`p0237`: Text pp. 79–226
- `p0238`: Plate (facing p. 227) — “He’s worth more than all the money in the world.” (`images/plate-227.jpg`, Howard Heath 1905)
- `p0239`: Blank
- `p0240`–`p0353`: Text pp. 227–340
- `p0354`: Plate (facing p. 341) — “Throw.” (`images/plate-341.jpg`, Howard Heath 1905)
- `p0355`: Blank
- `p0356`–`p0365`: Text pp. 341–350
- `p0366`: Plate (facing p. 351) — “Ah,” he said, “It’s your old voice, Blandin—Jim—your old voice.” (`images/plate-351.jpg`, Howard Heath 1905)
- `p0367`: Blank
- `p0368`–`p0373`: Text pp. 351–356 (`[THE END.]` on `p0373`)
- `p0374`–`p0376`: Blank leaves
- `p0377`: Back cover (blank red cloth)

Text page arithmetic: 2 (`p0020–p0021`) + 8 (`p0024–p0031`) + 4 (`p0034–p0037`) + 48 (`p0040–p0087`) + 148 (`p0090–p0237`) + 114 (`p0240–p0353`) + 10 (`p0356–p0365`) + 6 (`p0368–p0373`) = 340 pages (pp. 17–356, continuous, no gaps).
`hidden_leaves` (strictly from `_scandata.xml` `addToAccessFormats=false`): `[]` (none).
Scan check: all 10 contact sheets and full-size sample leaves (`p0000`, `p0007`, `p0008`, `p0009`, `p0010`, `p0016`, `p0020`, `p0022`, `p0032`, `p0038`, `p0088`, `p0180`, `p0238`, `p0240`, `p0354`, `p0366`, `p0373`, `p0374`) checked 2026-12-31. Pixel dimensions uniform: all 378 leaves are `1144x1800`, 0 anomalies. Problems: none.

## Decisions
- Cover image uses front board `p0000` (clear red stamped cloth cover with title and author).
- All 8 plates cropped from full-size colour leaves without printed captions (captions will use `[[caption]]`), greyscale `--max 1000`.
- `p0010` Autograph Edition signature cropped to `images/autograph.jpg`.
- Three two-line-caption plates (`plate-019`, `plate-026`, `plate-351`) were re-cropped after visual inspection caught the first caption line; all 10 crops visually verified.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

## Status

Ready to publish v1 (2026-12-31).
- Draft: 367 pages (front matter `p0007`–`p0019` direct Gemini Pro; 7 plates + 7 blank versos; 340 prose pages `p0020`–`p0373` hit recitation filter and were drafted via local `tesseract` 5.3.4 + Gemini Pro JSONL corrections against the scans, 0 skipped patches).
- Second pass: Gemini Flash verified 367/367 pages (11 corrections applied, 0 skipped).
- Blind judge: 8 spots on 7 pages judged by fresh Gemini Pro (`judge/report.txt`).
- Word-stream check (`worddiff.py` vs. IA `_djvu.txt`): 70,608 DJVU vs. 67,852 ours; all 30 flagged items inspected (running heads and end-paper OCR noise, zero dropped body text).
- Plate image filenames normalized to `pNNNN-1.jpg`; `p0007`/`p0018` marked `kind: "front", reading: false`; `p0014`/`p0015` Contents marked `kind: "contents", reading: false`; redundant drop-head title removed on `p0020`.
- Preflight: `preflight PASS: an-american-in-new-york-read v1 — 0 to fix, 0 waived; to look at: hyphen-joins 11, quote-balance 3, accents 1, rare-forms 7, serial-commas 1, catchwords 1 — tools@14aa42fce 2026-12-31`
