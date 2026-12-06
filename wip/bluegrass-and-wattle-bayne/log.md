# Bluegrass and Wattle; or, The Man from Australia — Mary Addams Bayne (1909)

IA: `bluegrasswattleo00bayn` (The Library of Congress; 338 leaves, 300 ppi).
Eligibility: re-checked 2026-12-06: Rule 1: complete single-volume Library of Congress scan on IA (`_jp2.zip`; 338 leaves; The Standard Publishing Company, Cincinnati, O., 1909; illustrated by O. A. Stemler); continuous pagination pp. 1–305 ending cleanly with “THE END.” on p. 305, all 4 plates present, 0 missing/torn/clipped pages. Rule 2: original English novel, published 1909 (`1700 <= 1909 <= 1913`). Rule 3: no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, CWW, or web search. Rule 4: no post-1914 non-POD print edition found. Rule 5: published 1909 (< 1914).

## Status
Stage reached: Stage 2 (Pro draft + Tesseract/Pro fallback complete & normalized; 13 Flash verify batches prepared) | Next step: Gemini Flash second-pass verify (`batch-01.md`–`batch-13.md`).

## Page map
- `p0000` colour card (hidden, `addToAccessFormats: false`)
- `p0001` front cover (`BLUEGRASS AND WATTLE / MARY ADDAMS BAYNE` — clearly readable; used for `images/cover.jpg`)
- `p0002` front pastedown (Library of Congress bookplate)
- `p0003`–`p0007` blank front flyleaves (5 leaves)
- `p0008` frontispiece (O. A. Stemler, landscape rotated 90° CCW; caption: “Let this sunshine, this tender bloom of field and woods, plead for me.”)
- `p0009` title page (with printer’s star ornament above LC perforation)
- `p0010` copyright page (`COPYRIGHT, 1909, BY THE STANDARD PUBLISHING CO., CINCINNATI, O.`)
- `p0011` Dedication (to James C. Bayne, with `MAB` monogram ornament)
- `p0012`–`p0013` Contents (Chapters I–XXXVI, pp. 1–299)
- `p0014` List of Illustrations (4 plates)
- `p0015` Epigraph (Hjalmar Hjorth Boyesen, with grass/wattle tuft ornament) · `p0016` blank
- `p0017` Explanation of the Title · `p0018` blank
- `p0019`–`p0132` Chapters I–XV (pp. 1–114); `p0065` (p. 47) has inline musical notation; `p0048` (p. 30) has boxed hotel signboard with manicule
- `p0133` Plate 2 facing p. 114 (O. A. Stemler, landscape rotated 90° CW; caption: “Yes, suh, dat wuz de way ob it.”) · `p0134` blank verso
- `p0135`–`p0230` Chapters XV–XXIV (pp. 115–210); `p0193` (p. 173) has inline cancelled-letter love-oracle graphic
- `p0231` Plate 3 facing p. 210 (O. A. Stemler, landscape rotated 90° CW; caption: “Not so!” thundered Peter Henson.) · `p0232` blank verso
- `p0233`–`p0298` Chapters XXIV–XXXII (pp. 211–276)
- `p0299` Plate 4 facing p. 276 (O. A. Stemler, upright; caption: “I have told you that I love you. Do you know what that means?”) · `p0300` blank verso
- `p0301`–`p0329` Chapters XXXII–XXXVI (pp. 277–305, ends with `THE END.`); `p0323` (p. 299) has boxed flour-mill signboard
- `p0330`–`p0335` blank rear flyleaves & pastedown (LC date stamps `NOV 5 1909` on `p0334`–`p0335`)
- `p0336` rear cover (plain with LC barcode sticker)
- `p0337` rear colour card (hidden, `addToAccessFormats: false`)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), automated PIL bounding-box/ink-extent scan across all 338 leaves, and 18 full-size leaves (`p0001`, `p0008`–`p0015`, `p0017`, `p0019`, `p0048`, `p0065`, `p0100`, `p0133`, `p0193`, `p0231`, `p0260`, `p0299`, `p0323`, `p0329`) checked 2026-12-06; problems: none.

## Decisions
- Omitting colour cards, covers, pastedowns, and blank outer flyleaves from transcription; drafting `p0008`–`p0329` (322 leaves).
- Rotating landscape plates `p0008` (+90° CW) and `p0133`, `p0231` (-90° CCW) so all four O. A. Stemler illustrations display upright in reading editions.
- Cropping inline musical notation (`p0065-1`), inline cancelled-letter love-oracle graphic (`p0193-1`), and front-matter ornaments (`p0009-1`, `p0011-1`, `p0015-1`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-06 | Gemini Pro | 26 (`p0008`–`p0025`, `p0027`–`p0029`, `p0033`–`p0037`) | Direct visual drafting; recitation filter hit on `p0026`, `p0030`–`p0032`, `p0038`+ |
| Draft (fallback) | 2026-12-06 | Tesseract + Gemini Pro | 293 (+ 3 confirmed blank versos `p0134`, `p0232`, `p0300`) | 6 Pro JSONL correction chunks (`ocr_fallback.py`), 0 skipped patches; 322/322 complete & normalized |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
