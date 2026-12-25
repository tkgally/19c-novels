# The Story of Eva: A Novel — Will Payne (1901)

IA: `storyofevanovel00payn` (Boston Public Library; 360 ppi; 368 leaves).
Eligibility: checked 2026-12-25 (see `data/queue.json`): qualifies under all five rules (1901 Houghton, Mifflin and Company / The Riverside Press first edition; complete 360 ppi BPL `_jp2.zip` scan; no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, A Celebration of Women Writers, or Online Books Page; no post-1914 print edition; Will Payne, 1865–1954, published before 1914).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, rendered HTML verified) | Next step: Publication (`tools/publish.py story-of-eva-payne`, carousel `--kind cover`).

## Page map
- `p0000` colour card (`hidden_leaves: [0, 367]`)
- `p0001` front cover (dark green cloth stamped in gold with floral scroll, `·THE·STORY· / ·OF·EVA· / ·BY·WILL·PAYNE·` → `images/cover.jpg`)
- `p0002`–`p0006` pasted dust-jacket front flap blurb, pasted clipping (*The Last Refuge* by Henry B. Fuller) with BPL stamp, blank endpaper, BPL Archival Collection stamp, blank verso (not transcribed)
- `p0007` title page (`THE STORY OF EVA / A Novel / BY / WILL PAYNE`, Riverside Press device → `images/p0007-1.jpg`, `BOSTON AND NEW YORK / HOUGHTON, MIFFLIN AND COMPANY / The Riverside Press, Cambridge / 1901`)
- `p0008` copyright verso (`COPYRIGHT, 1901, BY WILL PAYNE / ALL RIGHTS RESERVED`; `reading: false`)
- `p0009` Book I half-title (`BOOK I`)
- `p0010` blank verso (`[[blank]]`)
- `p0011`–`p0179` Book I, Chapters I–XIV (printed pp. [1]–169: Ch. I `p0011`, II `p0024`, III `p0031`, IV `p0046`, V `p0055`, VI `p0064`, VII `p0079`, VIII `p0095`, IX `p0103`, X `p0115`, XI `p0128`, XII `p0145`, XIII `p0160`, XIV `p0172`)
- `p0180` blank verso (unnumbered p. [170], `[[blank]]`)
- `p0181` Book II half-title (`BOOK II`, unnumbered p. [171])
- `p0182` blank verso (unnumbered p. [172], `[[blank]]`)
- `p0183`–`p0350` Book II, Chapters I–XIV (printed pp. [173]–340: Ch. I `p0183`, II `p0193`, III `p0204`, IV `p0215`, V `p0226`, VI `p0238`, VII `p0253`, VIII `p0264`, IX `p0274`, X `p0286`, XI `p0295`, XII `p0309`, XIII `p0319`, XIV `p0328`)
- `p0351` blank recto (unnumbered p. [341], `[[blank]]`)
- `p0352` Riverside Press colophon (`The Riverside Press / Electrotyped and printed by H. O. Houghton & Co. / Cambridge, Mass., U. S. A.`; `reading: false`)
- `p0353`–`p0367` blank leaves, Houghton Mifflin publisher’s advertisements (`p0355`–`p0360`), blank endpapers, BPL barcode, pasted dust-jacket spine/back advertisements, back cover, back colour card (`p0367`, hidden) (not transcribed)

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`) and 15 full-size leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0011`, `p0018`, `p0055`, `p0115`, `p0179`, `p0181`, `p0183`, `p0263`, `p0300`, `p0350`, `p0352`) inspected 2026-12-25; automated PIL dimension, perceptual-hash duplicate, and strict ink-extent height scan across all 368 leaves confirmed 0 duplicates, 0 torn/clipped/truncated body pages, and `scandata.xml` verified continuous numeric pagination `2`–`340` (`p0012`–`p0350`) with 0 gaps; problems: none.

