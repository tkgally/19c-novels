# The Master-Word: A Story of the South To-day — Lily Hardy Hammond (1905)

IA: `masterwordstoryo00hamm` (The Library of Congress; 358 leaves; 300 ppi).
Eligibility: re-checked 2026-12-04: complete single-volume LOC scan (`_jp2.zip`), original English novel published February 1905 by The Macmillan Company (New York & London), no free digital reading edition elsewhere (PG, Standard Ebooks, Wikisource, Faded Page, DocSouth, Online Books Page, CWW), no post-1914 print edition, author Lily Hardy Hammond (1859–1925) died more than 70 years ago.

## Status
Stage reached: Published v1 (57th novel; `preflight PASS`, blind sampled audit 29/29 recall / 0 real errors, HTML preview verified) | Next step: None

## Page map
- `p0000`: colour card (hidden)
- `p0001`: plain dark cloth front cover (untitled)
- `p0002`–`p0003`: Library of Congress endpapers
- `p0004`–`p0006`: blank flyleaves
- `p0007`: title page (`THE MASTER-WORD / A Story of the South To-day / BY L. H. HAMMOND / New York / THE MACMILLAN COMPANY / LONDON: MACMILLAN & CO., LTD. / 1905 / All rights reserved`)
- `p0008`: copyright verso (`COPYRIGHT, 1905, BY THE MACMILLAN COMPANY. / Set up and electrotyped. Published February, 1905. / Norwood Press ...`)
- `p0009`: dedication (`To / MY BEST OF ALL THE SOUTH / My Father / AND / My Husband`)
- `p0010`: blank verso
- `p0011`: Author’s Note (printed p. `vii`, signed `NASHVILLE, TENN., 1905.`)
- `p0012`: blank verso
- `p0013`–`p0346`: novel text, Chapters I–XXIV, pp. 1–334 continuously:
  - Ch. I `p0013` (1) · Ch. II `p0028` (16) · Ch. III `p0038` (26) · Ch. IV `p0045` (33) · Ch. V `p0053` (41) · Ch. VI `p0066` (54) · Ch. VII `p0082` (70) · Ch. VIII `p0096` (84) · Ch. IX `p0109` (97) · Ch. X `p0129` (117) · Ch. XI `p0142` (130) · Ch. XII `p0159` (147) · Ch. XIII `p0170` (158) · Ch. XIV `p0182` (170) · Ch. XV `p0195` (183) · Ch. XVI `p0213` (201) · Ch. XVII `p0228` (216) · Ch. XVIII `p0248` (236) · Ch. XIX `p0263` (251) · Ch. XX `p0274` (262) · Ch. XXI `p0290` (278) · Ch. XXII `p0305` (293) · Ch. XXIII `p0322` (310) · Ch. XXIV `p0333` (321–334)
- `p0347`–`p0349`: three pages of Macmillan publisher’s advertisements (excluded from transcription)
- `p0350`–`p0353`: blank rear endpapers (`p0350` stamped `R 783`)
- `p0354`–`p0355`: Library of Congress rear endpapers
- `p0356`: plain cloth back cover
- `p0357`: colour card (hidden)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and 22 full-size leaves (`p0001`–`p0013`, `p0028`, `p0082`, `p0142`, `p0146`, `p0213`, `p0274`, `p0322`, `p0346`, `p0347`) inspected 2026-12-04; problems: none. Pagination runs continuously pp. 1–334 with no missing, duplicated, clipped, or obscured leaves, and no illustrations or ornaments.

