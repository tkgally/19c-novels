# The Heart of Us: A Novel — T. R. Sullivan (1912)

IA: `heartofusnovel00sull` (Boston Public Library; 366 leaves total in `_jp2.zip` / `scandata.xml`, 364 access leaves, hidden colour cards `0` and `365`; 360 ppi).
Eligibility: re-checked 2026-12-06: complete single-volume 1912 Boston Public Library scan on IA (`_jp2.zip` 164.2 MB, `scandata.xml`, `_djvu.txt`); original English novel by Thomas Russell Sullivan (1849–1916); no free digital reading edition elsewhere; no post-1914 print edition.

## Status
Stage reached: Stage 4 complete, preflight PASS — ready for publish | Next step: `@coordinator` publication (`publish.py`, `carousel.py`, ledger/metrics/sessions updates, commit & push).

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

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`), automated pixel-extent width/height/margin/corner scan across all 351 printed leaves (`p0008`–`p0358`: 0 outliers; body W/H 0.610–0.641, median 0.623; all 14 short pages are chapter endings), and 18 full-size leaves inspected 2026-12-06. Problems: none; complete, crisp, unobstructed typography throughout.

## Decisions
- Cover image (`images/cover.jpg`, 656×1000) cropped from the full-colour front cloth cover (`p0003`, crisp gilt-stamped dark green cloth with Boston State House, theatrical masks, title, and author; cleaner than the kraft dust jacket `p0001` which has small edge nicks). Recommended carousel kind: `cover`.
- Title page Riverside Press oval device (`TOVT BIEN OV RIEN`) cropped as `images/p0011-1.jpg` (440×600, greyscale) and listed in `ornaments`.
- Transcribed leaf range: `p0008-p0358` (351 leaves, including 4 blank versos `p0010`, `p0014`, `p0016`, `p0351`; 347 text/picture leaves). Reading editions include Title Page (`p0011`–`p0012`), Dedication (`p0013`), and Chapters I–XXI (`p0017`–`p0350`); works list/half-title (`p0008`–`p0009`), Contents (`p0015`), Colophon (`p0352`), and six pages of publisher’s advertisements (`p0353`–`p0358`) are in JSON only.
- Chapter openings use a normal capital + small-cap first word (e.g., `I<sc>n</sc>`, `“I<sc>f</sc>`), not drop initials.
- All 27 page-break hyphens are ordinary single-word breaks (`0` compounds requiring `keep_hyphens`).
- Magnified scan-crop checks in Stage 4 settled:
  - `p0204`: italic `?` in `—<i>really?</i> Then` confirmed (Flash right).
  - `p0182`: 2-line `<verse>` split confirmed (Flash right).
  - `p0329`: `fête` circumflex confirmed (Flash/judge right).
  - `p0350`: `THE END` printed in uniform capitals, not small caps — overturned judge’s `T<sc>he</sc> E<sc>nd</sc>` back to `THE END`.
  - `p0012`: `COPYRIGHT, 1912, BY T. R. SULLIVAN` printed in uniform capitals matching `ALL RIGHTS RESERVED` (fixed from mixed `<sc>`).
  - `p0015`: removed 5 stray leader-dot periods on Contents entries VI, VII, VIII, XIII, XXI after verifying vertical leader-dot grid on crop.
  - `p0096` & `p0349`: removed erroneous `<i>` from roman Latin quotations (`‘Tempora labuntur tacitisque senescimus annis,’` on `p0096`; `“Amore fideque,”` on `p0349`) after verifying magnified crops; confirmed `‘Potentissimus est, qui se habet in potestate.’”` on `p0327` is roman and `‘<i>Amore fideque</i>’!` on `p0350` is italic.
  - `p0011`: updated straight apostrophe in `[[image: ...]]` alt text to curly apostrophe.
  - `0` compositor misprints (`[[corr]]`) found across the entire 1912 Riverside Press edition.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (prep + scan check + Drive cache + crops + draft prep) | 2026-12-06 | — | p0008–p0358 (351) | 366 leaves packed into 11 zips in Drive folder `10GpUqiv5Ds1h31k_XNDzlPon6JmiViTC`; 15 draft batches prepared (`batch-01.md`–`batch-15.md`) |
| Stage 2a (direct Pro draft) | 2026-12-06 | pro | 33 pages (`p0008`–`p0027`, `p0059`, `p0084`, `p0108`–`p0117`, `p0119`) | Direct Pro drafting hit widespread recitation blocks across body prose; routed remaining 318 leaves to `ocr_fallback.py` |
| Stage 2b (OCR fallback + normalize + verify prep) | 2026-12-06 | pro (Tesseract + JSONL) | 318 pages (all remaining in `p0008`–`p0358`; recorded in `draft/fallback.json`) | 12 chunks applied cleanly (`0 skipped`); `check-draft` 351/351 complete; `normalize.py` 0 files changed; `prepare-verify` generated 15 batches (`batch-01.md`–`batch-15.md`) |
| Stage 3a (Flash second pass + review) | 2026-12-06 | flash | 351/351 (15 batches + 4-page catch-up `p0018`–`p0021`) | 5 corrections applied (`0 skipped`): 2 unjudged markup (`p0182`, `p0204`) confirmed on crops + 3 spots sent to judge (`p0015`, `p0329`, `p0350`) |
| Stage 3b (blind Pro judge) | 2026-12-06 | pro | 3 spots on 3 pages (`p0015`, `p0329`, `p0350`) | Judge chose `verified` 3/3 (high-sure); Stage 4 magnified crop overturned `p0350` back to `THE END` |
| Stage 4 (spot-reads + worddiff + preflight + HTML preview) | 2026-12-06 | — | 351 leaves | `worddiff.py` & full 80,244-word diff vs `_djvu.txt`: 0 dropped lines/words; all verse/letters/accents/front matter verified on scans; `preflight.py` PASS (`0` to fix, `0` waived, `epubcheck` 0/0/0, ODT ok); HTML preview rendered and inspected (`0` markup leaks) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-06 | `preflight PASS: heart-of-us-sullivan v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, quote-balance 3, accents 3, rare-forms 1 — tools@4ce8e6fa 2026-12-06` | Pending periodic corpus audit | Ready for first publication (79,147 reading words, 351 leaves / 347 text/picture pages, 0 `[[corr]]`) |
