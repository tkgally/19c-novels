# The Paragreens on a Visit to the Paris Universal Exhibition — Giovanni Ruffini (1857)

IA: `paragreensonvisi00ruff` (The Library of Congress; 254 leaves).
Eligibility: re-checked 2026-12-19 (per `data/queue.json`):
- Rule 1: Complete 300 ppi Library of Congress scan on IA with `_jp2.zip` (`paragreensonvisi00ruff`: 254 images, 0 `_scandata.xml` Deletes, continuous printed pp. 1–230 with 4 illustrations by John Leech plus final tailpiece).
- Rule 2: Original English comic novel written in English by Giovanni Domenico Ruffini (1807–1881); first published Edinburgh 1856, this edition New York: Dix, Edwards & Co. / Edinburgh: Thomas Constable & Co., MDCCCLVII, 1 vol.
- Rule 3: No free digital reading edition elsewhere (not in Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, Penn Online Books Page, or Google quoted-phrase search).
- Rule 4: No post-1914 trade or scholarly print edition found (only 1856–1869 editions and modern POD scan replicas).
- Rule 5: Published before 1914 (author died 1881; illustrator John Leech died 1864).

## Status
Stage reached: Stage 4 complete — READY TO PUBLISH (`preflight PASS`, 0 to fix, 0 waived; HTML preview verified) | Next step: Publication (`@coordinator`)

## Page map
- `p0000`: colour card (`addToAccessFormats="false"`, hidden)
- `p0001`: front cover (plain dark cloth library rebinding, no readable title)
- `p0002`: front paste-down (Library of Congress bookplate)
- `p0003`–`p0007`: blank endpapers / flyleaves
- `p0008`: frontispiece plate (John Leech, engraved by Swain, marked `P. 32.` at lower right) -> `images/p0008-1.jpg`
- `p0009`: title page (`THE PARAGREENS / ON A VISIT / TO THE PARIS UNIVERSAL EXHIBITION. / ... / NEW YORK: DIX, EDWARDS & CO. / EDINBURG: THOMAS CONSTABLE & CO. / MDCCCLVII.`) -> `images/cover.jpg`
- `p0010`: copyright verso (`Entered, according to Act of Congress, in the year 1856, by DIX, EDWARDS & CO. ...` / `MILLER & HOLMAN, Printers and Stereotypers, Corner Centre and White Sts., N. Y.`)
- `p0011`–`p0038`: printed pp. 1–28 (Ch. I p. 1 `p0011`; Ch. II p. 17 `p0027`)
- `p0039`: blank recto of inserted plate
- `p0040`: Plate 2 (John Leech, landscape, rotated 90° CCW in scan, bivouac in three citadines, between pp. 28 and 29) -> `images/p0040-1.jpg`
- `p0041`–`p0124`: printed pp. 29–112 (Ch. III p. 32 `p0044`; Ch. IV p. 49 `p0061`; Ch. V p. 65 `p0077`; Ch. VI p. 78 `p0090`; Ch. VII p. 89 `p0101`; Ch. VIII p. 101 `p0113`)
- `p0125`: Plate 3 (John Leech, portrait, Tobo drinking at booth while stranger talks with Ida, between pp. 112 and 113) -> `images/p0125-1.jpg`
- `p0126`: blank verso of inserted plate
- `p0127`–`p0190`: printed pp. 113–176 (Ch. IX p. 120 `p0134`; Ch. X p. 129 `p0143`; Ch. XI p. 141 `p0155`; Ch. XII p. 152 `p0166`; Ch. XIII p. 166 `p0180`)
- `p0191`: Plate 4 (John Leech, landscape, rotated 90° CW in scan, Paragreens squaring off against workmen at wine shop, between pp. 176 and 177) -> `images/p0191-1.jpg`
- `p0192`: blank verso of inserted plate
- `p0193`–`p0246`: printed pp. 177–230 (Ch. XIV p. 181 `p0197`; Ch. XV p. 200 `p0216`; Ch. XVI p. 209 `p0225`; Ch. XVII p. 219 `p0235`; ends cleanly on p. 230 `p0246` with illustrated tailpiece `"A MERRY CHRISTMAS."` -> `images/p0246-1.jpg`)
- `p0247`–`p0251`: blank rear flyleaves / endpapers
- `p0252`: inside rear cover (LC barcode)
- `p0253`: rear colour card (`addToAccessFormats="false"`, hidden)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), 16 full-size leaves (`p0001`, `p0008`–`p0011`, `p0038`, `p0040`–`p0041`, `p0124`–`p0125`, `p0127`, `p0190`–`p0191`, `p0193`, `p0220`, `p0246`), `_scandata.xml` (0 Deletes, hidden `[0, 253]`), and adaptive pixel-extent scan across all 254 leaves checked 2026-12-20; problems: none. Continuous printed pagination pp. 1–230 with zero missing, duplicated, torn, or unreadable text pages. The three numeric jumps in `_scandata.xml` (`p0041`, `p0127`, `p0193`) are solely IA's numbering of the blank backs of the three inserted plates (`p0039`/`p0040`, `p0125`/`p0126`, `p0191`/`p0192`).
Drive cache: folder `1TaNhfkm6FJuy6sFQUcrweNXjF5-CSppS` (6 zip parts, 40.3 MB, uploaded 2026-12-20).

