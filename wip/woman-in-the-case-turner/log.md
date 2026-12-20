# A Woman in the Case: A Story — Bessie A. Turner (1875)

IA: `womanincasestory00turn` (The Library of Congress; 304 leaves, 300 ppi).
Eligibility: Checked 2026-12-19 (`data/queue.json`): Rule 1: complete 300 ppi Library of Congress scan on IA with `_jp2.zip` (304 images, 0 `_scandata.xml` Deletes, continuous printed pp. 9–288 with 0 gaps, ending cleanly with Ch. XXXIX and “THE END.” on p. 288). Rule 2: original English novel published in 1875 (New York: G. W. Carleton & Co. / London: Low, Son & Co., MDCCCLXXV, 1 vol.; by Miss Bessie Turner / Bessie A. Turner). Rule 3: not in Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, Penn Online Books Page, A Celebration of Women Writers, Wright American Fiction HTML, or Google quoted-phrase search. Rule 4: Open Library and Google Search show only 1875–1876 Carleton/Belford editions, 1970/1982 Wright & CIHM microforms, and 2006 UMich POD scan replicas; no post-1914 trade or scholarly print edition found. Rule 5: published before 1914.

## Status
Stage reached: Stage 2a (draft complete: 17 direct Pro + 269 Tesseract/Pro fallback; verify batches prepared) | Next step: Flash second-pass proofreading (`verify/batches/batch-*.md`)

## Page map
- `p0000`: colour card (`hidden_leaves: [0]`)
- `p0001`: front cover (dark blind-stamped cloth with publisher monogram “CARLETON” only; no title)
- `p0002`: front pastedown with Library of Congress bookplate (`PZ3 .T8513 W Copy 2`)
- `p0003`–`p0009`: blank flyleaves/endpapers
- `p0010`: frontispiece (Albertype portrait of Bessie A. Turner with facsimile signature and credit “ALBERTYPE, E. BIERSTADT, NEW YORK.”)
- `p0011`: title page (“A WOMAN IN THE CASE. A Story, BY MISS BESSIE TURNER. … NEW YORK: G. W. Carleton & Co., Publishers. LONDON: LOW, SON & CO. MDCCCLXXV.”)
- `p0012`: copyright & printer imprint verso (`Copyright, 1875, by G. W. CARLETON & CO.` / `JOHN F. TROW & SON, PRINTERS AND STEREOTYPERS, 205-213 East 12th St., NEW YORK.`)
- `p0013`: Preface (signed `B. T.`, `NEW YORK, October, 1875.`)
- `p0014`: blank verso
- `p0015`–`p0016`: Contents (pp. [7]–8; Chapters I–XXXIX)
- `p0017`–`p0296`: main text, Chapters I–XXXIX, printed pp. 9–288 continuously (ending with “THE END.” on p. 288)
- `p0297`–`p0301`: blank endpapers (auto-numbered 289–293 in IA `_scandata.xml`, visually confirmed blank)
- `p0302`: rear cover (Library of Congress barcode)
- `p0303`: rear colour card (`hidden_leaves: [303]`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), `_scandata.xml` (0 Deletes, 0 page-number gaps), pixel-dimension and ink-extent scans across all 304 leaves, and 15 full-size leaves (`p0001`, `p0010`, `p0011`, `p0012`, `p0013`, `p0015`, `p0016`, `p0017`, `p0060`, `p0115`, `p0119`, `p0170`, `p0230`, `p0295`, `p0296`) checked 2026-12-20; problems: none.

## Decisions
- Front cover (`p0001`) carries only the publisher’s blind-stamped “CARLETON” monogram without the book title, so `images/cover.jpg` is cropped from the title page (`p0011`).
- Frontispiece portrait (`p0010`) cropped as `images/p0010-1.jpg`.
- Draft batches cover `p0010-p0013,p0015-p0296` (286 leaves), excluding colour cards, untitled covers, bookplate, and blank endpapers/versos.
- Direct Pro drafting hit systematic recitation blocks after 17 pages (`p0010`–`p0013`, `p0015`, `p0061`–`p0066`, `p0070`, `p0086`–`p0090`); the remaining 269 pages were drafted via `tools/ocr_fallback.py` (local Tesseract OCR + Pro JSONL corrections, 0 skipped patches after fixing 5 find-string mismatches) and recorded in `draft/fallback.json`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-20 | Gemini Pro | 17 | `p0010`–`p0013`, `p0015`, `p0061`–`p0066`, `p0070`, `p0086`–`p0090`; remaining pages hit recitation blocks |
| Draft (fallback) | 2026-12-20 | Tesseract + Gemini Pro | 269 | 7 parallel Pro JSONL correction tasks; 0 skipped patches after fixing 5 find-string mismatches; 286/286 complete; 5 files normalized |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
