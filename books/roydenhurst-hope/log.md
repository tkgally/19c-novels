# Roydenhurst: A Novel — Hester Hope (1878)

IA: `roydenhurstnovel01hope` (Vol. I, 282 leaves), `roydenhurstnovel02hope` (Vol. II, 306 leaves), `roydenhurstnovel03hope` (Vol. III, 310 leaves); University of Illinois Urbana-Champaign; 898 prepared leaves total.
Eligibility: checked 2026-12-23 in `data/queue.json` (original English 3-vol. novel, London: Remington and Co., 1878; complete 500 ppi UIUC `_jp2.zip` scans; no free digital reading edition elsewhere; no post-1914 print edition; pre-1914 Rule 5 satisfied).

## Status
Stage reached: Stage 4 complete (READY TO PUBLISH) | Next step: `publish.py`, `carousel.py`, `notes/metrics.md`, commit & push (`@coordinator`).

## Page map
- **Volume I (`roydenhurstnovel01hope`, offset 0, 282 leaves `p0000`–`p0281`):**
  - `p0000`–`p0005`: outer library cover, endpapers, UIUC bookplate (`823 H772r v.1`), blank flyleaves
  - `p0006`: publisher’s advertisement (“REMINGTONS’ NEW BOOKS, AT ALL LIBRARIES.”; JSON only)
  - `p0007`: Volume I title page (`ROYDENHURST: / A Novel. / BY / HESTER HOPE. / IN THREE VOLS. / VOL. I. / London: / REMINGTON AND CO., / 5, ARUNDEL STREET, STRAND, W.C. / 1878. / [All Rights Reserved.]`)
  - `p0008`: blank verso (`[[blank]]`)
  - `p0009`–`p0272`: body text, pp. [1]–264 (Chapters I–XXVIII; `p0272` ends with `END OF VOL. I.` and Remington colophon)
  - `p0273`–`p0281`: blank rear flyleaves, UIUC barcode, rear board, colour card, white card
- **Volume II (`roydenhurstnovel02hope`, offset 1000, 306 leaves `p1000`–`p1305`):**
  - `p1000`–`p1005`: outer library cover, endpapers, UIUC bookplate (`823 H772r v.2`), blank flyleaves
  - `p1006`: publisher’s advertisement (identical to Vol. I; JSON only)
  - `p1007`: Volume II title page (`VOL. II.`; JSON only)
  - `p1008`: blank verso (`[[blank]]`)
  - `p1009`–`p1294`: body text, pp. [1]–286 (Chapters I–XXVII; `p1294` ends with `END OF VOL. II.` and Remington colophon)
  - `p1295`–`p1305`: blank rear flyleaves, rear board, colour card, white card
- **Volume III (`roydenhurstnovel03hope`, offset 2000, 310 leaves `p2000`–`p2309`):**
  - `p2000`–`p2005`: outer library cover, endpapers, UIUC bookplate (`823 H772r v.3`), blank flyleaves
  - `p2006`: publisher’s advertisement (identical to Vol. I; JSON only)
  - `p2007`: Volume III title page (`VOL. III.`; JSON only)
  - `p2008`: blank verso (`[[blank]]`)
  - `p2009`–`p2299`: body text, pp. [1]–291 (Chapters I–XXIV; `p2299` ends with `THE END.` and Remington colophon)
  - `p2300`–`p2309`: blank rear flyleaves, UIUC barcode, rear board, colour card, white card

Scan check: all 23 contact sheets (`sheet-01.jpg`–`sheet-23.jpg`), 15 full-size leaves across all 3 volumes (`p0006`, `p0007`, `p0009`, `p0120`, `p0272`, `p1007`, `p1009`, `p1101`, `p1213`, `p1294`, `p2007`, `p2009`, `p2075`, `p2196`, `p2299`), and a pixel-extent/dimension scan across all 898 prepared leaves checked 2026-12-24. Volume order confirmed on title pages (Vol. I, II, III). Continuous pagination across all three volumes (pp. [1]–264, [1]–286, [1]–291). Zero missing, duplicated, clipped, torn, or illegible text leaves; pixel-extent scan flagged only the 3 white cards (`p0281`, `p1305`, `p2309`) and blank title-page verso `p2008`.

