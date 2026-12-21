# The Baronet: A Novel — Julia Corner (1834)

IA: `baronetnovel00cornrich` (University of California Libraries; 354 leaves, numbered `0001`–`0350` and `0352`–`0355`, no `0000` or `0351`).
Eligibility: checked 2026-12-19 (original 1834 English novel by Miss Julia Corner, 1798–1875; complete 600 ppi scan with `_jp2.zip`; no free digital reading edition and no post-1914 print edition; author died >70 years ago).

## Status
Stage reached: Stage 5 preflight PASS (0 to fix, 0 waived; HTML verified; ready to publish) | Next step: `tools/publish.py baronet-corner`.

## Page map
- `p0001`: front cover (plain UC-NRLF library binding with barcode sticker; no title)
- `p0002`: front pastedown (University of California Berkeley Library bookplate)
- `p0003`–`p0004`: blank front endpapers (pencil shelfmark `7.2.9.` on `p0004`)
- `p0005`–`p0026`: bound-in Smith, Elder & Co. publisher’s catalogue (not transcribed)
- `p0027`: blank
- `p0028`–`p0029`: bound-in series prospectus (“A Year’s Entertainment. The Library of Original Romance”, Vols. I–IX; not transcribed)
- `p0030`: blank
- `p0031`: series title page (*The Library of Romance*, edited by Leitch Ritchie, Vol. X, *The Baronet*, London: Smith, Elder and Co., 65 Cornhill, 1834) — JSON only (`reading: false`)
- `p0032`: series title verso (`Printed by Stewart and Co., Old Bailey.`) — JSON only
- `p0033`: novel title page (*The Baronet. A Novel. By Miss Julia Corner.*, *Much Ado about Nothing* epigraph, London: Smith, Elder and Co., Cornhill, 1834) — `titlepage`; used for `images/cover.jpg`
- `p0034`: blank verso of title page
- `p0035`–`p0345`: novel text, printed pp. 1–311 (`leaf_num - 34 = printed_page`; p. 1 unnumbered; p. 183 on `p0217` misprinted as `139`)
  - Chapters I–XXXIX (39 chapters): Ch. I `p0035` (p. 1), Ch. II `p0044` (p. 10), Ch. III `p0056` (p. 22), Ch. IV `p0062` (p. 28), Ch. V `p0071` (p. 37), Ch. VI `p0084` (p. 50), Ch. VII `p0093` (p. 59), Ch. VIII `p0099` (p. 65), Ch. IX `p0105` (p. 71), Ch. X `p0112` (p. 78), Ch. XI `p0119` (p. 85), Ch. XII `p0124` (p. 90), Ch. XIII `p0132` (p. 98), Ch. XIV `p0141` (p. 107), Ch. XV `p0148` (p. 114), Ch. XVI `p0156` (p. 122), Ch. XVII `p0165` (p. 131), Ch. XVIII `p0171` (p. 137), Ch. XIX `p0180` (p. 146), Ch. XX `p0189` (p. 155), Ch. XXI `p0197` (p. 163), Ch. XXII `p0207` (p. 173), Ch. XXIII `p0212` (p. 178), Ch. XXIV `p0216` (p. 182), Ch. XXV `p0224` (p. 190), Ch. XXVI `p0233` (p. 199), Ch. XXVII `p0243` (p. 209), Ch. XXVIII `p0252` (p. 218), Ch. XXIX `p0259` (p. 225), Ch. XXX `p0272` (p. 238), Ch. XXXI `p0282` (p. 248), Ch. XXXII `p0290` (p. 256), Ch. XXXIII `p0297` (p. 263, misprinted as `CHAPTER XXXII.`), Ch. XXXIV `p0307` (p. 273), Ch. XXXV `p0315` (p. 281), Ch. XXXVI `p0324` (p. 290), Ch. XXXVII `p0331` (p. 297), Ch. XXXVIII `p0337` (p. 303), Ch. XXXIX `p0343` (p. 309)
  - Ends cleanly on `p0345` (p. 311): “and sincerely hope we part *friends.*”
