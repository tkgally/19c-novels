# Henry Powers (Banker.): How He Achieved a Fortune, and Married — Richard B. Kimball (1868)

IA: `henrypowersbanke00kimbrich` (University of California Libraries / UC Davis copy; 500 ppi; 352 images, leaf numbers `p0001`–`p0353` with `p0349` absent in the IA archive).
Eligibility: re-checked 2026-12-27 (vetted 2026-12-26 in `data/queue.json`): 1868 original English novel by Richard B. Kimball (1816–1892), complete readable IA `_jp2.zip` scan, no free digital reading edition elsewhere, no post-1914 print edition.

## Status
Stage reached: Stage 2 complete (334/334 Pro direct draft, 0 recitation blocks, normalized) | Next step: Stage 3 Flash second-pass verify (`gemini-3.8-flash-tiered`, 14 batches) + review + blind Pro judge.

## Page map
- `p0001`–`p0007`: front board, front endpaper (UC Davis library stamp on `p0002`), blank front flyleaves (excluded)
- `p0008`: publisher’s advertisement facing title page (“POPULAR NOVELS, By Richard B. Kimball.”) (`advertisements`, `reading: false`)
- `p0009`: title page (`titlepage`; Carleton Arabic-style publisher monogram cropped as `images/p0009-1.jpg`; clean crop above bottom UC Davis stamp used for `images/cover.jpg`)
- `p0010`: copyright verso (1868, Southern District of New York)
- `p0011`: dedication (“DEDICATED TO WILLIAM B. SHATTUCK, ESQ.”, signed R. B. K.)
- `p0012`: blank verso
- `p0013`–`p0017`: printed Contents (pp. `[vii]`, `viii`–`xi`, 36 chapters)
- `p0018`: blank verso
- `p0019`–`p0341`: novel text, Chapters I–XXXVI, printed pp. `[13]`–`335` (exact formula: `leaf − 6 = printed page`, zero gaps or duplicates across 323 body pages)
- `p0342`–`p0345`: blank rear flyleaves (excluded)
- `p0346`–`p0348`, `p0350`–`p0353`: library due-date slip, card pocket, back board, color/focus targets (excluded; `p0349` not present in IA archive)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), automated Pillow ink-extent/bbox and Laplacian edge-sharpness scans across all 352 leaves, and 15 full-size leaves (`p0008`, `p0009`, `p0010`, `p0011`, `p0013`, `p0017`, `p0019`, `p0051`, `p0128`, `p0203`, `p0223`, `p0266`, `p0322`, `p0323`, `p0339`, `p0340`, `p0341`) inspected 2026-12-27. Problems: minor camera motion blur on one opening (`p0322`–`p0323`, pp. 316–317); both pages inspected full-size and verified 100% readable; zero missing, torn, clipped, or obscured pages.

## Decisions
- `images/cover.jpg` cropped from color title page `p0009` (plain cloth outer board `p0001` has no readable title); bottom UC Davis library stamp cropped out cleanly. Recommended carousel `--kind title`.
- Carleton publisher monogram on title page cropped as `images/p0009-1.jpg` (ornament).
- Chapter openings use full-cap initial + small capitals (`I<sc>n</sc>`, `I <sc>had</sc>`, `T<sc>he</sc>`, `“A <sc>word</sc>`); chapters XXXI (`p0312`) and XXXII (`p0318`) begin mid-page; all other chapters begin on fresh unnumbered pages (`[[page ?]]`). Printer’s signatures (e.g. `10` on `p0223`) and running heads (`HENRY POWERS, BANKER.`) omitted.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-27 | Gemini Pro (`gemini-4-neon-high`) | 334 (`p0008`–`p0341`) | 334/334 direct Pro draft across 14 batches, 0 recitation blocks, `normalize.py` changed 123 files |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
