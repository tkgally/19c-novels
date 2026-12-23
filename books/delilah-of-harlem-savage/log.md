# Delilah of Harlem — Richard Henry Savage (1893)

IA: `delilahofharlems00sava` (Fisher - University of Toronto; 348 leaves, 360 ppi).
Eligibility: checked 2026-12-22 in `data/queue.json`: original English novel published in 1893 (London: George Routledge & Sons, Limited; Richard Henry Savage, 1846–1903); complete 348-leaf scan on IA (`_jp2.zip`); no free digital reading edition elsewhere; no post-1914 trade/scholarly print edition; author died >70 years ago.

## Status
Stage reached: Stage 4 complete — READY TO PUBLISH (`preflight PASS`, `epubcheck` 0/0/0, LibreOffice ODT PASS, `worddiff` 0 dropped lines/words, HTML inspected) | Next step: `tools/publish.py delilah-of-harlem-savage` (handled by `@coordinator`).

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
- Cover image: pictorial yellowback front cover (`p0001`), title and author clearly readable (`--kind cover`).
- Bound-in Brooke’s Soap advertising slip (`p0013`–`p0014`), front/back commercial endpaper and wrapper ads (`p0002`–`p0004`, `p0343`–`p0346`), blank verso (`p0010`), and rear publisher’s ads (`p0336`–`p0342`) excluded from OCR batches (`--pages 5-9,11-12,15-335`, 328 leaves); `p0010.txt` recorded as `[[blank]]` and `p0013`/`p0014` waived on `leaves` in `book.json`.
- Engraved calling cards on `p0047` (p. 41, Mr. Thomas Overton) and `p0120` (p. 114, Edward Haggerty) cropped in greyscale (`images/p0047-1.jpg`, `images/p0120-1.jpg`, 800 px wide, visually verified).
- Drop-head title on `p0011` omitted; Books I–III configured as `part` divisions in `book.json`.
- `keep_hyphens: ["p0205"]` (`time-locks`, matching book usage elsewhere).
- 12 printer’s errors confirmed on zoomed scan crops and marked `[[corr]]` across 11 pages: `p0023` `téte-à-tête`→`tête-à-tête`, `p0056` `“He’s`→`He’s`, `p0069` `flecing`→`fleeing`, `p0089` `cye`→`eye`, `p0104` `.Thank`→`Thank`, `p0160` `party.”.`→`party.”`, `p0208` `Harrry`→`Harry`, `p0234` `Restiess`→`Restless` & `counscl`→`counsel`, `p0262` `Colgrado`→`Colorado`, `p0295` `can.a`→`can a`, `p0328` `place.`→`place,`. Two OCR artifacts fixed directly after crop check: `p0101` `cf`→`of` (broken `o`), `p0333` `to. live`→`to live` (ink speck).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-23 | Gemini Pro | 10 (`p0005`–`p0009`, `p0011`–`p0012`, `p0015`–`p0017`) | Batch 01 hit recitation filter on `p0018`–`p0019` |
| Draft (fallback) | 2026-12-23 | Tesseract + Gemini Pro | 318 (`p0018`–`p0335`) | `ocr_fallback.py` across 10 chunks; 0 skipped patches; `check-draft` 328/328 complete |
| Verify (2nd pass) | 2026-12-23 | Gemini Flash | 328 | 14 batches; 25 corrections applied, 0 skipped; 6 unjudged inline markup edits verified on crops (reverted `p0040` `<i>$2.53.</i>`→`$2.53.`; kept other 5) |
| Blind judge | 2026-12-23 | Gemini Pro | 14 (16 spots) | `draft: 2, verified: 14`; all 4 `judge/report.txt` items verified on crops |
| Spot-reads & QA | 2026-12-23 | Main (`savage`) | 329 page files | `worddiff.py`: 0 dropped lines/words (`djvu=104675`, `ours=99601`, 17 flags all ads/cards/drop-head/OCR noise); all preflight observe items checked on crops; preview HTML inspected |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | `preflight PASS: delilah-of-harlem-savage v1 — 0 to fix, 2 waived; to look at: hyphen-joins 6, contents 9, accents 3, rare-forms 3, serial-commas 3 — tools@1fccde7c1 2026-12-23` | — | 329 page files (`p0005`–`p0012`, `p0015`–`p0335`), 21 divisions (19 reading), 98,053 reading words, 12 `[[corr]]` |
