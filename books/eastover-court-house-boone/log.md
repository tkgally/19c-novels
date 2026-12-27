# Eastover Court House — Henry Burnham Boone and Kenneth Brown (1901)

IA: `eastovercourthou00boon` (Boston Public Library; 500 ppi; 342 leaves).
Eligibility: re-checked 2026-12-26 (from `data/queue.json`): original English novel published in 1901 by Harper & Brothers, New York and London, 1 vol. Complete 500 ppi BPL scan (`_jp2.zip` present, only outer leaves 0 and 337 marked Delete, continuous printed pp. 1–317 plus unnumbered p. 318 ending `THE END`). Not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn OBP. No post-1914 print edition or free digital reading edition found. Published before 1914 (Rule 5 satisfied).

## Status
Stage reached: `preflight PASS` — ready for publish | Next step: `integrator` runs `publish.py` + `carousel.py`

## Page map
- `p0000` — blank/outer card (Delete)
- `p0001` — front cover (navy cloth, gilt title, inset Virginia courthouse illustration) — cropped to `images/cover.jpg` (652×1000)
- `p0002` — BPL bookplate (front paste-down)
- `p0003`–`p0004` — blank endpapers
- `p0005` — handwritten inscription / accession mark
- `p0006` — blank verso
- `p0007` — series note ("EASTOVER COURT HOUSE" is the first of twelve American novels…)
- `p0008` — blank verso
- `p0009` — title page (`EASTOVER COURT HOUSE / A Novel / By / Henry Burnham Boone / and / Kenneth Brown / [device: images/p0009-1.jpg] / New York and London / Harper & Brothers Publishers / 1901`)
- `p0010` — copyright page (`Copyright, 1901, by Harper & Brothers.`) with library pencil mark
- `p0011` — dedication (`Dedicated / TO / E. M. B.`)
- `p0012` — blank verso
- `p0013`–`p0329` — novel text, printed pp. 1–317 (Chapters I–XXVI; `p0013` has drop-head title and signature `A`, unnumbered p. 1)
- `p0330` — final text page, unnumbered p. 318, ends `THE END`
- `p0331` — publisher's advertisement (1 leaf: works by Ruth McEnery Stuart)
- `p0332`–`p0333` — blank endpapers
- `p0334` — barcode sticker
- `p0335` — blank
- `p0336` — back cover (plain)
- `p0337` — Delete / blank
- `p0338`–`p0341` — colour and white cards

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and 12 full-size leaves (`p0001`, `p0007`, `p0009`, `p0010`, `p0011`, `p0013`, `p0120`, `p0180`, `p0248`, `p0300`, `p0330`, `p0331`) checked 2026-12-26; problems: none. Very crisp 500 ppi BPL scan, continuous printed page numbers 1–317 (+ unnumbered 318), no gaps, duplicates, or clipped text.

## Decisions
- Cover image `images/cover.jpg` cropped from full-colour front cover `p0001` (gilt title clearly readable, illustrated inset). Recommended for cover carousel (`--kind cover`).
- Title-page publisher’s device cropped from `p0009` to `images/p0009-1.jpg` (302×324).
- Chapter openings use initial cap + small caps (e.g. `H<sc>UGH</sc> C<sc>ARRINGTON’S</sc>`).
- Bottom-of-page printer's signatures (e.g. `A` on `p0013`) and the drop-head title on `p0013` are omitted in transcription.
- Direct drafting hit recitation blocks on body text (`p0013`–`p0014` and `p0034`–`p0039`), so all 319 body/ad leaves (`p0013`–`p0331`) routed through `ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + 10 Pro JSONL correction chunks, 0 recitation blocks).
- All 4 Flash (`gemini-3.8-flash-tiered`) inline italic edits (`p0055`, `p0315`×2, `p0321`) were verified false on the scan and reverted.
- Four unmistakable printed errors marked `[[corr printed|corrected]]`: `p0055` (`it`→`it.`), `p0195` (`immolition`→`immolation`), `p0237` (`listen`→`listen.`), `p0281` (`somethng`→`something`).
- All 8 remaining `rare-forms` (`tol’ruble`, `a-pinchin’`, `sired`, `achin’`, `hones’`, `arguin’`, `ast`, `’dopted`) are intentional English/dialect spellings and left unmarked.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-26 | `gemini-helium-medium` (Pro) | 4 (`p0007`, `p0009`–`p0011`) | Front matter; `p0013`–`p0014` and `p0034`–`p0039` hit recitation filter |
| Draft (OCR fallback) | 2026-12-26 | Tesseract + `gemini-helium-medium` (Pro JSONL) | 319 (`p0013`–`p0331`) | Parallel `OMP_THREAD_LIMIT=1` Tesseract + 10 Pro chunks; 1 skipped patch fixed (`p0230`); 0 recitation blocks |
| Second pass verify | 2026-12-26 | `gemini-3.8-flash-tiered` (Flash) | 323 | 13 strict 5-page-group batches; 14 patches applied (7 punct, 7 markup), 0 skipped |
| Blind spot judge | 2026-12-27 | `gemini-helium-medium` (Pro) | 7 spots on 7 pages | `{'draft': 3, 'verified': 4}`; all 3 high-sure + 4 low/medium spots verified on scans |
| `worddiff.py` | 2026-12-27 | — | `p0007`–`p0331` | `djvu=66342 ours=64670 flagged=5` (0 dropped lines/sentences) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-27 | `preflight PASS: eastover-court-house-boone v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, accents 1, rare-forms 8, serial-commas 2 — tools@a6d420200 2026-12-27` | corpus audit | First publication (ready) |
