# Let Not Man Put Asunder — Basil King (1910)

IA: `letnotmanputasun00king` (Fisher - University of Toronto; 442 leaves, `_jp2.zip`).
Eligibility: re-checked 2026-12-29 (pre-1914 English novel, Grosset & Dunlap 1910 reprint of Harper & Brothers 1901 edition, complete continuous scan).

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: independent verification (`@verifier`)

## Page map
- `p0000`: colour card (`addToAccessFormats="false"`)
- `p0001`: front cover ("LET NOT MAN PUT ASUNDER / A Story of Modern American Life") -> `images/cover.jpg` (633×1000)
- `p0002`: library bookplate (University of Toronto / Massey College)
- `p0003`–`p0004`: blank
- `p0005`: title page (`Let Not Man Put Asunder / A Novel / By Basil King`; torch emblem cropped to `images/p0005-1.jpg`, 124×162)
- `p0006`: copyright page (`Copyright, 1901, by Harper & Brothers. All rights reserved.`)
- `p0007`: half-title `Part I`
- `p0008`: blank
- `p0009`–`p0138`: Part I, Chapters I–XI (pp. 3–132; `p0138` blank verso)
- `p0139`: half-title `Part II` (p. 133)
- `p0140`: blank (p. 134)
- `p0141`–`p0238`: Part II, Chapters I–X (pp. 135–232; `p0238` blank verso)
- `p0239`: half-title `Part III` (p. 233)
- `p0240`: blank (p. 234)
- `p0241`–`p0282`: Part III, Chapters I–IV (pp. 235–276)
- `p0283`: half-title `Part IV` (p. 277)
- `p0284`: blank (p. 278)
- `p0285`–`p0358`: Part IV, Chapters I–VII (pp. 279–352)
- `p0359`: half-title `Part V` (p. 353)
- `p0360`: blank (p. 354)
- `p0361`–`p0431`: Part V, Chapters I–VII (pp. 355–425; ends `THE END` on `p0431`)
- `p0432`: blank
- `p0433`–`p0436`: publisher's advertisements (Grosset & Dunlap)
- `p0437`–`p0439`: blank
- `p0440`: back cover
- `p0441`: colour card (`addToAccessFormats="false"`)

`source.hidden_leaves`: `[0, 441]` (exact match to IA `_scandata.xml` `addToAccessFormats="false"`).
Drive cache: folder `1KOIODj68aLMG2lKu0n_0sW6j83Q8Qo2B` (18 parts, 138.2 MB).
Scan check: all 12 contact sheets and 14 full-size leaves inspected 2026-12-29; image dimension scan across all 442 leaves (median 1130×1800, zero outliers >80px); pixel-extent ink height scan across all 423 text leaves (min=1062 on Part III half-title `p0239`, p5=1461, median=1589, max=1656); printed page numbers 3–425 continuous with zero gaps/duplicates. Problems: none.

## Decisions
- Direct Pro drafting hit automated recitation filtering on body text starting at `p0009`; `p0005`–`p0007` drafted directly by Pro, `p0009`–`p0431` (419 pages excluding blank versos `p0140, p0240, p0284, p0360`) drafted via local Tesseract OCR + Pro JSONL fallback (`ocr_fallback.py`).
- Unwrapped Tesseract hard line wraps across 405 prose files and 56 `[[cont]]` blocks, preserving real compound hyphens and keeping soft syllable breaks joined.
- Blank versos `p0008`, `p0140`, `p0240`, `p0284`, `p0360` written as `[[blank]]` (total 427 page files in `pages/`).
- Unjudged Flash edits checked on scans: `p0165` `[[cont]]` kept; `p0123` `abandon` roman kept; `p0163` `<i>Tristram!</i>` reverted to roman; `p0334` `<i>tragically</i>` reverted to roman.
- Printed typos marked with `[[corr]]` (6 total, all confirmed on scan): `p0060` `try.→try,`, `p0126` `again.→again,`, `p0198` `concious→conscious`, `p0265` `enter..→enter.`, `p0281` `by.→by,`, `p0425` `sne→she`.
- `judge/report.txt` (7 spots) all checked on scans: `p0005` `SHRINE.`, `p0036` `“Y<sc>ou</sc>`, `p0224` `in a minute.`, `p0261` `Harry, dear;`, `p0314` `to-morrow.`, `p0370` `<blockquote>` + `<i>January</i>` kept; `p0370` `“‘Some one` corrected to `“Some one`.
- `p0422`–`p0423`: closed `<i>` at end of `p0422` (`benedicta</i>`) across page break so inline markup balances cleanly.
- `preflight` observe items checked: `rare-forms` (3: `feeing`, `patly`, `anges`) are real words; `missing-stop` (3: `all His`, `while He`, `only His` on `p0132`) are reverential capitals; `accents` (11) are English/French pairs; `serial-commas` (3) are 2-item phrases; `hyphen-joins` (9) are normal syllable breaks.
- `worddiff.py`: `djvu=120294 ours=115791 flagged=57` — all running headers (`let not man put asunder`), bookplate on `p0005`, hyphen splits in DjVu OCR, or Grosset & Dunlap ads after `p0431`; 0 dropped body lines.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-29 | Gemini Pro | 3 (`p0005`–`p0007`) | Recitation block on `p0009`+ |
| Draft (fallback) | 2026-12-29 | Tesseract + Gemini Pro JSONL | 419 | 10 skipped patches fixed against scans |
| Verify | 2026-12-29 | Gemini Flash | 422 | 477 applied (`words: 4, punctuation: 60, markup: 413`), 1 skipped (`p0331` no-op), 0 length outliers |
| Blind judge | 2026-12-29 | Gemini Pro | 24 (64 spots) | `verified: 59, draft: 5`; 7 spots in `report.txt` checked on scan |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `preflight PASS: let-not-man-put-asunder-king v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, joins 1, quote-balance 2, accents 11, rare-forms 3, serial-commas 3, missing-stop 3 — tools@7add911a0 2026-12-29` | — | Pending `@verifier` clearance |
