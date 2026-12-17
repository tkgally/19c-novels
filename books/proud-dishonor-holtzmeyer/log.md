# A Proud Dishonor — Genie Holtzmeyer (1889)

IA: `prouddishonornov00rose` (Library of Congress; 304 leaves, `p0000`–`p0303`, 300 ppi).
Eligibility: Checked 2026-12-16: Rule 1: complete 300 ppi Library of Congress scan on IA with `_jp2.zip` (304 images, 0 `_scandata.xml` Deletes, continuous pp. [5]–273 with 0 gaps, ending “THE END.” on p. 273). Rule 2: original English novel published 1889 (New York: A. L. Burt, 1 vol.; by Genie Holtzmeyer [Mrs. Sydney Rosenfeld]). Rule 3: not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Penn Online Books Page, A Celebration of Women Writers, or Google quoted-phrase search. Rule 4: no post-1914 trade or scholarly reprint found. Rule 5: published before 1914.

## Status
Stage reached: Stage 4 text/structure/HTML checks complete (0 enforce failures) | Next step: Final `preflight.py` (with `epubcheck` + LibreOffice) and publication by `@coordinator`.

## Page map
- `p0000`: colour card
- `p0001`: front cover (Library of Congress buckram binding, untitled)
- `p0002`–`p0006`: LC bookplate and blank endpapers
- `p0007`: original illustrated front paper wrapper (“THE MANHATTAN SERIES. No. 15. / A PROUD DISHONOR. / BY GENIE HOLTZMEYER. / (MRS. SYDNEY ROSENFELD.) / A. L. BURT, PUBLISHER, NEW YORK / December, 1889.”) — used for `images/cover.jpg`
- `p0008`–`p0009`: blank leaves
- `p0010`: publisher’s series list (“THE MANHATTAN SERIES OF POPULAR NOVELS”)
- `p0011`: title page (with George Eliot epigraph and A. L. Burt publisher’s device -> `images/p0011-1.jpg`)
- `p0012`: copyright page (“COPYRIGHT 1889, BY A. L. BURT.”) — JSON-only (`reading: false`)
- `p0013`–`p0281`: body text, printed pp. [5]–273 (`printed = leaf - 8`), 29 chapters (Ch. I `p0013` p. [5] through Ch. XXIX `p0273` p. 265, ending “THE END.” on `p0281` p. 273)
- `p0282`: blank verso of p. 273
- `p0283`–`p0290`: A. L. Burt’s back advertisements
- `p0291`–`p0295`: blank endpapers
- `p0296`: original back paper wrapper (Sohmer Pianos / Brainerd & Armstrong Silks ads)
- `p0297`–`p0302`: blank endpapers and back cover
- `p0303`: colour card

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), PIL pixel-extent height & brightness check (0 body outliers, 0 dark body pages), and 14 full-size leaves (`p0007`, `p0011`, `p0012`, `p0013`, `p0033`, `p0064`, `p0099`, `p0134`, `p0169`, `p0205`, `p0240`, `p0273`, `p0280`, `p0281`) inspected 2026-12-17; problems: none.

## Decisions
- `images/cover.jpg` (658×1000) extracted in full colour from original illustrated Manhattan Series paper wrapper `p0007`; `images/p0011-1.jpg` (600×334, greyscale) cropped from the A. L. Burt publisher’s device on title page `p0011` and registered in `book.json` `"ornaments"`.
- Transcribed `p0011`–`p0281` (271 leaves: title page, copyright, and body pp. [5]–273), omitting commercial series ads and back catalogue (`p0010`, `p0283`–`p0290`, `p0296`).
- Omitted drop-head title repeating book title above Chapter I on `p0013`; standardized all 29 chapter openings to drop initial + ALL CAPS (matching the printed type confirmed on zoomed crops).
- Added `keep_hyphens: ["p0094"]` (`pocket-book`).
- Zoomed-crop check on `p0090` confirmed printed `“‘J. M.!’` (single closing quote, not double); restored cleanly without `[[corr]]`.
- Confirmed 8 printer’s errors on zoomed crops and marked with `[[corr printed|corrected]]`: `p0037` (`nuisances`→`nuisances.`), `p0042` (`You`→`“You`), `p0056` (`aud`→`and`), `p0074` (`room.`→`room,`), `p0082` (`deepiy`→`deeply`), `p0102` (`I`→`“I`), `p0120` (`delight.`→`delight,`), `p0126` (`stangers`→`strangers`).
- Worddiff against `_djvu.txt`: 0 dropped lines/words across 67,189 words (`flagged=6` solely from front wrapper/series ads, running header on `p0041`, and back ads).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-17 | — | 304 (271 to transcribe) | Scan PASS; Drive folder `16QWmNYXyiXqLDLzYErdTZU0YM1gAYaZu` (9 parts, 69.2 MB); 11 draft batches (`batch-01.md`–`batch-11.md`) |
| Stage 2 draft | 2026-12-17 | Gemini Pro | 271 | 11 batches, 0 recitation blocks |
| Stage 3 verify + judge | 2026-12-17 | Gemini Flash + Pro | 271 | Flash applied 2 edits, 0 skipped; blind judge checked `p0090` (refined on zoomed crop in Stage 4) |
| Stage 4 QA + build | 2026-12-17 | — | 271 | Zoomed crops checked for all observe lists; 8 `[[corr]]`; 0 worddiff drops; all non-LibreOffice preflight checks PASS |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

| 1 | 2026-12-17 | `preflight PASS: proud-dishonor-holtzmeyer v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, quote-balance 1, accents 1, misprints 2, rare-forms 2, serial-commas 4, missing-stop 3, catchwords 1 — tools@4e92dfc55 2026-12-17` | corpus audit cadence | First publication (200th novel). |
