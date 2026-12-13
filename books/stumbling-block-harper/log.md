# The Stumbling Block: A Novel — Henry H. Harper (1912)

IA: `stumblingblockno00harpiala` (University of California Libraries; 272 leaves, 400 ppi).
Eligibility: re-checked 2026-12-13 (see `data/queue.json`): original English novel published in 1912 (Boston: privately printed by the author in a limited edition, 1 vol., first ed.; Henry Howard Harper, 1871–1953). Complete 400 ppi UC Libraries scan (`_jp2.zip` present), no free digital reading edition elsewhere, no post-1914 print edition (POD scan replicas only), published before 1914.

## Status
Stage reached: Stage 4 `PASS` (ready for publication by `@coordinator`) | Next step: `tools/publish.py stumbling-block-harper` + `tools/carousel.py add stumbling-block-harper --kind title`.

## Page map
- `p0001`: front cover (dark cloth, no readable title)
- `p0002`: UC San Diego library bookplate
- `p0003`–`p0006`: blank endpapers/flyleaves
- `p0007`: half-title (“THE STUMBLING BLOCK”)
- `p0008`–`p0009`: blank
- `p0010`: etched frontispiece portrait of Jefferson D. Farnsworth (signed `W H W Bicknell del et sc`)
- `p0011`–`p0012`: translucent tissue guard carrying caption “JEFFERSON D. FARNSWORTH” facing `p0010`
- `p0013`: rubricated title page (“THE STUMBLING BLOCK / A NOVEL / BY / HENRY H. HARPER / THIS VOLUME IS PRINTED ONLY IN A LIMITED EDITION, FOR COMPLIMENTARY DISTRIBUTION BY THE AUTHOR / BOSTON—MDCDXII”)
- `p0014`: copyright verso (“Copyright, 1912 / By Henry H. Harper / All rights reserved”)
- `p0015`: Contents (Chapters I–XXIV)
- `p0016`: blank
- `p0017`–`p0263`: novel text, Chapters I–XXIV, pp. [7]–253 (247 pages, continuous, zero gaps or duplicates)
- `p0264`–`p0268`, `p0270`–`p0273`: blank endpapers, library pencil/barcode, back cover/boards (`p0269` absent from IA archive)

Scan check: all 7 contact sheets, pixel-extent height scan across all 272 leaves (only 3 dark back-board outliers `p0268`, `p0270`, `p0271`), and 12 full-size leaves (`p0010`–`p0015`, `p0017`, `p0075`, `p0135`, `p0195`, `p0240`, `p0263`) inspected 2026-12-13; problems: none.

## Decisions
- `images/cover.jpg`: full-colour rubricated title page (`p0013`) because the dark cloth front cover (`p0001`) has no readable title.
- `images/p0010-1.jpg`: full-colour etched frontispiece portrait (`p0010`), paired with the caption from the facing tissue guard (`p0012`).
- Title page date `MDCDXII` (printer’s Roman numeral for 1912) retained as printed and noted in `notes_on_text`.
- Non-text leaves (`p0001`–`p0006`, `p0008`–`p0009`, `p0011`–`p0012`, `p0016`, `p0264`–`p0273`) excluded from drafting; `p0010` (frontispiece) created directly as a plate page; `p0008`, `p0009`, `p0011`, `p0012`, `p0016` recorded as `[[blank]]` in `pages/`.
- Direct Pro drafting hit recitation blocks on narrative pages (`p0017`–`p0021`, `p0041`–`p0042`); routed all 240 remaining narrative pages (`p0017`–`p0068`, `p0076`–`p0263`) through `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + 9 Pro JSONL correction batches, 0 blocks, 0 skipped patches).
- Confirmed 4 unmistakable printer’s errors on scans and marked with `[[corr]]`: `p0066` `wordly`→`worldly`, `p0083` missing opening `“` before `The bag is gone`, `p0198` missing opening `“` before `Another thing`, `p0263` missing opening `“` before `You know <i>Constance</i>`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (scan & cache) | 2026-12-13 | — | 272 | Drive folder `1ll3OnvWvJHdsuoPa87W-YTial68KxpZz` (7 parts, 48.3 MB); `cover.jpg` + `p0010-1.jpg` verified |
| Stage 2 (draft + fallback) | 2026-12-13 | `gemini-4-neon-medium` + Tesseract fallback | 252 | 11 direct Pro (`p0007`, `p0013`–`p0015`, `p0069`–`p0075`), 1 plate (`p0010`), 240 OCR fallback (`p0017`–`p0068`, `p0076`–`p0263`); 252/252 complete, 0 folio mismatches |
| Stage 3 (verify + blind judge) | 2026-12-13 | `gemini-3.8-flash-tiered` + `gemini-4-neon-medium` judge | 252 | 114 Flash corr applied (0 skipped, 0 length outliers); 90 spots on 44 pages judged (`draft: 89, verified: 1`); all 24 unjudged Flash `[[cont]]`/italic edits checked on scans and reverted |
| Stage 4 (preflight + worddiff + HTML) | 2026-12-13 | — | 257 | `worddiff.py`: 57,556 words vs 58,672 `_djvu.txt`, 15 flagged (all 6-word running headers), 0 dropped lines; all `observe` items checked on scans (4 `[[corr]]` added, `liens` on `p0252` verified); rendered HTML (`index.html`, `01.html`, `02.html`) verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-13 | `preflight PASS: stumbling-block-harper v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, rare-forms 1, serial-commas 3, catchwords 1 — tools@1a301d44b 2026-12-13` | — | Ready for first publication (`epubcheck` 0/0/0, ODT OK) |
