# The Diamond Cross: A Tale of American Society — William Barnet Phillips (1866)

Slug: `diamond-cross-phillips`
IA: `diamondcrosstale00phil` (Library of Congress, 364 leaves, 1 vol., New York: Hilton & Co., 1866)

## Status
Stage 1 (scan verification, cover, & Drive cache) complete; 9 draft batches prepared (`351` pages: `p0007,p0009-p0358`).

## Leaf / page map
- `p0000`–`p0006`: Color card, cover, endpapers (skip)
- `p0007`: Title page (`THE DIAMOND CROSS: / A Tale of American Society. / BY / WILLIAM BARNET PHILLIPS. / NEW YORK: / HILTON & CO., PUBLISHERS.`) — also `images/cover.jpg`
- `p0008`: Copyright verso (`blank`/hidden)
- `p0009`–`p0358`: Body text, Chapter I–Chapter XXXIII, pp. [3]–352 (`p0358` ends `THE END.`)
- `p0359`–`p0363`: Endpapers, LC barcode, color card (skip)

## Scan completeness check
- Inspected all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`).
- `_scandata.xml`: 364 leaves, zero internal Delete leaves (only `p0000` and `p0363` Color Cards), zero folio gaps.

## Transcription & verification
- Pro direct draft: 9 pp. (`p0093`, `p0128`–`p0131`, `p0252`–`p0253`, etc.); remaining batches hit recitation blocks and were routed through Option A `ocr_fallback.py` (parallel Tesseract + surgical Pro JSONL): 342 pp., 2,582 patches applied, only 1 skipped (`p0072`, fixed manually).
- Flash verify: 351/351 (118 corrections, 1 skipped due to already-curled apostrophe on `p0294`).
- Blind Pro judge: 72 spots / 65 pp. (61 verified, 11 draft).
- Added blank verso `p0008.txt`.
- Duplicate/reset leaf: `p0054` (printed p. 48) and `p0055` (printed p. 49) contain the same text reset in type; `p0055` (penciled `+` at top right) corrects `swaggers`→`swaggerers`, `adventurers`→`adventures`, `gold hunting`→`gold-hunting`, and `were punctual`→`was punctual`. Marked `p0054.txt` `[[blank]]` so the corrected text appears once in reading editions.
- Removed uncropped repeating stock tail-piece placeholders.

## Worddiff completeness check
- `worddiff (all): djvu=115879 ours=112704 flagged=9` (all cover/title/copyright noise and running heads; 0 dropped).

## Preflight
`preflight PASS: diamond-cross-phillips v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, quote-balance 28, drop-head-title 1, openings 4, accents 4, misprints 3, rare-forms 43, missing-stop 5, lowercase-after-stop 16 — tools@7c9d17dd3 2026-12-25`