Drive cache: 9 zip parts (`pages-001.zip`–`pages-009.zip`, 67.1 MB unpacked) uploaded 2026-12-25 into subfolder `story-of-eva-payne` (`1fGueSlU-n8S2YZEFx3IIkRU8NR3wC2nd`) inside “19C Novels”.

## Decisions
- Cover image `images/cover.jpg` (596×1000 px) cropped from full-colour `p0001.jpg` (dark green cloth with gold-stamped title and floral scroll; title clearly readable; recommend carousel `--kind cover`).
- Title-page Riverside Press publisher’s device cropped from full-colour `p0007.jpg` as greyscale ornament `images/p0007-1.jpg` (466×600 px). No illustrations in the novel.
- Transcribed leaf range: `p0007-p0352` (346 leaves: 342 printed leaves + 4 blank leaves `p0010`, `p0180`, `p0182`, `p0351`).
- Chapter openings use a taller capital followed by small capitals for the first word (e.g. `A<sc>t</sc>`, `T<sc>hat</sc>`, `T<sc>he</sc>`).
- Structure: single volume divided into two Books (`Book I` Ch. I–XIV; `Book II` Ch. I–XIV), no printed ToC; copyright (`p0008`) and colophon (`p0352`) marked `reading: false`; repeated drop-head title `THE STORY OF EVA` removed from `p0011`.
- Stage 4 magnified scan-crop verification (15 crops inspected with `view_file`):
  - `judge/report.txt` (5 items): `p0160` damaged `l` in `gravely.` (fixed `grave’y.` → `gravely.`); `p0216` line-end `wall-paper` kept hyphenated (matches mid-line `wall-paper` on `p0176`); `p0305` confirmed printer comma transposition (`But, [[corr after, all|after all,]] Eva`); `p0316` nicked single em-dash (fixed `myself——only` → `myself—only`); `p0346` confirmed `put a stamp upon it.`.
  - Unjudged `[[cont]]` & markup changes (5 items): `p0106` top line is flush left (restored `[[cont]]`); `p0200`, `p0343`, `p0346` top lines confirmed flush left (kept `[[cont]]`); `p0176` `Filipino!` confirmed roman (kept Flash’s removal of `<i>…</i>`).
  - Preflight `observe` items: `p0056`/`p0060` quote-balance resolved by adding `[[cont]]` on flush-left top of `p0060`; `p0025` `polities` and `p0147` `lobes` confirmed on crops and kept verbatim; `p0325` confirmed wrong-sort period (`As a matter of [[corr course.|course,]] if`); `p0199` `housework` and `p0311` `overmuch` closed cleanly without `keep_hyphens`.
- Rendered HTML (`index.html`, `01.html` title page with ornament, `02.html` Book I, `03.html` Ch. I, `18.html` Book II Ch. I) verified via `build_site.build_book`; word count: 85,126 reading words (85,151 total JSON words).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct + fallback) | 2026-12-25 | Gemini Pro (`pro`) + Tesseract | 346/346 | 3 direct Pro + 4 blank + 339 `ocr_fallback.py` (Tesseract + Pro JSONL corrections) |
| Verify (2nd pass) | 2026-12-25 | Gemini Flash (`flash`) | 346/346 | 16 Flash edits applied |
| Blind Judge | 2026-12-25 | Gemini Pro (`pro`) | 8 spots / 8 pp | `verified: 5, draft: 2, neither: 1`; all 5 `report.txt` items checked on magnified crops |
| Stage 4 spot-checks & `worddiff.py` | 2026-12-25 | Main (`book-eva`) | 346/346 | `worddiff.py`: 0 dropped lines/sentences (6 flagged items = front blurb, 4 OCR/running-head splits, rear ads); 15 magnified crops verified; 2 `[[corr]]` marks (`p0305`, `p0325`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-25 | `preflight PASS: story-of-eva-payne v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, rare-forms 2, serial-commas 2 — tools@df1bef18c 2026-12-25` | — | Ready for publication |