## Decisions
- `images/cover.jpg` taken from the title page (`p0009`) because the front cover (`p0001`) is a plain dark cloth library rebinding with no readable title.
- The two sideways landscape John Leech plates (`p0040` and `p0191`) are rotated upright (`--rotate 270` and `--rotate 90`) when cropped to `images/p0040-1.jpg` and `images/p0191-1.jpg`. All 6 crops visually verified with `view_file`.
- Transcribed leaf range: `p0008-p0246` (239 leaves: frontispiece, title page, copyright verso, pp. 1–230, 3 interior plates, and 3 blank plate backs -> 10 draft batches of 25, last batch 14).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 | 2026-12-20 | — | 254 leaves | IA fetch, prep_pages, contact sheets, completeness check, Drive cache, image crops, draft batch prep |
| Stage 2 | 2026-12-20 | Pro | 239 leaves (`p0008`–`p0246`) | 10 batches, 0 recitation blocks; `check-draft` 239/239; `normalize.py` updated 161 files; 10 verify batches prepared |
| Stage 3 (verify) | 2026-12-20 | Flash | 239 leaves (`p0008`–`p0246`) | 10 batches; `apply-verify` 239/239, 5 corrections applied, 0 skipped/unapplied; 2 unjudged `<i>` edits confirmed roman on scan (`p0016`, `p0029`); 3 spots on 3 pages prepared for blind Pro judge |
| Stage 3 (judge) | 2026-12-20 | Pro (blind) | 3 spots on 3 pages | `judge --apply`: 2 verified, 1 draft (`p0214` `money-chauger` confirmed on crop); copied 239 leaves to `pages/` |
| Stage 4 (prep) | 2026-12-20 | — | 239 leaves | Magnified crop checks: 9 printer’s errors marked `[[corr]]` (`p0029`, `p0073`, `p0074`, `p0113`, `p0122`, `p0129`, `p0147`, `p0214`, `p0240`), 1 OCR misread fixed (`p0231` `uothing`→`nothing`), 5 `[[image:...]]` alt texts added, `p0011` drop-head removed & `EMMA` full-caps, `p0225` `T<sc>hough</sc>`; `worddiff.py` 0 dropped lines; `compile_book.py` clean (20 divisions, 239 pages) |
| Stage 4 (preflight) | 2026-12-20 | — | 239 leaves | `preflight.py` observe crop checks: fixed `p0013` broken-tailed comma (`low.`→`low,`), marked 10th `[[corr]]` on `p0068` (`speaker.”)`→`speaker.)`); confirmed `p0169` `trés`/`sofly`, `p0056` `miserabel`, `p0070` `all-overness`, `p0081` `coupe d’oil`, `p0111` `incog.` as printed. Re-ran `preflight.py` → `PASS` (`0 to fix, 0 waived`, `epubcheck` 0/0/0, LibreOffice ODT PASS). Inspected rendered HTML (`index.html`, `01.html`, `02.html`, `03.html`, `09.html`, `14.html`, `18.html`) — all clean. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-20 | `preflight PASS: paragreens-ruffini v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, quote-balance 5, openings 3, accents 11, rare-forms 10, serial-commas 2, lowercase-after-stop 1 — tools@473fbd32c 2026-12-20` | — | 45,571 reading words; 239 leaves (`p0008`–`p0246`); 20 divisions (18 reading); 10 `[[corr]]`; 4 John Leech illustrations + tailpiece; 0 fallback pages |