## Decisions
- Outer covers are plain dark library rebindings with no readable title; `images/cover.jpg` (600×1000 px) cropped from full-size colour Vol. I title page (`p0007`). No illustrations or decorative ornaments in any volume.
- Direct Pro drafting hit the recitation filter immediately on `batch-01` and `batch-02` (9 pages drafted directly: `p0006`, `p0007`, `p0009`, `p0010`, `p0011`, `p0032`, `p0034`, `p0036`, `p0038`); the remaining 838 leaves (`p0012`–`p0031`, `p0033`, `p0035`, `p0037`, `p0039`–`p0272`, `p1006`–`p1007`, `p1009`–`p1294`, `p2006`–`p2007`, `p2009`–`p2299`) were drafted via `tools/ocr_fallback.py` (Tesseract + Gemini Pro JSONL corrections, 0 skipped patches), then proofread by Gemini Flash and blind-judged by Gemini Pro.
- Added `[[blank]]` page files for the 3 blank title-page versos (`p0008`, `p1008`, `p2008`), giving 850 total page files.
- Added `"keep_hyphens": ["p0047"]` (`brother-in-law`).
- Verified all 4 `judge/report.txt` items, 1 unjudged `[[cont]]` (`p1236`), 11 unjudged inline-markup edits (`p0007`, `p1094`, `p1165`, `p1177`, `p1188`, `p1272`, `p2006`, `p2041`, `p2193`, `p2247`, `p2252`), and all `preflight.py` observe-list items on magnified scan crops:
  - Fixed 4 transcription errors: `p0012` (`bills. to` → `bills to`, dust speck), `p2006` (`<i>1796</i> and <i>1815</i>` → `1796 and 1815`, roman oldstyle numerals), `p2028` (`as-how` → `as how`, paper fiber), `p2225` (`you and 1, won’t we?` → `you and I, won’t we?`).
  - Marked 6 confirmed compositor typos with `[[corr]]`: `p0028` (`[[corr crack-|crack]]`), `p0075` (`[[corr solemu|solemn]]`), `p0257` (`[[corr bnt|but]]`), `p1111` (`[[corr conrast|contrast]]`), `p1225` (`[[corr existencc|existence]]`), `p2290` (`[[corr when|When]]`).
  - Confirmed `p0229` `pau` / `mau` (intentional affected speech), `p1259` `<i>tête-à-tête</i>`, `p0170`/`p1252` `Gov.`, `p2028` `Thos.`, and the 15 `quote-balance` items as printed in 1878.
- `worddiff.py` across all 3 volumes (`src-v1` `--prefix p0`, `src-v2` `--prefix p1`, `src-v3` `--prefix p2`) confirmed 0 dropped lines, sentences, or words (only running heads/signatures and Vol. II UIUC bookplate flagged).
- Visual HTML check: headless Chrome screenshots of `index.html`, `01.html` (Title Page), `03.html` (Vol. I Ch. I), and `65.html` (Vol. III Ch. VI) verified clean layout, cover, 3 IA links/viewers, small-cap openings, and typography.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, scan check, Drive cache) | 2026-12-24 | — | 898 leaves | 19 Drive parts (`15HSbUNEXjJt6PQztCsNnyadjwH1ZL6bn`); 847 draft leaves in 34 batches |
| Stage 2a (draft + OCR fallback) | 2026-12-24 | Gemini Pro + Tesseract | 847 | 9 Pro direct + 838 `ocr_fallback.py` (0 skipped patches) |
| Stage 2b (verify) | 2026-12-24 | Gemini Flash | 847 | 30 edits |
| Stage 3 (blind judge) | 2026-12-24 | Gemini Pro | 9 spots | 5 verified / 4 draft |
| Stage 4 (crops, worddiff, preflight, HTML check) | 2026-12-24 | — | 850 | 4 transcription fixes, 6 `[[corr]]`, 0 dropped words, epubcheck 0/0/0, ODT OK |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | `preflight PASS: roydenhurst-hope v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, folios 2, quote-balance 15, accents 1, rare-forms 2, serial-commas 2, lowercase-after-stop 4 — tools@92766ea86 2026-12-24` | pending periodic audit | First publication (3 vols. combined into 1 digital volume; 124,999 reading words). |
