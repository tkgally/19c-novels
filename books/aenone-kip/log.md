# Ænone: A Tale of Slave Life in Rome — Leonard Kip (1867; copyright 1866)

IA: `cu31924022162170` (Cornell University Library; 320 leaves, 300 ppi, `_jp2.zip`, `_scandata.xml`).
Note: IA catalogue and copyright verso list 1866; the printed title page (`p0008`) reads `SECOND EDITION.` and `1867.`.
Eligibility: re-checked 2026-12-30: complete readable Cornell scan, English original by Leonard Kip (1826–1906), pre-1914 public domain. No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, or Faded Page; only POD facsimile reprints (e.g. Hansebooks 2017).

## Status
Stage reached: preflight PASS | Next step: `@verifier` review and publication

## Page map
- `p0000` blank front cover/endpaper · `p0001` Cornell Benno Loewy bookplate · `p0002` library barcode label · `p0003` Cornell/IA notice · `p0004`–`p0005` blank
- `p0006` half-title (`ÆNONE.`) · `p0007` blank (`[[blank]]`)
- `p0008` title page (`ÆNONE: A TALE OF SLAVE LIFE IN ROME. / By LEONARD KIP. / SECOND EDITION. / NEW YORK: / PUBLISHED BY JOHN BRADBURN, / 107 Nassau Street. / 1867.`)
- `p0009` copyright verso (1866)
- `p0010` dedication (`AFFECTIONATELY INSCRIBED TO MY BROTHER.`) · `p0011` blank (`[[blank]]`)
- `p0012`–`p0313` text, printed pp. 7–308 (`p0012` Chapter I drop-head; `p0313` `THE END.`)
- `p0314`–`p0319` blank rear endpapers / cover
- Hidden leaves (`addToAccessFormats="false"`): none (`[]`)
- Drive cache: folder `1eCtuPDl6SCiCl5mni37U4RCy_3bERCCp` (11 parts uploaded).
- Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`) and 12 full-size leaves (`p0006`, `p0008`, `p0009`, `p0010`, `p0012`, `p0050`, `p0100`, `p0160`, `p0200`, `p0250`, `p0300`, `p0313`) inspected 2026-12-30. All 320 leaves are uniform 1129×1800 px. Problems: none.

## Decisions
- `cover.jpg` cropped from `p0008` (title page, 627×1000 px), because the outer cover (`p0000`) is blank.
- `year` set to `1867` (as printed on the second-edition title page), with copyright 1866 noted in `notes_on_text`.
- Repeated drop-head title (`ÆNONE:` / `A TALE OF SLAVE-LIFE IN ROME.`) omitted above `# Chapter I.` on `p0012`.
- Three pages (`p0230`–`p0232`) hit the recitation filter during Pro drafting and were routed through `tools/ocr_fallback.py` (Tesseract + Gemini Pro JSONL corrections).
- Printer’s errors marked with `[[corr]]` after scan-crop inspection: `p0018` (`pressing,,`→`pressing,`, `well-formed.`→`well-formed`), `p0142` (`himself.`→`himself.”`), `p0181` (`light?`→`light?”`), `p0200` (`host s`→`host’s`, `herself`→`herself.`), `p0203` (`queer.`→`queer`), `p0241` (`By`→`“By`, `“And`→`And`), `p0302` (`depart`→`depart.`).
- `p0312`: line-end hyphenated `two-fold` joined as `twofold` to match printed `twofold` on `p0300`.
- `p0222`: `better:` retained as printed per scan/judge check.
- `p0266`: printed quotation punctuation (`“We will stay here, then,” she said, and it may turn out for good, after all. ... complete.”`) retained as printed.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-30 | Gemini Pro | 303/306 | 13 batches; `p0230`–`p0232` recitation-blocked |
| Fallback | 2026-12-30 | Tesseract + Pro | 3/3 | `p0230`, `p0231`, `p0232` |
| Normalize | 2026-12-30 | tool | 306 | 138 files normalized (closed up spaces before `; ! ?`) |
| Verify | 2026-12-30 | Gemini Flash | 302/306 | 8 corrections applied (5 words, 3 punct), 0 skipped; `p0218`–`p0221` manually proofread word-for-word against scans (exact matches) |
| Judge | 2026-12-30 | Gemini Pro | 8 spots | 8 spots on 8 pages (`draft`: 7, `verified`: 1); 7 listed in `judge/report.txt`, checked on scans |
| Worddiff | 2026-12-30 | tool | 308 | `djvu=86622 ours=84819 flagged=7` (all 7 are OCR noise from bookplate/notice/headers; 0 dropped body lines) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: aenone-kip v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, quote-balance 1, serial-commas 1 — tools@b92e3b425 2026-12-30` | — | Published v1 (371st novel); `epubcheck` 0/0/0, LibreOffice ODT OK |
