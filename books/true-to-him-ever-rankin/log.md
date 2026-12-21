# True to Him Ever: A Novel — Fannie W. Rankin (1874)

IA: `truetohimevernov00rank` (The Library of Congress; 306 leaves, 300 ppi).
Eligibility: checked 2026-12-21 (see `data/queue.json`): original English novel published in 1874 as “By F. W. R.” (New York: G. W. Carleton & Co.), attributed to Fannie W. Rankin in the Library of Congress catalogue. No free digital reading edition elsewhere; no post-1914 print edition; pre-1914 Rule 5 met.

## Status
Stage reached: Stage 5 preflight PASS (`0 to fix`) | Next step: publish (`tools/publish.py true-to-him-ever-rankin`).

## Page map
- `p0000`: colour card (hidden)
- `p0001`: front cover (plain library rebinding, no title)
- `p0002`: inside front cover with Library of Congress bookplate
- `p0003`: patterned front endpaper
- `p0004`–`p0008`: blank flyleaves
- `p0009`: title page (`TRUE TO HIM EVER / A NOVEL. / BY / F. W. R. / NEW YORK: / G. W. Carleton & Co., Publishers. / LONDON: S. LOW, SON & CO., / M.DCCC.LXXIV.`)
- `p0010`: copyright notice (1874, G. W. Carleton & Co.) and printer’s imprint (Maclauchlan, Printer & Stereotyper, 145 & 147 Mulberry St., near Grand, N. Y.) — JSON only
- `p0011`: dedication (“Dedicated to Those Brave Hearts…”)
- `p0012`: blank verso of dedication (`[[blank]]`)
- `p0013`–`p0014`: Contents (pp. [7]–8; note printed typo `XVI.` for Chapter XIV on p. [7]) — JSON only
- `p0015`–`p0296`: body text, Chapters I–XXXII, printed pp. [9]–290 (`leaf = printed_page + 6`, ending `THE END.` on `p0296` / p. 290)
- `p0297`–`p0301`: blank flyleaves
- `p0302`–`p0303`: patterned back endpapers
- `p0304`: back cover with Library of Congress barcode
- `p0305`: back colour card (hidden)

Scan check: all 8 contact sheets and 14 full-size leaves (`p0001`, `p0009`–`p0011`, `p0013`–`p0015`, `p0052`, `p0100`, `p0148`, `p0188`–`p0190`, `p0220`, `p0240`, `p0266`, `p0281`, `p0296`) checked 2026-12-21, plus PIL pixel-extent height scan across all 306 prepared leaves (all 1800 px tall, 1092–1115 px wide, zero torn corners or short pages) and `scandata.xml` page-number continuity check (pp. 8–290, 0 missing, 0 duplicated); problems: none.

## Decisions
- Front cover (`p0001`) is a plain library rebinding with no title, so `images/cover.jpg` (633×1000) is cropped from the full-colour title page (`p0009`).
- No illustrations in the novel (only ornamental drop-cap initials at chapter openings and Carleton’s title-page device, omitted from `p0009.txt` as decorative).
- Chapter openings use an ornamental drop initial followed by full capitals (e.g., `IT`, `THE`, `WHEN`, `AFTER`); all 32 chapter openings verified consistent in full capitals with no stray `<sc>`. Five chapter openings in dialogue (`p0061`, `p0096`, `p0161`, `p0250`, `p0276`) omit the opening `“` before the ornamental drop cap as printed.
- Drop-head title `TRUE TO HIM EVER.` above `# Chapter I.` on `p0015` omitted; blank verso `p0012.txt` (`[[blank]]`) added for continuous leaf sequence `p0009`–`p0296`.
- `keep_hyphens`: `[]` (none needed; all 22 page-break hyphen joins confirmed non-compound).
- Crop-verified judge & markup resolutions: `p0025` `countenance`, `p0029` roman `must`, `p0038` removed mid-page `[[cont]]` after `<verse>`, `p0055` `school-house` (matching `p0056`/`p0059`/`p0066`), `p0102` `<i>Poeta nascitur non fit</i>;’`, `p0133`/`p0143`/`p0147` removed `[[cont]]` (all indented), `p0244` `is` (broken-dot `i`, not `1s`), `p0253` `too,”` (paper fiber, not `’`), `p0263`/`p0266` removed `[[cont]]` at top of new stanzas, `p0277` `occasioned` and `p0292` `taken` (ink specks, not accents).
- 20 crop-verified 1874 printer’s errors marked `[[corr printed|corrected]]`: `p0018` `To`→`“To`, `p0019` `couquered`→`conquered`, `p0020` `equilibrum`→`equilibrium`, `p0024` `pursuasive`→`persuasive`, `p0038` `so,`→`so,”`, `p0044` `absolutly`→`absolutely`, `p0050` `clapsed`→`clasped`, `p0070` `race.`→`race,`, `p0075` `astonishment,” you`→`astonishment, “you`, `p0109` `ature`→`iature` (after `min-` on `p0108`), `p0110` `unaccomo-`→`unaccommo-`, `p0160` `absosolutely`→`absolutely`, `p0180` `foilage`→`foliage`, `p0190` `hankerchief`→`handkerchief`, `p0215` `lovlier`→`lovelier` & `congraulating`→`congratulating`, `p0218` `withrew`→`withdrew`, `p0248` `attitude.`→`attitude.”`, `p0274` `shè`→`she` & `carrirge`→`carriage`.
- Full-volume `worddiff.py` against IA `_djvu.txt`: `djvu=64531 ours=62728 flagged=12` (all 12 are running heads or OCR noise on endpapers/ornamental type; 0 dropped lines, words, or sentences).
- Rendered HTML preview checked (`index.html`, `01.html` Title Page, `02.html` Dedication, `03.html` Chapter I, `34.html` Chapter XXXII / `THE END.`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 | 2026-12-21 | — | 306 leaves | Scan verified clean, 8 parts cached to Drive, `cover.jpg` cropped, 12 draft batches prepared |
| Stage 2a | 2026-12-21 | Gemini Pro | 51 direct + 236 OCR fallback | 236 pages routed through `ocr_fallback.py` (Tesseract + 8 Pro JSONL correction tasks) after recitation blocks; 0 skipped patches; 287/287 complete |
| Stage 2b | 2026-12-21 | Gemini Flash | 287 | 12 verify batches; 14 corrections applied, 0 skipped |
| Stage 3 | 2026-12-21 | Gemini Pro | 8 (9 spots) | Blind judge: 2 draft, 7 verified; all 6 report spots + 3 `[[cont]]` + 2 markup edits verified on crops |
| Stage 4–5 | 2026-12-21 | — | 288 (`p0009`–`p0296`) | 20 `[[corr]]` marked on crops; `worddiff.py` 0 drops; `preflight.py` PASS (0 to fix); HTML preview verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: true-to-him-ever-rankin v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 6, contents 3, accents 6, rare-forms 2, serial-commas 3, missing-stop 1 — tools@aefd32660 2026-12-21` | — | 60,548 reading words, 34 reading divisions, 20 `[[corr]]`, 236 fallback pages |
