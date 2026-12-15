# The Old House by the Boyne; or, Recollections of an Irish Borough — Mary Anne Sadlier (1865)

IA: `oldhousebyboyne00sadl` (Library of Congress; 382 prepared leaves; 374 transcribed leaves incl. 2 blank versos, frontispiece, and engraved title).
Eligibility: checked and visually verified 2026-12-03: original English-language Irish novel by Mary Anne Sadlier (“Mrs. J. Sadlier”; New York and Montreal: D. & J. Sadlier & Co., 1865, 1 vol.); complete 300 ppi LOC scan on IA (`_jp2.zip`); not in PG, Standard Ebooks, Wikisource, Faded Page, Online Books Page, or CWW; no post-1914 non-POD print edition.

## Status
Stage reached: Stage 5 complete (preflight PASS, blind audit 30/30 = 100%, 0 real errors) | Next step: Publish v1

## Page map
- `p0000`: color card (omitted)
- `p0001`–`p0003`: blind/gilt front board (untitled), LOC bookplate, blank frontispiece recto (omitted)
- `p0004`: Frontispiece engraving (`ST. BERNARD’S CHAPEL—MELLIFONT ABBEY.`, signed `HANLON`; cropped as `images/p0004-1.jpg`)
- `p0005`: Engraved vignette title page (`The Old House by the Boyne. / BY MRS. J. SADLIER. / THE BOYNE OBELISK. / NEW YORK: D. & J. SADLIER & CO.`; cropped for `images/cover.jpg` and `images/p0005-1.jpg`)
- `p0006`: Blank verso
- `p0007`: Printed title page; `p0008`: copyright & stereotyper verso (`Entered ... 1865`, `Vincent Dill`)
- `p0009`: Dedication (signed `M. A. S.`, `NEW YORK, June, 1865.`); `p0010`: blank verso
- `p0011`–`p0377`: Novel body, Ch. I–XIX, pp. [9]–375 (`leaf = page + 2`; `p0062` misprinted folio `50` for `60`; `p0225` two printer-transposed lines restored; 16 chapter-end tail-piece woodcuts + floral `Finis.` tailpiece `images/p0377-1.jpg`; Hiberno-English dialect, verse excerpts, asterisk footnotes incl. two-page footnote `p0265`–`p0266`)
- `p0378`–`p0381`: blank verso, rear endpaper, back cover, color card (omitted; no rear ads)

Scan check: all 10 contact sheets (`sheet-01`–`sheet-10`) and 27 full-size leaves checked 2026-12-03 by a Gemini Pro inspection subagent; problems: none.

## Decisions
- Used engraved vignette title page (`p0005`) for `images/cover.jpg` (untitled front cloth board `p0001`).
- Cropped Hanlon frontispiece `p0004-1.jpg`, engraved title `p0005-1.jpg`, all 16 chapter-end woodcut tail-pieces (`p0044-1.jpg`–`p0349-1.jpg`), and `Finis.` tailpiece `p0377-1.jpg`; all visually verified on ornament sheets.
- Preserved Hiberno-English dialect verbatim and retained printed misprinted folio `50` on `p0062`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1 Scan check | 2026-12-03 | Gemini Pro | 382 (10 sheets) | Spotless; 374 leaves selected for transcription |
| 2 Draft | 2026-12-03 | Gemini Pro (2 direct + 10 fallback subagents) | 374 (7 direct + 367 fallback) | 367 body leaves (`p0011`–`p0377`) via `ocr_fallback.py` (`0` skipped patches after fixing 9 `.corr` matches); normalized cleanly |
| 3 Verify & judge | 2026-12-03 | Gemini Flash (4 subagents) + Gemini Pro (blind judge) | 374 | Flash applied `84` corrections (`1` skipped `p0108` `Hunting’s`→`Bunting’s` verified and applied in Stage 4; `0` `[[cont]]` diffs, `0` outliers); blind Pro judge settled `24` spots on `23` pages (`5` draft, `9` verified, `10` `neither`) |
| 4 Spot-check & structure | 2026-12-03 | Gemini Pro | 374 | `worddiff.py` across 92,871 words confirmed `0` dropped lines and highlighted `p0225` two printer-transposed lines (restored to reading order); 2×–6× crops verified all judge/quote-balance/rare-forms/front-matter items, standardized all 17 ornament alt-texts, added `keep_hyphens: ["p0346"]` (`salle-a-manger`), and marked `67` printer errors with `[[corr]]` (`lowercase-after-stop` `0`; `quote-balance` reduced from 16 to 9 genuine prose-after-`<verse>` blocks) |
| 5 Blind audit | 2026-12-03 | Gemini Pro (fresh blind auditor) | 6 fallback (`p0196`, `p0241`, `p0255`, `p0290`, `p0317`, `p0327`) | `30/30` (`100%`) recall, `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-03 | `preflight PASS: old-house-by-the-boyne-sadlier v1 — 0 to fix, 0 waived; to look at: hyphen-joins 11, folios 2, quote-balance 9, rare-forms 21, serial-commas 3, missing-stop 2 — tools@38de9bfe 2026-12-03` | `6 fallback pp, 30/30 (100%), 0 real errors` | First publication (44th novel; first Irish novel) |
| 2 | 2026-12-15 | `preflight PASS: old-house-by-the-boyne-sadlier v2 — 0 to fix, 0 waived; to look at: hyphen-joins 11, folios 2, quote-balance 9, rare-forms 10, serial-commas 3, missing-stop 2 — tools@aaf897d0c 2026-12-15` | `audit-011` | Audit #11 (`audit-011`) fixes: `<i>me?</i>` (`p0078`) and `[[corr Whc|Who]]` (`p0259`) |
