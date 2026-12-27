# That Girl from Texas: A Novel — Jeannette H. Walworth (1888)

IA: `thatgirlfromtexa00walw` (The Library of Congress; 274 leaves, 300 ppi).
Eligibility: re-checked 2026-12-27 (vetted 2026-12-26 in `data/queue.json`): original English novel published in 1888 by Belford, Clarke & Co. (Chicago, New York, and San Francisco; 1 vol., 256 pp.); complete 300 ppi Library of Congress scan with `_jp2.zip` and zero missing/damaged text leaves; no free digital reading edition elsewhere; no post-1914 print edition; pre-1914 publication satisfies Rule 5.

## Status
Stage reached: Stage 2 (Pro draft + ocr_fallback complete, 258/258 normalized) | Next step: Stage 3 (Flash verify + blind Pro judge)

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (plain library rebinding, no title)
- `p0002`–`p0006`: blank endpapers / flyleaves
- `p0007`: original illustrated front paper wrapper bound in, clipped along left edge (not usable as cover; skipped)
- `p0008`: verso of original front paper wrapper (“Books Most Read” publisher’s ad), clipped along right edge (skipped)
- `p0009`: half-title (“THAT / GIRL FROM TEXAS.”)
- `p0010`: blank
- `p0011`: title page (“THAT / GIRL FROM TEXAS / A Novel / BY / JEANNETTE H. WALWORTH … BELFORD, CLARKE & CO.”) — cropped for `images/cover.jpg` (recommended carousel `--kind title`)
- `p0012`: copyright verso (“COPYRIGHT, 1888, BY BELFORD, CLARKE & CO.”; printer imprint “E. B. SHELDON & Co., Electrotypers and Printers, New Haven, Conn.”)
- `p0013`: dedication (“TO MISS ESTELLE CLAYTON …”)
- `p0014`: blank
- `p0015`: contents (Chapters I–XXVI, pp. 9–254)
- `p0016`: blank
- `p0017`–`p0264`: novel text, continuous printed pages 9–256 (Chapters I–XXVI; ends “THE END.” on `p0264` / p. 256)
- `p0265`–`p0266`: back publisher’s advertisements (“BELFORD’S MAGAZINE”)
- `p0267`–`p0271`: blank endpapers / flyleaves
- `p0272`: back cover (plain library rebinding with barcode)
- `p0273`: colour card (`hidden_leaves`)

Transcription range: `p0009`–`p0266` (258 leaves: 3 blank interior versos `p0010`, `p0014`, `p0016`; 255 printed leaves).
Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), automated dimension/ink-extent scan across all 255 body leaves, and 15 full-size leaves (`p0007`, `p0008`, `p0009`, `p0011`, `p0012`, `p0013`, `p0015`, `p0017`, `p0060`, `p0110`, `p0160`, `p0210`, `p0264`, `p0265`, `p0266`) checked 2026-12-27; problems: none in book block (`p0009`–`p0266` crisp, complete, continuous folios 9–256, zero torn/missing/clipped text leaves; no interior illustrations or ornaments).

## Decisions
- Outer library cloth cover (`p0001`) has no title and bound-in paper wrapper (`p0007`) is clipped on the left edge, so Volume title page `p0011` is used for `images/cover.jpg` (recommended carousel `--kind title`).
- Clipped outer front wrapper (`p0007`–`p0008`) omitted from transcription; transcription begins at half-title `p0009` and runs through back advertisements `p0266` (`p0009`–`p0266`, 258 leaves).
- Author dates: Jeannette Ritchie Hadermann Walworth (1837–1918 per Library of Congress / IA authority; some biographical sources give Feb. 22, 1835).
- Recitation fallback: `p0264` hit an automated recitation filter on direct Pro drafting (`batch-11` fast-bailed before `p0265`–`p0266`); all 3 pages (`p0264`–`p0266`) were completed cleanly via `tools/ocr_fallback.py` (Tesseract + Gemini Pro JSONL corrections, 0 skipped patches).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-27 | Gemini Pro (`gemini-4-neon-high`) | 255 (`p0009`–`p0263`) | Direct Pro batches 1–11; 0 blocks on batches 1–10; `p0264` blocked in batch 11 |
| Draft fallback | 2026-12-27 | Tesseract + Gemini Pro (`gemini-4-neon-high`) | 3 (`p0264`–`p0266`) | `ocr_fallback.py` JSONL corrections, 0 skipped patches; `check-draft` 258/258; `normalize.py` changed 61 files |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
