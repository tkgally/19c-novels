# A Beautiful Rebel — Wilfred Campbell (1909)

IA: `beautifulrebelro00camp_0` (Thomas Fisher Rare Book Library, University of Toronto; 330 leaves).
Eligibility: re-checked 2026-12-16: complete 500 ppi University of Toronto scan on IA with `_jp2.zip` (330 images, printed pp. 5–317 continuous with 0 gaps, 0 Deletes, ending cleanly “THE END” on p. 317); original English historical romance published 1909 (Toronto: The Westminster Company Limited, copyright George H. Doran Company, 1 vol.; by William Wilfred Campbell, 1858–1918); no free digital reading edition elsewhere; no post-1914 trade or scholarly print edition; author died >70 years ago.

## Status
Stage reached: Stage 4 complete (preflight PASS, HTML verified) | Next step: Publish.

## Page map
- `p0000`: colour card (`hidden_leaves`: 0)
- `p0001`: front cover (cloth, stamped “A Beautiful Rebel / By / Wilfred Campbell” with cannon-and-laurel emblem)
- `p0002`: front pastedown with Ex Libris bookplate (Ernest J. Hathaway / Presented by Maud (Snet) Hathaway)
- `p0003`–`p0004`: blank front flyleaves
- `p0005`: half-title (“A BEAUTIFUL REBEL”)
- `p0006`: blank verso (University of Toronto / IA 2024 digitization stamp; `[[blank]]` placeholder)
- `p0007`: title page (“A Beautiful Rebel / A ROMANCE OF UPPER CANADA IN EIGHTEEN HUNDRED AND TWELVE / BY / WILFRED CAMPBELL / TORONTO / THE WESTMINSTER COMPANY / LIMITED”)
- `p0008`: copyright page (“Copyright 1909, by / GEORGE H. DORAN COMPANY”)
- `p0009`–`p0010`: Preface (pp. 5–6, dated Ottawa, Canada, Feb’y, 1909, signed Wilfred Campbell)
- `p0011`–`p0012`: Contents (pp. 7–8, Chapters I–XXXVI)
- `p0013`–`p0321`: body text, Chapters I–XXXVI (pp. 9–317, continuous with no gaps; ends “THE END” on p. 317)
- `p0322`–`p0327`: blank rear flyleaves / endpapers
- `p0328`: back cover (plain cloth)
- `p0329`: colour card (`hidden_leaves`: 329)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and 14 full-size leaves (`p0001`, `p0005`, `p0007`, `p0008`, `p0009`, `p0010`, `p0011`, `p0012`, `p0013`, `p0073`, `p0171`, `p0218`, `p0287`, `p0321`) visually inspected 2026-12-16, plus PIL ink bounding-box check across all 313 body leaves (`p0009`–`p0321`, median ink height 1524 px, median ink width 898 px; the 7 shorter pages `p0056`, `p0128`, `p0194`, `p0201`, `p0234`, `p0296`, `p0304` are all natural short chapter-ending pages; zero near-edge clips). Problems: none.

## Decisions
- Cover image: cropped from full-colour front cover (`p0001`) because the title, author, and cannon-and-laurel emblem are clearly readable. No interior illustrations or ornaments.
- Transcription range: `p0005`–`p0321` (`5,7-321` transcribed, plus `[[blank]]` placeholder `p0006.txt` for blank verso; 317 page files total).
- Fallback pages: 270 leaves (`p0012–p0030, p0036–p0080, p0084–p0105, p0111–p0130, p0141, p0143–p0205, p0207, p0209–p0255, p0262, p0266, p0268–p0305, p0310–p0321`) drafted via `ocr_fallback.py` (Tesseract + Gemini Pro visual corrections against scans), then independently proofread by Gemini Flash.
- `keep_hyphens: ["p0037"]` for `aide-de-camp` split across `p0036`–`p0037`.
- Stage 4 scan-crop fixes: `p0224` `“That knife!”` restored to roman (only `pistols!` is italic on scan); `p0316` `pówer` fixed to `power` (ink fleck between `p` and `o`, not an accent); `p0011` stray leader dot removed after `Oaks`.
- 8 unmistakable printer’s errors marked with `[[corr]]` after magnified scan verification: `p0186` `pulied`→`pulled`, `p0186` `bench`→`beach`, `p0197` `kilied`→`killed`, `p0210` `it`→`its`, `p0245` `face,’`→`face,`, `p0286` `If`→`“If`, `p0297` `shock,`→`shock.`, `p0321` `Come,”`→`“Come,”`.
- Remaining preflight observe items verified on scans as faithful to print: `p0144` drop-cap `HERE they are, uncle,”` (standard omitted opening quote before drop cap), `p0309` Monmouth letter closing `George Monmouth”`, and intentional dialect/illiterate spellings (`p0022` `edicated`, `p0029` `amens`, `p0120` `concernin’`, `p0248` `hiden`, `p0249` `subjec`).
- `worddiff.py` vs `_djvu.txt`: PASS — 0 dropped lines or words (all 19 flagged spans verified as running heads, OCR noise on front/rear leaves, or lines confirmed present verbatim in `pages/`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 | 2026-12-16 | — | 330 leaves fetched; 316 text leaves (`5,7-321`) queued in 13 draft batches | Clean 500 ppi scan; zero missing/clipped pages; Drive folder `1OKl79cJSxULX4ZXhD0pq5EbDvN-FMhXy` (11 parts, 80.0 MB); `cover.jpg` 650×1000 from `p0001` |
| Stage 2 | 2026-12-16 | Gemini Pro / `ocr_fallback.py` | 316 leaves (46 Pro direct + 270 `ocr_fallback.py`) | 0 skipped |
| Stage 3 | 2026-12-16 | Gemini Flash / Gemini Pro judge | 316 leaves | 28 Flash edits (0 skipped); 17 blind Pro judge spots on 16 pages |
| Stage 4 | 2026-12-16 | — | 317 leaves (`p0005`–`p0321`) | 8 `[[corr]]` marks, 2 transcription fixes, `worddiff.py` PASS, HTML verified, `preflight.py` PASS (0 to fix, 0 waived) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: beautiful-rebel-campbell v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 3, rare-forms 5 — tools@13d55686a 2026-12-16` | — | 80,370 reading words; 38 reading divisions (41 total); 8 `[[corr]]`; 0 waivers |
