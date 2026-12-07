# Rachel Armstrong; or, Love and Theology: A Novel — Celia Parker Woolley (1887)

IA: `rachelarmstrongo00wool` (Boston Public Library; 456 leaves; 360 ppi).
Eligibility: re-checked 2026-12-06: complete single-volume 1887 English novel (Boston: Ticknor and Company, Seventh Edition, copyright 1887; originally issued as *Love and Theology*, 1887); no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, CWW, or OBP; no real post-1914 print edition; author Celia Parker Woolley (1848–1918) died over 70 years ago.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, `worddiff.py` clean, HTML verified) | Next step: `@coordinator` publish & carousel

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (`RACHEL ARMSTRONG / CELIA PARKER WOOLLEY`)
- `p0002`: front pastedown (blank)
- `p0003`: Boston Public Library Archive Collection bookplate
- `p0004`: blank
- `p0005`: IA digitization note (2025, Boston Public Library)
- `p0006`: blank
- `p0007`: half-title (`LOVE AND THEOLOGY`)
- `p0008`: front advertisement (*A Girl Graduate*, Ticknor and Company)
- `p0009`: title page (`RACHEL ARMSTRONG / OR / LOVE AND THEOLOGY / A Novel / BY / CELIA PARKER WOOLLEY / SEVENTH EDITION / [Ticknor device] / BOSTON / TICKNOR AND COMPANY / 211 Tremont Street`)
- `p0010`: copyright page (`Copyright, 1887, By TICKNOR AND COMPANY. All rights reserved.` / `PRESS OF ROCKWELL AND CHURCHILL, BOSTON, U.S.A.`)
- `p0011`–`p0012`: Contents (unnumbered, p. 6; Chapters I–XXVII)
- `p0013`–`p0445`: body text, pp. 7–439 continuous (27 chapters: Ch. I p. 7 through Ch. XXVII “Afterwards” pp. 429–439; leaf = printed page + 6)
- `p0446`: blank
- `p0447`–`p0448`: back advertisements (*Looking Backward*, *Queen Money*, Ticknor and Company)
- `p0449`–`p0452`: blank endpapers
- `p0453`: back pastedown with BPL barcode
- `p0454`: back cover
- `p0455`: colour card (`hidden_leaves`)

Scan check: all 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`), 15 full-size leaves (`p0001`, `p0007`–`p0013`, `p0101`, `p0184`, `p0256`, `p0344`, `p0417`, `p0445`, `p0447`), and full-book pixel-extent height check completed 2026-12-06; problems: none (all 16 short body pages are chapter endings; zero missing, duplicated, clipped, or torn pages).

## Decisions
- Chapter openings use a drop initial followed by full capitals (`THE`, `ARTHUR`, `BESIDES`, `RACHEL ARMSTRONG`, etc.), transcribed in full capitals without `<sc>` (`notes/lessons.md`).
- Front cover (`p0001`) has clearly readable gilt title and author lettering on navy cloth; used for `images/cover.jpg` (`--kind cover`).
- Ticknor & Company publisher’s device on title page (`p0009`) cropped as `images/p0009-1.jpg` and listed in `ornaments`.
- Leaves transcribed: `p0007`–`p0448` (442 leaves; omitting colour cards, library plates, IA digitization notice, blank endpapers, and covers).
- `keep_hyphens`: `p0131` (`black-edged`), `p0283` (`self-convicted`), `p0439` (`house-keeping`).
- Unjudged Flash verify checks: restored `[[cont]]` on `p0189` and `p0399` (both flush-left continuations after full-width preceding lines); kept Flash’s italic fix on `p0411` (`<i>there!</i>`, confirmed on scan).
- Eight confirmed printed errors marked with `[[corr]]` after zoomed scan-crop inspection: `p0039` (`said.` → `said,`), `p0057` (`Virgina` → `Virginia`), `p0058` (`excursoins` → `excursions`), `p0065` (`aud` → `and`), `p0119` (`it!”` → `it!`), `p0208` (`opposite.` → `opposite.”`), `p0359` (`againt` → `against`), `p0409` (`Oh,` → `“Oh,`).
- Printed `Danté’s` (`p0419`), dialect forms (`handwritin’`, `tare`, `’xpect`, `meetin’s`, `’xcitement`, `firin’`, `’xcite`, `vagabon’`, `sellin’`, `onter`, `persuadin’`), reverential `He` (`p0412`, `p0428`), and grammatical `that | that` (`p0205`→`p0206`) confirmed on scans and kept as printed.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch & prep | 2026-12-06 | — | 456 | IA `rachelarmstrongo00wool`; 11 Drive zip parts (82.5 MB, folder `17IXDr7-yN-hbadZR18sePC3gRxGo0o74`); `cover.jpg` + `p0009-1.jpg` |
| Draft | 2026-12-06 | Pro + `ocr_fallback.py` (Tesseract + Pro JSONL) | 442 | 30 direct Pro (`p0007`–`p0013`, `p0032`–`p0041`, `p0057`–`p0066`, `p0233`, `p0234`, `p0236`) + 412 `ocr_fallback.py` (recitation filter); 0 skipped patches; normalized |
| Second pass | 2026-12-07 | Flash | 442 | 18 batches via `@coordinator`; 19 corrections applied (16 word/cap, 3 markup), 0 skipped |
| Blind judge | 2026-12-07 | Pro (fresh) | 15 (16 spots) | `draft` won 16/16 (14 full-cap chapter openings, 1 `To-day`, 1 printed `Virgina` on `p0057` marked `[[corr]]`) |
| Worddiff & preflight | 2026-12-07 | — | 442 | `worddiff.py`: 0 dropped lines/sentences (32 flagged = running heads/DjVu noise); 8 `[[corr]]`; 3 `keep_hyphens`; 0 waivers; HTML preview (`01.html`, `02.html`, `28.html`, `index.html`) verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-07 | `preflight PASS: rachel-armstrong-woolley v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, accents 1, rare-forms 12, serial-commas 2, missing-stop 4, catchwords 1 — tools@a1bf1c2a 2026-12-07` | — | Ready to publish (97,394 reading words, 28 reading divisions) |