- `p0346`: publisher’s advertisement for Volume XI (*The Siege of Vienna* by Madame Pichler) and printer’s colophon (`PRINTED BY STEWART AND CO., OLD BAILEY.`) — JSON only (`reading: false`)
- `p0347`–`p0350`, `p0352`–`p0355`: blank rear endpapers, pastedown (`YB 73006`), back cover, spine, and edges.

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), 14 full-size leaves (`p0031`–`p0033`, `p0035`, `p0060`, `p0105`, `p0150`, `p0190`, `p0234`, `p0247`, `p0290`, `p0297`, `p0345`–`p0346`), and a full-volume PIL pixel-extent height/width scan across all 354 leaves checked 2026-12-21; problems: none.

## Decisions
- Transcribed `p0031`–`p0346` (316 leaves: series title page through Volume XI ad/colophon), omitting the bound-in front publisher’s catalogue (`p0005`–`p0029`).
- Used the novel title page (`p0033`, colour crop 573×1000) for `images/cover.jpg` because the front cover (`p0001`) is a plain library rebinding with no title.
- Omitted drop-head title `THE BARONET.` above `# Chapter I.` on `p0035`, and removed stray `[[cont]]` at the top of a new verse stanza on `p0278`.
- Added `keep_hyphens: ["p0199"]` for `hope-|extinguishing` (all other 7 unconfirmed line-break hyphens are non-compound words: `promulgated`, `sympathize`, `noonday`, `obscurity`, `gallopade`, `Piccadilly`, `appreciated`).
- Marked 19 scan-verified 1834 printer’s errors with `[[corr printed|corrected]]`: 4 misspelled words (`p0054` `saprkling`, `p0179` `unkown`, `p0191` `unsuccesful`, `p0282` `afforde`), 1 wrong stop (`p0074` `nothing. while`), 1 misnumbered chapter (`p0297` `Chapter XXXII.` → `Chapter XXXIII.`), and 13 missing or stray quotation marks (`p0038`, `p0075`, `p0095`, `p0096`, `p0127`, `p0137`, `p0161`, `p0170`, `p0171`, `p0189`, `p0190`, `p0257`, `p0269`).
- Kept printed folio `139` on `p0217` (for p. 183), real word `aguish` on `p0128`, and 19th-century British spellings (`chace`, `encreasing`, `visiters`, `shew`, `bye and bye`, `despatch`).
- Fixed 6 transcription errors caught on magnified crops of judge/verify spots (`p0052` `Condemned`, `p0093` `disagreeable`, `p0096` `<i>Les deux Indes!</i>”`, `p0150` `off’ring`, `p0284` `<i>did say</i>`, `p0305` `window—or`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 | 2026-12-21 | book1 | p0001–p0355 (354 leaves) | Fetched IA, prepped pages & sheets, verified completeness, cached 13 parts to Drive (`1CEnlOWia8Rh5YXo4S2Z-axPUIeFrYlnB`), cropped `cover.jpg` from `p0033`, prepared 13 draft batches (`p0031`–`p0346`) |
| Stage 2 | 2026-12-21 | Gemini Pro | 316 (`p0031`–`p0346`) | 293 direct Pro + 23 OCR fallback (`p0163`–`p0180`, `p0301`–`p0305`, 0 skipped patches); normalized |
| Stage 3 | 2026-12-21 | Gemini Flash + Gemini Pro judge | 316 (`p0031`–`p0346`) | 17 Flash corrections applied (0 skipped); 9 spots judged by blind Pro (`verified: 6, draft: 2, neither: 1`); all 4 judge report spots + 6 unjudged inline `<i>` edits checked on crops |
| Stage 4–5 | 2026-12-21 | book1 | 316 (`p0031`–`p0346`) | All preflight observe items checked on crops; 19 `[[corr]]` marks added; `worddiff.py` 0 dropped lines/words across 76,821 reading words; HTML rendered and checked; `preflight.py` PASS (0 to fix, 0 waived) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: baronet-corner v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, folios 2, quote-balance 8, accents 2, rare-forms 1, serial-commas 1 — tools@5013c2f6d 2026-12-21` | — | Ready to publish |
