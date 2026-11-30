# My Enemy Jones: An Extravaganza — Robert Barr (1913)

IA: `myenemyjonesextr00barr` (Thomas Fisher Rare Book Library, University of Toronto; 500 ppi; 258 leaves).
Eligibility: re-checked 2026-11-30: qualifies under all five rules (1913 Eveleigh Nash first edition, `1700 <= 1913 <= 1913`; complete 500 ppi Toronto `_jp2.zip` scan; no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, or Online Books Page; no post-1914 print edition — only 1996 CIHM microform catalog record; Robert Barr, 1849–1912, died >70 years ago).

## Status
Stage reached: Published v1 (2026-11-30).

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
- Five printer’s errors marked with `[[corr]]` after scan inspection: `p0109` (`[[corr everything.’|everything.”]]`), `p0114` (`[[corr Couraze|Courage]], <i>mon vieux</i>.”`), `p0165` (`[[corr think?’|think?”]]`), `p0195` (`[[corr know|know.]]`), `p0206` (`[[corr friendship”|friendship.”]]`). Verified `p0195` prints `scene` (pun with `tragedy`/`farce`, confirming blind judge over Flash’s `scheme`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-11-30 | Gemini Pro (`pro`) | 60/232 | 10 parallel batches with fast-bail after 2 consecutive recitation blocks (completed in 15 min) |
| Draft (OCR fallback) | 2026-11-30 | Tesseract 5.3.4 + Gemini Pro (`pro`) | 172/232 | `ocr_fallback.py` across 7 parallel Pro subagents; 0 recitation blocks; 2 initial skipped patches fixed (`p0076`, `p0139`, 0 skipped); recorded in `draft/fallback.json` |
| Verify (2nd pass) | 2026-11-30 | Gemini Flash (`flash`) | 232/232 | 10 parallel batches; 26 corrections applied, 0 skipped (4 words, 12 punctuation, 10 markup); `p0080`/`p0087`/`p0212` verified on scans |
| Blind Judge | 2026-11-30 | Gemini Pro (`pro`) | 16 spots / 14 pp | `2` draft / `13` verified / `1` `neither` (`p0007` `<sc>etc.</sc>`); scan checks verified `p0109`, `p0114`, `p0165`, `p0195` (`scene`), `p0206` |
| Full `_djvu.txt` diff & scan checks | 2026-11-30 | Main session | 232/232 | 42,926 words vs 42,808 IA words (0 dropped lines); all 152 filtered diffs verified as IA OCR noise; checked `p0080`, `p0087`, `p0109`, `p0114`, `p0148`, `p0165`, `p0195`, `p0206`, `p0212` on scans |
| Blind Audit | 2026-11-30 | Gemini Pro (`pro`) | 6 pp (4 fallback: `p0071`, `p0133`, `p0163`, `p0214`; 2 direct: `p0046`, `p0199`) | `30/30` planted errors found (`100%` recall), `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-11-30 | `preflight PASS: my-enemy-jones-barr v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, accents 4, rare-forms 4, serial-commas 1 — tools@27fd79a 2026-11-30` | `30/30` (`100%`), `0` real errors (6 pp incl. 4 fallback) | First publication; single-volume edition (232 leaves, 20 reading divisions, 5 `[[corr]]` marks) |
