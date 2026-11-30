# My Enemy Jones: An Extravaganza — Robert Barr (1913)

IA: `myenemyjonesextr00barr` (Thomas Fisher Rare Book Library, University of Toronto; 500 ppi; 258 leaves).
Eligibility: re-checked 2026-11-30: qualifies under all five rules (1913 Eveleigh Nash first edition, `1700 <= 1913 <= 1913`; complete 500 ppi Toronto `_jp2.zip` scan; no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, or Online Books Page; no post-1914 print edition — only 1996 CIHM microform catalog record; Robert Barr, 1849–1912, died >70 years ago).

## Status
Stage reached: Stage 4 (Flash verify, blind Pro judge, full `_djvu.txt` diff, scan checks, preflight 1/1 audit remaining) | Next step: Stage 5 blind sampled audit (`p0046`, `p0071`, `p0133`, `p0163`, `p0199`, `p0214`) and publish.

## Page map
- `p0000` colour card (`hidden_leaves: [0]`)
- `p0001` front cover (crimson cloth stamped in black `MY ENEMY / JONES / ROBERT BARR` -> `images/cover.jpg`)
- `p0002`–`p0004` Fisher Library bookplate, inscribed flyleaf (`Oliver Jones 26 Sept. 1914`), blank verso (not transcribed)
- `p0005` half-title (`MY ENEMY JONES`)
- `p0006` blank verso (`[[blank]]`)
- `p0007` title page (`MY ENEMY / JONES / AN EXTRAVAGANZA / BY / ROBERT BARR / AUTHOR OF / “THE MUTABLE MANY” “STRANLEIGH’S MILLIONS” ETC. / LONDON / EVELEIGH NASH / 1913`)
- `p0008` blank verso (`[[blank]]`)
- `p0009` printed Contents (`v`: Ch. `I.`–`XIX.` pp. `1`–`214`)
- `p0010` blank verso (`[[blank]]`, BPL/Toronto digitization stamp)
- `p0011`–`p0235` Chapters I–XIX (pp. `1`–`225`, ending `“THE AMERICAN.”`)
- `p0236` Morrison & Gibb colophon (`Printed by / MORRISON & GIBB, LIMITED / Edinburgh`)
- `p0237`–`p0251` separately paginated 15-page `MR. EVELEIGH NASH’S LIST OF NEW BOOKS` (not transcribed)
- `p0252`–`p0257` blank endpapers, back cover, back colour card (not transcribed)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`) and 12 full-size leaves (`p0001`, `p0005`, `p0007`, `p0009`, `p0011`, `p0036`, `p0073`, `p0145`, `p0199`, `p0234`–`p0236`) inspected 2026-11-30; `scandata.xml` verified continuous novel pagination `1`–`225` with zero gaps; problems: none.

Drive cache: 7 zip parts (53.3 MB) uploaded 2026-11-30 into subfolder `my-enemy-jones-barr` (`1Kzq9D13h0W6nI8ifgAsfVAM46FK3tAz8`) inside “19C Novels”.

## Decisions
- Cover image cropped directly from `p0001` (clean crimson cloth with clearly readable black lettering).
- Transcribed leaf range: `p0005`–`p0236` (232 leaves: 229 text leaves + 3 blank versos `p0006`, `p0008`, `p0010`); separately bound 15-page publisher’s catalogue (`p0237`–`p0251`) excluded.
- Bottom-left printer’s signatures (`A`–`P`) omitted; bottom-centered folios (`v`, `1`–`225`) recorded in `[[page N]]`.
- Book title `MY ENEMY JONES` above Chapter I on `p0011` omitted so reading editions open with the title page.
- Chapter openings use taller initial capital + small capitals for the first word (e.g. `A<sc>t</sc>`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-11-30 | Gemini Pro (`pro`) | 60/232 | 10 parallel batches with fast-bail after 2 consecutive recitation blocks (completed in 15 min) |
| Draft (OCR fallback) | 2026-11-30 | Tesseract 5.3.4 + Gemini Pro (`pro`) | 172/232 | `ocr_fallback.py` across 7 parallel Pro subagents; 0 recitation blocks; 2 initial skipped patches fixed (`p0076`, `p0139`, 0 skipped); recorded in `draft/fallback.json` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
