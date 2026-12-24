# Paul Fane; or, Parts of a Life Else Untold — Nathaniel Parker Willis (1857)

IA: `paulfaneparts00willrich` (University of California Libraries / CDL; 500 ppi; 424 images, leaf numbers `p0001`–`p0425` with `p0421` absent in archive).
Eligibility: re-checked 2026-12-24: original English novel by Nathaniel Parker Willis (1806–1867), published 1857 (New York: C. Scribner, 377 & 379 Broadway; Boston: A. Williams & Co.; London: Sampson Low, Son & Co.; copyright 1856). Complete `_jp2.zip` scan on IA (669.3 MB, 500 ppi). No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books Page; quoted-phrase Google search (`"look of high birth which throws a protecting atmosphere of purity around it"`) returned 0 hits. No post-1914 reset print edition found (only POD scan replicas). Author died 1867 (>70 years ago).

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: publish (`tools/publish.py paul-fane-willis`)

## Page map
- `p0001` front cover (dark blind-stamped cloth, no readable title)
- `p0002` inside front cover / UC Berkeley Alumni’s Book Fund bookplate
- `p0003`–`p0006` blank front flyleaves (`p0005` has faint pencil signature)
- `p0007` title page (`[1]`) — used for `images/cover.jpg`
- `p0008` copyright / stereotyper / printer imprint (`[2]`; W. M. Tinson, stereotyper; George Russell & Co., printers; copyright 1856 by Charles Scribner; faint pencil “English Alumnus” and blind perforation stamp “UNIV. OF CALIFORNIA”)
- `p0009`–`p0014` Contents (`iii`–`viii`, Chapters I–XXXV; `p0009` has pencil call number `PS3324 P38 1857 MAIN` and accession stamp `405954`)
- `p0015`–`p0408` Novel body, Chapters I–XXXV (printed pp. `[9]`–`402`, constant offset `printed = leaf - 6`; `p0015` opens Chapter I with perforation stamp in upper margin; `p0016` has perforation stamp in upper margin; `p0408` ends cleanly with `THE END.`)
- `p0409`–`p0414` Publisher’s advertisements (`BOOKS PUBLISHED BY CHAS. SCRIBNER.`, 6 pages)
- `p0415`–`p0417` blank back flyleaves
- `p0418` UC Berkeley Return Circulation Department slip
- `p0419` UC Berkeley barcode / inside back board
- `p0420` blank endpaper
- `p0421` absent from IA archive (skipped blank leaf between back endpaper and back board)
- `p0422` dark cloth back cover
- `p0423` colour target card
- `p0424`–`p0425` blank / white edge leaves

**Draft range:** `p0007-p0408` (402 leaves: front matter `p0007-p0014` + body `p0015-p0408`).

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`) and 14 full-size leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0014`, `p0015`, `p0016`, `p0044`, `p0120`, `p0200`, `p0280`, `p0360`, `p0407`, `p0408`, `p0409`) checked 2026-12-24; pixel-height scan across all 424 prepared images confirmed uniform height 1800 px (widths 1025–1207 px), zero short/torn leaves.
Special print features:
- No illustrations or plates; only simple ornamental swell-dash rules at title/contents/chapter headings.
- No errata slip.
- No missing, duplicated, torn, or obscured text leaves. Perforation stamp “UNIV. OF CALIFORNIA” appears in upper blank margins of `p0015`–`p0016` and middle of `p0007`–`p0008`, clear of body text.
- Note on `p0200` (p. 194, line 6): missing period after `thrown its light` in print (check during transcription/preflight).

## Decisions
- `images/cover.jpg` cropped from full-colour title page `p0007` (569×1000 px, RGB, quality 75) because the dark blind-stamped front cover (`p0001`) has no readable title.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Prep & Drive cache | 2026-12-24 | coordinator/prep-willis | `p0001`–`p0425` | 424 images, 11 sheets; draft range `p0007`–`p0408` |
| Draft | 2026-12-24 | gemini-pro | `p0007`–`p0408` | 17 batches, 402/402 complete, 0 recitation blocks |
| Verify | 2026-12-24 | gemini-flash | `p0007`–`p0408` | 402/402, 31 corrections applied, 0 skipped |
| Judge | 2026-12-24 | gemini-pro (blind) | 9 pages | 11 spots: 8 draft, 3 verified |
| Preflight & worddiff | 2026-12-24 | prep-willis | 402 pages | 97,092 words; 14 `[[corr]]`; worddiff 0 dropped lines; `preflight PASS: paul-fane-willis v1 — 0 to fix, 0 waived — tools@572b72ad9 2026-12-24` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
