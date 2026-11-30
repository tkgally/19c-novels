# Poor People: A Novel — I. K. Friedman (1900)

IA: `poorpeoplenovel00frie` (Boston Public Library; 500 ppi; 264 leaves).
Eligibility: re-checked 2026-11-29: qualifies under all five rules (1900 Houghton, Mifflin and Company first edition; complete 500 ppi BPL `_jp2.zip` scan; no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, or Online Books Page; no post-1914 trade/scholarly print edition, only POD scan reprints; author Isaac Kahn Friedman, 1870–1931, published before 1914).

## Status
Stage reached: Published v1 (2026-11-30).

## Page map
- `p0000` colour card (`hidden_leaves: [0]`)
- `p0001` front cover (grey cloth stamped in black and terracotta red, signed `BW-T`, title `POOR PEOPLE / I. K. FRIEDMAN` -> `images/cover.jpg`)
- `p0002`–`p0006` endpapers, Houghton Mifflin / BPL Archive Collection bookplate, blank flyleaf, BPL digitization notice (not transcribed)
- `p0007` title page (`POOR PEOPLE / A Novel / BY / I. K. FRIEDMAN / AUTHOR OF “THE LUCKY NUMBER”`, Riverside Press device -> `images/p0007-1.jpg`, `BOSTON AND NEW YORK / HOUGHTON, MIFFLIN AND COMPANY / The Riverside Press, Cambridge / 1900`)
- `p0008` copyright verso (`COPYRIGHT, 1900, BY I. K. FRIEDMAN / ALL RIGHTS RESERVED`)
- `p0009` printed Contents (`PROEM` p. 1, Ch. `I.`–`XXV.` pp. 5–224, `EPILOGUE` p. 242)
- `p0010` blank verso (`[[blank]]`)
- `p0011`–`p0014` Proem (pp. [1]–4)
- `p0015`–`p0251` Chapters I–XXV (pp. [5]–241)
- `p0252`–`p0254` Epilogue (pp. [242]–244)
- `p0255` blank verso (`[[blank]]`)
- `p0256` Riverside Press colophon (`ELECTROTYPED AND PRINTED / BY H. O. HOUGHTON AND CO. / The Riverside Press / CAMBRIDGE, MASS., U. S. A.`)
- `p0257`–`p0263` blank flyleaves, back endpapers, BPL barcode, back cover, back colour card (not transcribed)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`) and 12 full-size leaves (`p0001`, `p0007`–`p0009`, `p0011`, `p0015`, `p0081`, `p0142`, `p0193`, `p0252`, `p0254`, `p0256`) inspected 2026-11-29; `scandata.xml` verified continuous numeric pagination `2`–`252` with zero gaps; problems: none.

Drive cache: 7 zip parts (47.4 MB) uploaded 2026-11-29 into subfolder `poor-people-friedman` (`1fWTGifQUyukKjJQH-sSXTChgF6u8WZXz`) inside “19C Novels”.

## Decisions
- Cover image cropped from `p0001` around the decorative front cover frame, cleanly excluding the left-margin library paper label.
- Title-page Riverside Press publisher’s device cropped from `p0007` as ornament `images/p0007-1.jpg`.
- Transcribed leaf range: `p0007`–`p0256` (250 leaves: 248 text leaves + 2 blank versos `p0010`, `p0255`).
- Chapter openings use a taller capital followed by small capitals for the first word (e.g. `I<sc>t</sc>`, `M<sc>y</sc>`, `W<sc>hen</sc>`).
- Unnumbered chapter/Proem/Epilogue opening leaves (`p0011`, `p0015`, …, `p0252`) consistently carry `[[page ?]]`; `p0085`, `p0092`, `p0100` normalized to `[[page ?]]`.
- Printer’s errors marked with `[[corr]]` after scan verification: `p0031` (`[[corr protuding|protruding]]`), `p0048` (`[[corr minute.|minute.”]]`). Authorial spellings (`Cozzened`/`cozzens`, `payed`, `cineometographic`) and dialect kept verbatim.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-11-29 | Gemini Pro (`pro`) | 81/250 | 10 parallel batches; heavy recitation blocking on batches 1–3, 5–6, 8–10 |
| Draft (OCR fallback) | 2026-11-29 | Tesseract 5.3.4 + Gemini Pro (`pro`) | 169/250 | `ocr_fallback.py` across 7 parallel Pro subagents; 0 recitation blocks; 6 initial skipped patches fixed and re-applied (0 skipped); recorded in `draft/fallback.json` |
| Verify (2nd pass) | 2026-11-30 | Gemini Flash (`flash`) | 250/250 | 10 parallel batches; 51 corrections applied, 0 skipped (49 markup, 2 punctuation); `p0049`/`p0063`/`p0079`/`p0141` verified on scans |
| Blind Judge | 2026-11-30 | Gemini Pro (`pro`) | 2 spots / 2 pp | `p0068` (`to-night`), `p0200` (`ear-splitting`) — both verified (`2/2`) |
| Full `_djvu.txt` diff & scan checks | 2026-11-30 | Main session | 250/250 | 58,293 words vs 58,322 IA words (0 dropped lines); all 99 filtered word diffs verified as IA OCR errors; checked `p0031`, `p0048`, `p0049`, `p0063`, `p0079`, `p0082`, `p0097`, `p0126`, `p0141`, `p0148`, `p0168`, `p0172`, `p0188`, `p0192`, `p0204` on scans |
| Blind Audit | 2026-11-30 | Gemini Pro (`pro`) | 6 pp (4 fallback: `p0044`, `p0073`, `p0122`, `p0219`; 2 direct: `p0195`, `p0227`) | `28/28` planted errors found (`100%` recall), `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-11-30 | `preflight PASS: poor-people-friedman v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, joins 1, quote-balance 1, rare-forms 8, serial-commas 3, missing-stop 1, catchwords 1 — tools@af17409 2026-11-30` | `28/28` (`100%`), `0` real errors (6 pp incl. 4 fallback) | First publication; single-volume edition (250 leaves, 28 reading divisions, 1 ornament, 2 `[[corr]]` marks) |
