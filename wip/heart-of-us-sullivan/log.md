# The Heart of Us: A Novel — T. R. Sullivan (1912)

IA: `heartofusnovel00sull` (Boston Public Library; 366 leaves total in `_jp2.zip` / `scandata.xml`, 364 access leaves, hidden colour cards `0` and `365`; 360 ppi).
Eligibility: re-checked 2026-12-06: complete single-volume 1912 Boston Public Library scan on IA (`_jp2.zip` 164.2 MB, `scandata.xml`, `_djvu.txt`); original English novel by Thomas Russell Sullivan (1849–1916); no free digital reading edition elsewhere; no post-1914 print edition.

## Status
Stage reached: Stage 2 complete (351/351 drafted and normalized: 33 direct Pro + 318 Tesseract/Pro OCR fallback, 0 skipped patches); Stage 3 Flash verification batches prepared | Next step: Stage 3 Flash verification (`wip/heart-of-us-sullivan/verify/batches/batch-01.md`–`batch-15.md`).

## Page map
- `p0000` colour card (hidden)
- `p0001` front dust jacket · `p0002` inside dust jacket (blank)
- `p0003` front cloth cover (green cloth, gilt-stamped Boston State House & title; used for `images/cover.jpg`) · `p0004` blank endpaper · `p0005` BPL Archive Collection bookplate · `p0006`–`p0007` blank
- `p0008` list of works (“By T. R. Sullivan”) · `p0009` half-title (“THE HEART OF US”) · `p0010` blank
- `p0011` title page (with Riverside Press oval device `images/p0011-1.jpg`) · `p0012` copyright verso (“COPYRIGHT, 1912, BY T. R. SULLIVAN / ALL RIGHTS RESERVED / Published February, 1912”)
- `p0013` dedication (“TO MY COUSIN / FRANCIS BLAKE / “IN MEMORY OF DEAR OLD TIMES””) · `p0014` blank
- `p0015` contents (Chapters I–XXI, pp. 1–317) · `p0016` blank
- `p0017`–`p0350` novel text, pp. 1–334 (leaf = page + 16; p. 334 unnumbered, ends `THE END`):
  - `p0017` (p. 1) Ch. I “THE TARANTULA”
  - `p0039` (p. 23) Ch. II “SIDE-LIGHTS”
  - `p0059` (p. 43) Ch. III “PEBBLES IN WATER”
  - `p0074` (p. 58) Ch. IV “A CRESCENT MOON”
  - `p0091` (p. 75) Ch. V “IN THE PUBLIC EYE”
  - `p0110` (p. 94) Ch. VI “FLICKERING FIRES”
  - `p0125` (p. 109) Ch. VII “DOROTHY’S YOUNG MEN”
  - `p0142` (p. 126) Ch. VIII “METAMORPHOSES”
  - `p0150` (p. 134) Ch. IX “AN EMPTY SHRINE”
  - `p0160` (p. 144) Ch. X “THE FIFTEENTH OF APRIL”
  - `p0178` (p. 162) Ch. XI ““J’ADOUBE!””
  - `p0189` (p. 173) Ch. XII “THE ORBITT WAY”
  - `p0206` (p. 190) Ch. XIII “ON THE SKIRMISH-LINE”
  - `p0222` (p. 206) Ch. XIV “STALEMATE”
  - `p0235` (p. 219) Ch. XV “THE FIFTEENTH OF JUNE”
  - `p0248` (p. 232) Ch. XVI “COUNSEL THAT DARKENETH”
  - `p0258` (p. 242) Ch. XVII “THE SHRINE REGLORIFIED”
  - `p0276` (p. 260) Ch. XVIII “TIME AND NATURE”
  - `p0293` (p. 277) Ch. XIX “A DAUGHTER OF NEW ENGLAND”
  - `p0320` (p. 304) Ch. XX “UNDER THE GINGKO TREE”
  - `p0333` (p. 317) Ch. XXI ““AMORE FIDEQUE!”” (ends `p0350`, p. 334, `THE END`)
- `p0351` blank verso · `p0352` Riverside Press colophon (“The Riverside Press / PRINTED BY H. O. HOUGHTON & CO. / CAMBRIDGE, MASS. / U. S. A.”)
- `p0353`–`p0358` six pages of Houghton Mifflin publisher’s advertisements
- `p0359`–`p0360` blank flyleaves · `p0361` rear pastedown (BPL barcode) · `p0362` back cloth cover · `p0363` back dust jacket inside · `p0364` back dust jacket (“HOUGHTON MIFFLIN CO.’S LATEST FICTION”) · `p0365` colour card (hidden)

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`), automated pixel-extent width/height/margin/corner scan across all 351 printed leaves (`p0008`–`p0358`: 0 outliers; body W/H 0.610–0.641, median 0.623; all 14 short pages are chapter endings), and 18 full-size leaves (`p0001`, `p0003`, `p0008`, `p0009`, `p0011`, `p0012`, `p0013`, `p0015`, `p0017`, `p0039`, `p0142`, `p0248`, `p0320`, `p0333`, `p0349`, `p0350`, `p0352`, `p0353`) inspected 2026-12-06. Problems: none; complete, crisp, unobstructed typography throughout.

## Decisions
- Cover image (`images/cover.jpg`, 656×1000) cropped from the full-colour front cloth cover (`p0003`, crisp gilt-stamped dark green cloth with Boston State House, theatrical masks, title, and author; cleaner than the kraft dust jacket `p0001` which has small edge nicks).
- Title page Riverside Press oval device (`TOVT BIEN OV RIEN`) cropped as `images/p0011-1.jpg` (440×600, greyscale) and listed in `ornaments`.
- Transcribed leaf range: `p0008-p0358` (351 leaves, covering works list, half-title, title page, copyright, dedication, contents, all 334 novel pages, colophon, and 6 pages of publisher’s advertisements).
- Chapter openings use a normal capital + small-cap first word (e.g., `I<sc>n</sc>`, `“I<sc>f</sc>`), not drop initials.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (prep + scan check + Drive cache + crops + draft prep) | 2026-12-06 | — | p0008–p0358 (351) | 366 leaves packed into 11 zips in Drive folder `10GpUqiv5Ds1h31k_XNDzlPon6JmiViTC`; 15 draft batches prepared (`batch-01.md`–`batch-15.md`) |
| Stage 2a (direct Pro draft) | 2026-12-06 | pro | 33 pages (`p0008`–`p0027`, `p0059`, `p0084`, `p0108`–`p0117`, `p0119`) | Direct Pro drafting hit widespread recitation blocks across body prose; routed remaining 318 leaves to `ocr_fallback.py` |
| Stage 2b (OCR fallback + normalize + verify prep) | 2026-12-06 | pro (Tesseract + JSONL) | 318 pages (all remaining in `p0008`–`p0358`; recorded in `draft/fallback.json`) | 12 chunks applied cleanly (`0 skipped`); `check-draft` 351/351 complete; `normalize.py` 0 files changed; `prepare-verify` generated 15 batches (`batch-01.md`–`batch-15.md`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
