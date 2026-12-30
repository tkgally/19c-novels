# Tom Pippin’s Wedding — Henry William Pullen (1871)

IA: `tompippinsweddin00pull` (University of California Libraries; 236 leaves, 400 ppi, `_jp2.zip`, `_scandata.xml`).
Eligibility: re-checked 2026-12-29: Complete UC scan ending cleanly at p. 223 (`THE END.`); original English novel by Henry William Pullen (1836–1903); no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Google Books; only POD scan replicas after 1914 (British Library Historical Print Editions, Classic Reprint, Hansebooks). Public domain.

## Status
Stage reached: preflight PASS | Next step: verifier review & publication

## Page map
- `p0000` deleted edge (hidden in IA scandata)
- `p0001` front cover (readable gilt title, UC barcode on left)
- `p0002` inside front cover (UCLA library bookplate)
- `p0003` digitization stamp (Microsoft / IA)
- `p0004` blank flyleaf
- `p0005` title page (*Tom Pippin’s Wedding. A Novel. By the Author of “The Fight at Dame Europa’s School.” Philadelphia: J. B. Lippincott & Co. 1871.*, with MS author name)
- `p0006` title verso (pencil shelfmark only; marked `[[blank]]`)
- `p0007` Contents (pp. 7–213, printed signature `(v)`)
- `p0008` blank verso (`[[blank]]`)
- `p0009`–`p0225` body, pp. 7–223 (Introductory Chapter + Chapters II–XIII; ends cleanly `THE END.`)
- `p0226`–`p0228` blank endpapers / due-date slip
- `p0229` inside back cover (barcode)
- `p0230` back cover
- `p0231`–`p0235` deleted edge, colour cards, white cards (hidden in IA scandata)

`hidden_leaves` (strictly `addToAccessFormats="false"` in `_scandata.xml`): `[0, 231, 232, 233, 234, 235]`.
Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`) and 11 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0009`, `p0041`, `p0085`, `p0125`, `p0169`, `p0200`, `p0225`) inspected 2026-12-29; problems: none. Continuous printed page sequence 7–223 with zero gaps, no torn corners, no clipped lines, no illustrations or ornaments.
Google Drive cache: folder `1BBsK04BCPQdSm5VIcONGCCmBBf7khcDr` (6 parts, 43.8 MB).
Cover image: `images/cover.jpg` cropped from full-colour `p0001` (green cloth with gilt title, 626×1000 px, 132 KB).

## Decisions
- Draft leaves: `5,7,9-225` (219 text pages), plus `p0006` and `p0008` as `[[blank]]` (221 total page files).
- 150 pages (`p0057`–`p0131`, `p0137`–`p0182`, `p0193`–`p0206`, `p0211`–`p0225`) hit the recitation filter during direct Pro drafting and were produced via `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + Gemini Pro JSONL corrections). Named in `notes_on_text`.
- Unjudged inline markup edits checked on scan: `p0133` `<i>you</i>` kept; `p0149` `<i>Tom</i>` restored (wrongly stripped by Flash).
- Judge report (`p0061`, `p0110`, `p0130`, `p0131`) checked on scan: `p0131` spurious `‘` before `Goggs minor` was a rising space / ink blot (magnified crop `spot_p0131b.jpg`), removed.
- Preflight observe checks verified on scan: `p0009` repeated drop-head title removed; `p0059` printed `enertain` marked `[[corr enertain|entertain]]`; `p0108` missing opening quote marked `[[corr I|“I]]`; `p0076` `[[cont]]` removed before new stanza; `p0175` `[[cont]]` kept (split 8-line stanza); `p0156` `satting` kept (dialect); `p0060` `tête-à-tête` kept; `p0191` `though He` kept.
- `worddiff.py` against `tompippinsweddin00pull_djvu.txt`: `djvu=62813 ours=61124 flagged=21` (all running heads, library bookplate, or due-date slip; zero dropped body lines/sentences).
- No interior illustrations or ornaments found in contact sheets.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-29 | Gemini Pro | 69 | 9 batches (`batch-01`–`09`); mixed direct + recitation blocks |
| Draft (fallback) | 2026-12-29 | Tesseract + Gemini Pro | 150 | 6 JSONL patch tasks (`task-01`–`06`), 0 missing |
| Second pass | 2026-12-29 | Gemini Flash | 221 | 12 corrections applied (3 words, 6 punct, 3 markup), 0 skipped |
| Blind judge | 2026-12-29 | Gemini Pro | 8 (9 spots) | `{'verified': 7, 'draft': 2}`; 5 report spots checked on scan |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: tom-pippins-wedding-pullen v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, verse-joins 1, accents 1, rare-forms 1, serial-commas 3, missing-stop 1 — tools@a7ec4d23a 2026-12-30` | — | Published v1 (373rd novel); `epubcheck` 0/0/0, LibreOffice ODT OK |
