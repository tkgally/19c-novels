# A Lord’s Courtship: A Novel — Lee Meriwether (1900)

IA: `lordscourtshipan00meri` (The Library of Congress; 320 leaves).
Eligibility: re-checked 2026-12-25: original English novel by Lee Meriwether (1862–1966), published in 1900 (Chicago: Laird & Lee, 1 vol., first ed.). Complete 300 ppi Library of Congress scan on Internet Archive (`lordscourtshipan00meri`: 320 images, `_jp2.zip`, `_scandata.xml`, and `_djvu.txt` present; zero Delete leaves; printed pp. 7–288 continuous, ending “THE END.”). Not in Project Gutenberg, Standard Ebooks, English Wikisource (author page lists only an external IA link), Faded Page, or The Online Books Page. No post-1914 print edition (only POD scan replicas). Published before 1914 → Rule 5 met.

## Status
Stage reached: preflight PASS (0 to fix, 0 waived), worddiff clean (0 dropped lines), HTML preview verified | Next step: publish (`@publisher`).

## Page map
- `p0000` colour card
- `p0001` front cover (plain dark rebound buckram, no title)
- `p0002` front pastedown / endpaper
- `p0003`–`p0006` blank flyleaves
- `p0007` half-title (“A LORD’S COURTSHIP”)
- `p0008`–`p0009` blank
- `p0010` frontispiece plate (“Rhett and Clara walked to the railing.”)
- `p0011` title page (*A Lord’s Courtship: A Novel*, by Lee Meriwether, Illustrated, Chicago: Laird & Lee, Publishers)
- `p0012` copyright page (verso of title page; “Entered according to Act of Congress in the year nineteen hundred, by William H. Lee...”)
- `p0013` CONTENTS (Chapters I–XXVII, pp. 7–283)
- `p0014` blank
- `p0015`–`p0024` pp. 7–16
- `p0025` plate (unnumbered; facing p. 16/17)
- `p0026` blank (verso of plate)
- `p0027`–`p0066` pp. 17–56
- `p0067` plate (unnumbered; facing p. 56/57)
- `p0068` blank (verso of plate)
- `p0069`–`p0102` pp. 57–90
- `p0103` plate (unnumbered; facing p. 90/91)
- `p0104` blank (verso of plate)
- `p0105`–`p0150` pp. 91–136
- `p0151` plate (unnumbered; facing p. 136/137)
- `p0152` blank (verso of plate)
- `p0153`–`p0190` pp. 137–174
- `p0191` plate (unnumbered; facing p. 174/175)
- `p0192` blank (verso of plate)
- `p0193`–`p0228` pp. 175–210
- `p0229` plate (unnumbered; facing p. 210/211)
- `p0230` blank (verso of plate)
- `p0231`–`p0270` pp. 211–250
- `p0271` plate (unnumbered; facing p. 250/251)
- `p0272` blank (verso of plate)
- `p0273`–`p0296` pp. 251–274
- `p0297` plate (unnumbered; facing p. 274/275)
- `p0298` blank (verso of plate)
- `p0299`–`p0312` pp. 275–288 (ends “THE END.”)
- `p0313`–`p0317` blank flyleaves
- `p0318` rear pastedown with Library of Congress barcode
- `p0319` colour card

Count check: `p0015`–`p0312` = 298 leaves = 282 text pages (pp. 7–288) + 8 interior plates + 8 blank plate versos. Total illustrations: 9 (frontispiece `p0010` + 8 interior plates).
Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), pixel-height check (0 short ink-extent pages below 72% median), scandata check (all 8 page-number jumps correspond cleanly to the 8 inserted plate/blank pairs), and full-size sample (`p0001`, `p0007`, `p0010`, `p0011`, `p0012`, `p0013`, `p0015`, `p0100`, `p0200`, `p0312`) checked 2026-12-25; problems: none. Clean Library of Congress scan; slight LC embossed stamp on title/copyright pages, LC routing stamp `RD 7.4` on bottom-left of p. 288.

## Decisions
- `cover.jpg` taken from the title page (`p0011`) because the rebound front cover (`p0001`) has no title lettering.
- Draft pages (`--pages`): `p0007,p0010-p0013,p0015-p0025,p0027-p0067,p0069-p0103,p0105-p0151,p0153-p0191,p0193-p0229,p0231-p0271,p0273-p0297,p0299-p0312` (296 leaves: half-title, frontispiece, title, copyright, contents, 282 text pages, and 8 interior plates). Blank flyleaves, pastedowns, colour cards, and blank plate versos omitted.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-25 | Pro | 4 | Front matter `p0007`, `p0011`, `p0012`, `p0013` written directly; body pages hit recitation blocks and fast-bailed |
| Plate captions | 2026-12-25 | main | 9 | `p0010` frontispiece + 8 interior plates (`p0025`, `p0067`, `p0103`, `p0151`, `p0191`, `p0229`, `p0271`, `p0297`) cropped & captioned |
| Draft (fallback) | 2026-12-25 | Tesseract + Pro | 282 | `OMP_THREAD_LIMIT=1` parallel Tesseract + 12 Pro JSONL tasks (0 recitation blocks; 1 skipped patch on `p0223` checked on scan) |
| Verify | 2026-12-25 | Flash | 295 | 12 batches: 17 corrections applied, 0 skipped (10 punctuation, 6 markup, 1 words) |
| Judge | 2026-12-25 | Pro (blind A/B) | 11 | 11 spots on 11 pages: 9 verified, 2 draft (10 high, 1 medium on `p0197` checked on crop) |
| Scan-crop fixes | 2026-12-25 | main | 11 | 9 `[[corr]]` marks (`p0033`, `p0069`, `p0081`, `p0111`, `p0194`, `p0227`, `p0282`, `p0307`, `p0308`), removed stray comma on `p0197`, removed drop-head title on `p0015`, added 11 `[[blank]]` leaf files, added `keep_hyphens: ["p0179"]` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-25 | `preflight PASS: lords-courtship-meriwether v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 14, accents 1, rare-forms 2, serial-commas 2, lowercase-after-stop 2 — tools@98bd37abb 2026-12-25` | — | 89,407 plain words; `epubcheck` 0/0/0; LibreOffice ODT OK; `worddiff` 0 dropped lines |
