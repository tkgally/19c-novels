# Delilah of Harlem — Richard Henry Savage (1893)

IA: `delilahofharlems00sava` (Fisher - University of Toronto; 348 leaves, 360 ppi).
Eligibility: checked 2026-12-22 in `data/queue.json`: original English novel published in 1893 (London: George Routledge & Sons, Limited; Richard Henry Savage, 1846–1903); complete 348-leaf scan on IA (`_jp2.zip`); no free digital reading edition elsewhere; no post-1914 trade/scholarly print edition; author died >70 years ago.

## Status
Stage reached: Stage 2 complete (328/328 drafted: 10 Pro direct + 318 `ocr_fallback.py` with 0 skipped patches; normalized; 14 Flash verify batches prepared) | Next step: Flash second-pass verification waves.

## Page map
- `p0000`: colour card (IA hidden)
- `p0001`: pictorial yellowback front cover (“DELILAH OF HARLEM / BY RICHARD HENRY SAVAGE / AUTHOR OF ‘MY OFFICIAL WIFE.’”) — used for `images/cover.jpg`
- `p0002`–`p0004`: inside front cover and front endpaper commercial ads (Aspinall’s Enamel, Keating’s Cough Lozenges, Borwick’s Baking Powder; Routledge’s Railway Library Advertiser: Eno’s “Fruit Salt”, Mellin’s Food) — omitted
- `p0005`: title page (`DELILAH OF HARLEM / A STORY OF THE NEW YORK CITY OF TO-DAY / BY / RICHARD HENRY SAVAGE / … / LONDON / GEORGE ROUTLEDGE & SONS, LIMITED / … / 1893 / [All rights reserved]`)
- `p0006`: title page verso (boxed list: `NOVELS BY RICHARD HENRY SAVAGE`)
- `p0007`–`p0009`: Contents (pp. [3]–5)
- `p0010`: blank verso of Contents (p. [6])
- `p0011`–`p0012`: Book I (“The Spider’s Parlor”), Chapter I, pp. [7]–8
- `p0013`–`p0014`: bound-in illustrated commercial advertising slip (“Brooke’s Soap, Monkey Brand”) inserted between pp. 8 and 9 (`scandata.xml` misnumbers these as pp. 9–10 and restarts at 9 on `p0015`) — omitted; text flows continuously from `p0012` (“keep a golden cage for a woman”) to `p0015` (“of his own set.”)
- `p0015`–`p0103`: Book I continued, pp. 9–97 (Ch. I cont.; Ch. II on `p0028` p. 22; Ch. III on `p0044` p. 38; Ch. IV on `p0060` p. 54; Ch. V on `p0081` p. 75; ends half-page on `p0103` p. 97)
- `p0104`–`p0219`: Book II (“In the Toils”), pp. 98–213 (Ch. VI on `p0104` p. 98; Ch. VII on `p0126` p. 120; Ch. VIII on `p0147` p. 141; Ch. IX on `p0168` p. 162; Ch. X on `p0198` p. 192)
- `p0220`–`p0335`: Book III (“A Blind Trail”), pp. 214–329 (Ch. XI on `p0220` p. 214; Ch. XII on `p0238` p. 232; Ch. XIII on `p0262` p. 256; Ch. XIV on `p0285` p. 279; Ch. XV on `p0308` p. 302; novel ends cleanly on `p0335` p. 329 with printer’s colophon `A. BRADLEY, LONDON AND COUNTY PRINTING WORKS, DRURY LANE, W.C.` and penciled owner’s note `Stirling, January 1894`)
- `p0336`–`p0342`: publisher’s advertisements (“Uniform with this Volume” and press notices for *My Official Wife*, *Prince Schamyl’s Wooing*, *The Little Lady of Lagunitas*) — omitted
- `p0343`–`p0345`: back endpaper commercial ads (Routledge’s Railway Library Advertiser) — omitted
- `p0346`: back cover (Pears’ Soap ad) — omitted
- `p0347`: colour card (IA hidden)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), 17 full-size leaves (`p0001`, `p0005`–`p0009`, `p0011`–`p0016`, `p0104`, `p0168`, `p0220`, `p0285`, `p0308`, `p0335`), and a full-book pixel-extent height scan across all 348 leaves checked 2026-12-23; problems: none (all 323 novel pages pp. 7–329 are complete, sharp, unclipped, and legible; only 5 leaves have vertical ink span < 0.72, all expected: `p0006` title verso, `p0009` short contents end, `p0010` blank verso, `p0014` Brooke’s Soap ad verso, and `p0103` half-page end of Book I).

## Decisions
- Cover image: pictorial yellowback front cover (`p0001`), title and author clearly readable.
- Bound-in Brooke’s Soap advertising slip (`p0013`–`p0014`), front/back commercial endpaper and wrapper ads (`p0002`–`p0004`, `p0343`–`p0346`), blank verso (`p0010`), and rear publisher’s ads (`p0336`–`p0342`) excluded from OCR batches (`--pages 5-9,11-12,15-335`, 328 leaves).
- Engraved calling cards on `p0047` (p. 41, Mr. Thomas Overton) and `p0120` (p. 114, Edward Haggerty) cropped in greyscale (`images/p0047-1.jpg`, `images/p0120-1.jpg`, 800 px wide, visually verified).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-23 | Gemini Pro | 10 (`p0005`–`p0009`, `p0011`–`p0012`, `p0015`–`p0017`) | Batch 01 hit recitation filter on `p0018`–`p0019` |
| Draft (fallback) | 2026-12-23 | Tesseract + Gemini Pro | 318 (`p0018`–`p0335`) | `ocr_fallback.py` across 10 chunks; 0 skipped patches; `check-draft` 328/328 complete |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
