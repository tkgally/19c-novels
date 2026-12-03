# The Claybornes: A Romance of the Civil War — William Sage (1902)

IA: `claybornesromanc00sage` (Boston Public Library; 434 prepared leaves, 360 ppi).
Eligibility: re-checked 2026-12-03: original English-language American historical novel published in April 1902 (Boston and New York: Houghton, Mifflin and Company / The Riverside Press; William Sage, b. 1864). Complete, crisp BPL scan on IA (`_jp2.zip` present, zero missing or duplicated text leaves). Not in Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, Penn Online Books Page, or DocSouth. Open Library and Google Search show only the 1902 Houghton Mifflin edition and POD scan reprints.

## Status
Stage reached: Stage 5 (preflight PASS, blind audit 29/30 = 97%, 0 real errors, HTML preview checked) | Next step: Publish

## Page map
`p0000` colour card · `p0001` front cloth cover · `p0002` dust jacket front panel · `p0003`–`p0007` archive stamp and blank flyleaves · `p0008` publisher ad box · `p0009` blank recto · `p0010` frontispiece by Charles Copeland (*“Do you promise solemnly?” she inquired (Page 91)*) · `p0011`–`p0012` tissue guard (IA-hidden, omitted) · `p0013` title page (with Riverside Press emblem `p0013-1`) · `p0014` copyright verso · `p0015`–`p0016` Dedication & blank verso · `p0017`–`p0018` Contents (Ch. I–XXIX) & blank verso · `p0019`–`p0376` Chapters I–XXV (printed pp. `[1]`–`358`) · `p0377`–`p0378` second plate by Thulstrup (*“Little comrade . . . don’t you worry about anything”*) & blank verso · `p0379`–`p0424` Chapters XXVI–XXIX (printed pp. `[359]`–`404`) · `p0425`–`p0426` blank verso + Riverside Press colophon · `p0427`–`p0432` rear blanks, dust jacket spine & back panel, back cover · `p0433` rear colour card + IA slip.
Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`) and 54 full-size leaves checked 2026-12-03; problems: none (zero missing, duplicated, clipped, or obscured text leaves).

## Decisions
- Transcribing `p0010`, `p0013`–`p0426` (415 leaves, omitting blank frontispiece recto `p0009` and IA-hidden tissue guard `p0011`–`p0012`).
- Cover image: unobstructed dust jacket front panel (`p0002`) cropped as `images/cover.jpg`; frontispiece (`p0010-1.jpg`), plate 2 (`p0377-1.jpg`), and greyscale Riverside Press title-page device (`p0013-1.jpg`) cropped and visually verified (`view_file`).
- Eight unmistakable printer’s errors marked `[[corr]]` (`p0017`, `p0026`, `p0103`, `p0158`, `p0196`, `p0340`, `p0360`, `p0406`); `p0243` broken `f` top arch verified `wonderful` on 3× crop; `keep_hyphens: ["p0114"]` (`open-eyed`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-03 | Gemini Pro | 16 direct + 3 blank/plate + 396 fallback = 415/415 | 17 initial batches hit recitation filter on prose; 396 pages drafted via `ocr_fallback.py` (Tesseract + 10 Pro proofreaders, `0` skipped patches); `normalize.py` changed `0` files |
| Verify | 2026-12-03 | Gemini Flash | 415/415 | 17 batches; 11 corrections applied, 0 skipped; 0 `[[cont]]` diffs; 0 length outliers |
| Judge | 2026-12-03 | Gemini Pro | 9 spots / 9 pp | Blind A/B judge: 6 verified / 2 draft (`p0103`, `p0366`) / 1 `neither` (`p0301` `M<sc>y dear</sc> L<sc>ittle</sc>` applied); scan checks confirmed `p0365`/`p0366` joins and `p0406` `;` |
| Editorial & diff | 2026-12-03 | Main | 415 | `worddiff.py` across 95,839 words (`0` dropped lines); 3× crops verified 8 `[[corr]]` marks + `p0243` `wonderful` + `p0247`–`p0248` verse join; `keep_hyphens: ["p0114"]`; HTML preview checked |
| Audit | 2026-12-03 | Gemini Pro | 6 fallback pp | Blind planted-error audit (`p0029`, `p0054`, `p0093`, `p0234`, `p0381`, `p0406`): `29/30` (`97%`), `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-03 | `preflight PASS: claybornes-sage v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, verse-joins 1, accents 1, misprints 2, rare-forms 6, serial-commas 1 — tools@9dc93920 2026-12-03` | 6 fallback pages (`p0029`, `p0054`, `p0093`, `p0234`, `p0381`, `p0406`), recall `29/30` (`97%`), `0` real errors | First publication (39th published novel; 1902 Houghton Mifflin Civil War romance; 2 plates + dust jacket cover) |
