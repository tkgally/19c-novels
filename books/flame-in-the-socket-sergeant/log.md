# The Flame in the Socket; or, A Valuable Life: A Novel — Adeline Sergeant (1901)

IA: `flameinsocketorv00serg` (The Library of Congress; 366 leaves).
Original wrapper: Oriental Library, Vol. I, No. 39, May 1901 (Rand, McNally & Co., Chicago and New York).
Copyright page (`p0008`): Copyright, 1897, by Rand, McNally & Co.; Copyright, 1901, by Rand, McNally & Co.

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: `@verifier` review, then publish.

## Page map
- `p0000` — color card (`hidden_leaves`, `addToAccessFormats="false"`)
- `p0001` — front library binding cover (blank dark cloth)
- `p0002` — front pastedown with LC bookplate (`PZ3 .S484 Fl.`)
- `p0003`–`p0006` — blank flyleaves
- `p0007` — title page (`THE / Flame in the Socket / OR / A VALUABLE LIFE / A Novel / BY ADELINE SERGEANT`, Rand, McNally & Company monogram `p0007-1`)
- `p0008` — copyright page (LC stamp + 1897/1901 copyright notices)
- `p0009`–`p0353` — body text, printed pp. 5–349 (Chapter I on `p0009` through Chapter XLI ending with `THE END.` on `p0353`; 345 continuous numbered pages, zero gaps or duplicates)
- `p0354` — blank verso (LC date stamp only)
- `p0355` — original illustrated paper wrapper cover (`images/cover.jpg`)
- `p0356`–`p0359` — end advertisements (Wheeler Ball Bearings, Coke Dandruff Cure, Pennsylvania Short Lines, Sen-Sen Gum; omitted)
- `p0360`–`p0363` — blank endpapers
- `p0364` — back library binding cover (LC barcode)
- `p0365` — color card (`hidden_leaves`, `addToAccessFormats="false"`)

`hidden_leaves`: `[0, 365]` (strictly `_scandata.xml` `addToAccessFormats="false"`).
Transcribed range: `p0007-p0353` (347 leaves).

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`), text-height extent scan across all 345 body leaves (34 short leaves, all chapter endings), and full-size key leaves (`p0007`, `p0008`, `p0009`, `p0353`, `p0355`) checked 2026-12-29; problems: none.

## Images
- `images/cover.jpg` — cropped from full-size colour `p0355` (original illustrated paper wrapper), 603×1000 px, verified visually.
- `images/p0007-1.jpg` — Rand, McNally publisher’s monogram cropped from `p0007`, 366×345 px, verified visually.

## Decisions
- Use the original illustrated paper wrapper bound at `p0355` as `images/cover.jpg` (front cloth library binding `p0001` is blank).
- Omit `p0356`–`p0359` (commercial advertisements bound after the original wrapper) from transcription.
- Judge report checks (`p0024`, `p0059`, `p0204`): `p0024` prints `cap- / tian` (marked `[[corr captian|captain]]`); `p0059` (`concerned—Ah!”`) and `p0204` (`but——my memory`) verified on full-size scans.
- `worddiff.py` against IA `_djvu.txt` (`djvu=113937`, `ours=111123`, 6 flagged): all non-drops (LC stamps on `p0007`/`p0008`, hyphenated `al-ready` + running head on `p0078`, chapter heading OCR noise on `p0307`, `_djvu.txt` garble on `p0327` verified complete on scan, omitted end ads after `p0353`).
- Preflight observe-list crop checks: all 8 `quote-balance` items (`p0095`, `p0098`, `p0133`, `p0146`, `p0187`, `p0216`, `p0232`, `p0317`) are printed as compositor typos (kept as printed). Marked 3 more unmistakable printer’s errors (`p0109` `[[corr fogotten|forgotten]]`, `p0283` `[[corr tears|tears.]]`, `p0330` `[[corr perpexed|perplexed]]`). Removed 2 stray ink/rising-space flecks misread as periods (`p0288` `need. to` → `need to`, `p0302` `not. try` → `not try`). Added `keep_hyphens`: `["p0184", "p0317", "p0320"]`. `p0251` confirmed printed `CHAPTER XXIX` with no period. `p0014→p0015` catchword flag is normal dialogue repetition. Fixed `p0007` image alt markup (`[[image: Rand, McNally & Company publisher’s monogram]]`) after verifier check so the filename is not leaked into `alt`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-29 | Gemini Pro | 214 | 14 batches; 133 pages hit recitation filter |
| Draft (fallback) | 2026-12-29 | Tesseract + Gemini Pro | 133 | `p0082–p0106`, `p0117–p0131`, `p0167–p0181`, `p0216`, `p0221–p0256`, `p0312`, `p0314–p0353`; 1 skipped patch (`p0097` `“Eh?”`) fixed on scan |
| Verify | 2026-12-29 | Gemini Flash | 347 | 19 corrections applied, 0 skipped; 7 judge spots; `p0334` `[[cont]]` removal confirmed on scan |
| Judge | 2026-12-29 | Gemini Pro | 7 spots | draft 1, verified 6; 3 report items checked on scans |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `preflight PASS: flame-in-the-socket-sergeant v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 8, drop-head-title 1, serial-commas 2, catchwords 1 — tools@11b31b5f8 2026-12-29` | pending | Ready for `@verifier` review |
