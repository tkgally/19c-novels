# The Hundred Days — Max Pemberton (1905)

IA: `hundreddays00pemb` (Fisher - University of Toronto; 378 leaves, 350 ppi, `_jp2.zip` 175.7 MB).
Eligibility: re-checked 2026-12-30: English novel (1905), author died 1950 (pre-1914 assumed PD); no free digital reading edition (Project Gutenberg `pg_catalog.csv`, Standard Ebooks, Wikisource, Faded Page, quoted-phrase web search `"ridden to the capital with the Count of Foix"`); no post-1914 reset print edition (Open Library + web search).

## Status
Stage reached: Stage 4 complete (`preflight.py PASS`) | Next step: Publish (`tools/publish.py hundred-days-pemberton` by coordinator).

## Page map
- `p0000` — colour card (`hidden_leaves`: 0)
- `p0001` — front cover (blue cloth, gilt title *The Hundred Days*, red/black/silver stamped illustration; used for `images/cover.jpg`)
- `p0002` — inside front cover (Tabard Inn Library label)
- `p0003`–`p0004` — blank front flyleaves
- `p0005` — blank recto of frontispiece
- `p0006` — frontispiece plate (`images/p0006-1.jpg`): “‘I am a child of the army—how can I stay here?’” (*p. 301*)
- `p0007` — title page (*The Hundred Days*, by Max Pemberton, with eight illustrations by F. H. Townsend, Toronto: The Copp, Clark Co., Limited; London: Cassell and Company, Limited, MCMV. All Rights Reserved)
- `p0008` — IA digitization stamp (`[[blank]]`, verso of title page)
- `p0009`–`p0012` — Contents (Chapters I–XXXI)
- `p0013` — List of Illustrations (8 plates)
- `p0014` — blank verso (`[[blank]]`)
- `p0015`–`p0372` — printed pp. 1–344 (344 text pages + 7 two-leaf plate inserts = 358 leaves; exact match):
  - `p0015`–`p0068`: pp. 1–54 (Ch. I–IV)
  - `p0069`–`p0070`: `[[blank]]` + Plate 2 (`images/p0070-1.jpg`, to face p. 55)
  - `p0071`–`p0098`: pp. 55–82
  - `p0099`–`p0100`: Plate 3 (`images/p0099-1.jpg`, to face p. 82) + `[[blank]]`
  - `p0101`–`p0136`: pp. 83–118
  - `p0137`–`p0138`: Plate 4 (`images/p0137-1.jpg`, to face p. 118) + `[[blank]]`
  - `p0139`–`p0218`: pp. 119–198
  - `p0219`–`p0220`: `[[blank]]` + Plate 5 (`images/p0220-1.jpg`, to face p. 199)
  - `p0221`–`p0292`: pp. 199–270
  - `p0293`–`p0294`: Plate 6 (`images/p0293-1.jpg`, to face p. 270) + `[[blank]]`
  - `p0295`–`p0296`: pp. 271–272
  - `p0297`–`p0298`: `[[blank]]` + Plate 7 (`images/p0298-1.jpg`, to face p. 273)
  - `p0299`–`p0334`: pp. 273–308
  - `p0335`–`p0336`: Plate 8 (`images/p0335-1.jpg`, to face p. 308) + `[[blank]]`
  - `p0337`–`p0372`: pp. 309–344 (ends with `THE END.` and Cassell printer's colophon on p. 344)
- `p0373`–`p0374` — blank rear flyleaves
- `p0375` — inside back cover (Thomas Fisher Rare Book Library bookplate)
- `p0376` — back cover
- `p0377` — colour card (`hidden_leaves`: 377)

Scan check: all 10 contact sheets and full-size sample leaves (`p0001`, `p0005`, `p0007`, `p0013`, `p0015`, `p0050`, `p0120`, `p0190`, `p0260`, `p0320`, `p0372`) checked 2026-12-30; problems: none. Sharp, complete, unclipped scan; all 344 printed pages and all 8 inserted plates present.

## Decisions
- `images/cover.jpg`: used the original blue cloth cover (`p0001`), which has a crisp gilt title and stamped illustration.
- All 8 full-page plates by F. H. Townsend extracted at full colour source and cropped in greyscale (`--gray --max 1000`) as `images/pNNNN-1.jpg`; all 8 visually verified.
- `book.json`: `frontispiece` set to `"p0006-1"`; `source.hidden_leaves` strictly `[0, 377]`.
- Because `batch-02` hit consecutive recitation blocks during direct Pro drafting, 342 text leaves (`p0017`–`p0068`, `p0071`–`p0098`, `p0101`–`p0136`, `p0139`–`p0218`, `p0221`–`p0292`, `p0295`–`p0296`, `p0299`–`p0334`, `p0337`–`p0372`) were drafted via local Tesseract OCR (`--psm 6 -l eng`) + Gemini Pro JSONL corrections against the scans (`notes_on_text` records the exact ranges).
- Spot checks verified on scans:
  - `p0028`: `busby` (military fur hat; confirmed).
  - `p0151`: `[[corr ’|”]]` (printer set single closing quote after `wood,`).
  - `p0153`: `[[corr ‘|“]]` (printer set single opening quote before `your captain`).
  - `p0194` (`Impossible!”`) and `p0215` (`nothing more than curiosity?”`): roman (Flash correct).
  - `p0214`: `Châlet` circumflex confirmed.
  - `p0270`: `[[corr trutk|truth]]` (damaged/broken `h` reading as `trutk`).
  - `p0314` (`So quietly`) and `p0353` (`No news`): printed without small caps on `o` (kept as printed).
  - `p0358`/`p0359`: printer's unclosed quote before `“Better turn back, Colonel,”` kept as printed.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch & prep | 2026-12-30 | — | 378 | IA `_jp2.zip` fetched; 378 greyscale working leaves (82.3 MB) uploaded to Drive in 11 zip parts (`1-qp0IqE31M67gdlROPZqN5dFvb2LeVM6`). |
| Draft (direct + plates) | 2026-12-30 | Gemini Pro | 16 | 9 direct Pro (`p0006`, `p0007`, `p0009`–`p0013`, `p0015`, `p0016`) + 7 interior plate markup files (`p0070`, `p0099`, `p0137`, `p0220`, `p0293`, `p0298`, `p0335`). |
| Draft (OCR fallback) | 2026-12-30 | Tesseract + Gemini Pro | 342 | 18 batches (`batch-01`–`batch-18`), 342/342 applied, 0 skipped patches; `check-draft`: 358/358 complete. |
| Second pass verify | 2026-12-30 | Gemini Flash | 358 | 15 batches (`batch-01`–`batch-15`), 12 corrections applied, 0 skipped, 0 length outliers. |
| Blind judge | 2026-12-30 | Gemini Pro | 2 | 2 spots on 2 pages (`p0214`, `p0270`): `{'verified': 2}`. |
| Worddiff | 2026-12-30 | — | 358 | `djvu=80560`, `ours=78838`, `flagged=20` (all OCR noise/plates/running heads/stamps; 0 dropped lines). |
| Preflight | 2026-12-31 | — | 367 | `PASS` (`0 to fix, 0 waived`; `epubcheck` 0/0/0; LibreOffice ODT `ok`). |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: hundred-days-pemberton v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, quote-balance 1, contents 1, accents 5, rare-forms 1, serial-commas 4 — tools@12b8a193f 2026-12-31` | — | Ready for publication. |