## Decisions
- `images/cover.jpg` cropped from colour title page `p0007` (`579×1000`, longest side 1000 px) because the cloth cover `p0001` has no readable lettering; suggested carousel `--kind title`.
- Transcribe leaves `p0007`–`p0346` (340 leaves: 338 text leaves + 2 blank versos `p0010`, `p0012`; 79,989 reading words / 79,989 JSON words across 27 reading divisions: Title Page, Dedication, Note, and Chapters I–XXIV); omit colour cards, plain boards, Library of Congress endpapers, blank flyleaves, and the 3 pages of rear Macmillan advertisements (`p0347`–`p0349`).
- Omit the drop-head book title (`THE MASTER-WORD`) printed above Chapter I on `p0013` (p. 1), and omit bottom-left printer’s signatures (`B`–`Y`), Library of Congress stamps, and handwritten pencil marks (e.g. pencil quotation brackets on `p0153` and pencil strokes on `p0311`).
- Preserve Southern dialect, period racial terminology, and period American spellings (`to-day`, `to-morrow`, `preëminent`, `Œnone`, `Cæsar`, `auto-da-fé`) exactly as printed; never normalize or mark dialect with `[[corr]]`. Chapters II (`p0028`), X (`p0129`), and XX (`p0274`) are printed without opening small caps in the 1905 edition (verified on scans) and kept as printed.
- Set `"keep_hyphens": ["p0171", "p0242"]` in `book.json` to preserve printed hyphens across page breaks in `to-|morrow` (`p0170`→`p0171`) and `self-|sacrifice` (`p0241`→`p0242`).
- Recitation-filter fallback: direct Pro drafting hit the output filter from `p0015` onward; all 332 remaining pages (`p0015`–`p0346`) were drafted via `tools/ocr_fallback.py` (local Tesseract + Gemini Pro scan-verified JSONL patches across 6 waves: 1,624 patches applied, 0 skipped), verified letter-by-letter by Gemini Flash (`gemini-3.8-flash-tiered`), and audited (all 6 sampled audit pages were fallback pages). Documented in `book.json` `notes_on_text`.
- Unjudged Stage 3 Flash markup/`[[cont]]` edits checked visually on scans: restored genuine printed italics on `p0087` (`<i>Come along.</i>`) and `p0094` (`<i>make</i>`), restored genuine flush-left continuations `[[cont]]` on `p0108` and `p0309`, and kept Flash’s valid removal of spurious italics on `p0192` (`There!`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch & cache | 2026-12-04 | — | 358 leaves | 10 zip parts (73.7 MB) uploaded to Drive subfolder `1AfTQFO7WdKhTQR7JZTqrWL3CcFi5cTrb` (`master-word-hammond`) |
| Draft (direct) | 2026-12-04 | `gemini-4-neon-high` | `p0007`–`p0014` (8 pp.) | Direct visual transcription; `p0015` onward hit recitation filter |
| Draft (OCR fallback) | 2026-12-04 | Tesseract + `gemini-4-neon-high` | `p0015`–`p0346` (332 pp.) | 6 waves (`mw-fb1`–`mw-fb3`, `mw2-fb4`–`mw2-fb6`); 1,624 JSONL patches applied, 0 skipped; normalized |
| Second pass (verify) | 2026-12-04 | `gemini-3.8-flash-tiered` | `p0007`–`p0346` (340 pp.) | 5 waves (`mw3-v1`–`mw3-v5`, strict 5-page groups across 14 batches); 7 corrections applied, 0 skipped; all 5 unjudged markup/`[[cont]]` edits checked on scans (4 reverted, 1 kept) |
| Blind A/B judge | 2026-12-04 | `gemini-4-neon-high` (`mw3-judge`) | 2 spots on 2 pp. (`p0086`, `p0311`) | 2/2 draft (`have you and Bruce` on `p0086`; pencil strokes on `p0311`), both confirmed visually on scans |
| Stage 4 QA | 2026-12-04 | `gemini-4-neon-high` | 340 pp. | `worddiff.py` clean (0 body diffs across 82,590 tokens; only front LC stamps and rear Macmillan ads); full-book unusual-word sweep + all preflight `look` lists + front matter + chapter openings verified on scans; 0 printer’s errors found (`[[corr]]`: 0) |
| Blind sampled audit | 2026-12-04 | `gemini-4-neon-high` (`mw3-audit`) | 6 pp. (`p0125`, `p0128`, `p0156`, `p0204`, `p0256`, `p0305`) | All 6 audited leaves were OCR-fallback pages; **29/29 planted errors caught (100% recall)**, **0 real errors**, **0 fixed** |
| HTML preview & preflight | 2026-12-04 | — | 27 HTML files + EPUB + ODT | Preview built to `/tmp/novels/master-word-hammond/preview` (`index.html`, `01.html`–`04.html`, `14.html`, `27.html` inspected); `epubcheck` 0/0/0; LibreOffice ODT OK |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-04 | `preflight PASS: master-word-hammond v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, quote-balance 1, rare-forms 7, serial-commas 3, catchwords 1 — tools@1e7a3496 2026-12-04` | 6 pp., 29/29 (100%), 0 real errors, 0 fixed | 340 leaves (338 text + 2 blank versos), 79,989 reading words, 27 divisions, 332 fallback pp., 0 `[[corr]]`; ready for publication |
