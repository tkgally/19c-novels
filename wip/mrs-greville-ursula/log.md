# Mrs. Greville: The Story of a Woman’s Life — Ursula (1874)

IA: `mrsgrevillestory01ursu` (Vol. I, 326 leaves), `mrsgrevillestory02ursu` (Vol. II, 330 leaves), `mrsgrevillestory03ursu` (Vol. III, 340 leaves) — University of Illinois Urbana-Champaign, 500 ppi, 996 total scanned leaves (`blog_2021` #42).
Eligibility: re-checked 2026-12-05:
- Rule 1: complete 500 ppi UIUC scans on Internet Archive with `_jp2.zip` in all three volumes; all 25 contact sheets and 16 full-size leaves inspected with zero missing, duplicated, clipped, or obscured text pages.
- Rule 2: original novel written in English, published 1874 (London: Chapman and Hall, 193, Piccadilly, 3 vols.; pseudonymous author “Ursula, A Somewhile Sister of Mercy”, also listed as “Ursula” in *At the Circulating Library*).
- Rule 3: no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, A Celebration of Women Writers, Online Books Page, or Google Search.
- Rule 4: no real post-1914 trade or scholarly print edition; only 1874 Chapman and Hall and modern print-on-demand scan replicas (Forgotten Books, Clear Prints).
- Rule 5: published 1874 (< 1914); author assumed died more than 70 years ago.

## Status
Stage reached: Stage 2 complete (942/942 drafted & normalized) | Next step: Stage 3 independent Flash verification (38 batches prepared in `wip/mrs-greville-ursula/verify/batches/batch-01.md`–`batch-38.md`).

## Page map
- **Volume I (`mrsgrevillestory01ursu`, offset 0, 326 leaves `p0000`–`p0325`):**
  - `p0000` delete/blank · `p0001` marbled front board (untitled) · `p0002` inside front board with UIUC bookplate · `p0003`–`p0006` front flyleaves (handwritten owner signature “Mary Anna Hamilton” and ink verse; pencil “3 vols”)
  - `p0007` Vol. I title page (`VOL. I.`, `1874.`) · `p0008` blank verso
  - `p0009`–`p0313` text pp. [1]–305 (Chapters I–XXI; ends `END OF VOL. I.` and `BILLING, PRINTER, GUILDFORD, SURREY.`)
  - `p0314`–`p0319` blank endpapers · `p0320` back board (barcode) · `p0321`–`p0325` delete, colour cards, white cards
- **Volume II (`mrsgrevillestory02ursu`, offset 1000, 330 leaves `p1000`–`p1329`):**
  - `p1000` delete/blank · `p1001` marbled front board · `p1002` inside front board (UIUC bookplate) · `p1003`–`p1006` blank flyleaves & UIUC digitization leaf
  - `p1007` Vol. II title page (`VOL. II.`, `1874.`) · `p1008` blank verso
  - `p1009`–`p1318` text pp. [1]–310 (Chapters I–XXIII; ends `END OF VOL. II.` and `BILLING, PRINTER, GUILDFORD, SURREY.`)
  - `p1319`–`p1323` blank endpapers · `p1324` back board (barcode) · `p1325`–`p1329` delete, colour cards, white cards
- **Volume III (`mrsgrevillestory03ursu`, offset 2000, 340 leaves `p2000`–`p2339`):**
  - `p2000` delete/blank · `p2001` marbled front board · `p2002` inside front board (UIUC bookplate) · `p2003`–`p2004` blank flyleaves
  - `p2005` Vol. III title page (`VOL. III.`, `1874.`) · `p2006` blank verso
  - `p2007`–`p2327` text pp. [1]–321 (Chapters I–XXVIII; ends `THE END.` and `BILLING, PRINTER, GUILDFORD, SURREY.`)
  - `p2328`–`p2333` blank endpapers (light pencil notes on `p2333`) · `p2334` back board (barcode) · `p2335`–`p2339` delete, colour cards, white cards
- **Transcribed range (942 leaves):** `p0007-p0313,p1007-p1318,p2005-p2327`.
- **Illustrations / ornaments:** none. `images/cover.jpg` cropped from full-size colour Vol. I title page (`p0007`, 609×1000 px), visually verified. Carousel recommendation: `--kind title`.
- **Scan check:** all 25 contact sheets (`sheet-01.jpg`–`sheet-25.jpg`) and 16 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0008`, `p0009`, `p0010`, `p0050`, `p0100`, `p0150`, `p0200`, `p0250`, `p0313`, `p1007`, `p1009`, `p1080`, `p1160`, `p1240`, `p1318`, `p2005`, `p2007`, `p2327` — 22 full leaves total) checked 2026-12-05; problems: none.

## Decisions
- Outer boards are untitled marbled library bindings, so `images/cover.jpg` uses Volume I’s full-size colour title page (`p0007`).
- Drop-head running title `MRS. GREVILLE.` above `CHAPTER I.` on `p0009`, `p1009`, and `p2007` is omitted per repo convention; Volume I/II/III are grouped via `parts` in `book.json`.
- Chapter openings use a full capital followed by small capitals (`T<sc>he</sc>`, `I<sc>t</sc>`, `A<sc>s</sc>`).
- Volume II and III title pages (`p1007`, `p2005`) and their blank versos (`p1008`, `p2006`) are transcribed and marked `reading: false` in `divisions` so they remain in JSON only.
- Recitation filter during Stage 2 direct Pro drafting routed 934 of 942 leaves through `tools/ocr_fallback.py` (local `tesseract` + Gemini Pro JSONL corrections against the scan across 32 chunks); only 5 direct Pro pages (`p0007`, `p0082`, `p0133`, `p0283`, `p0284`) and 3 blank versos (`p0008`, `p1008`, `p2006`) did not use fallback. All 934 fallback pages will be independently verified by Flash in Stage 3 and included in the blind Pro audit in Stage 5, and noted in `book.json` `notes_on_text`.
- Note for Stage 4 folio check: `p0138` (between printed pp. 129 and 131) appears to print `120` as a misprinted folio on the scan; confirm on magnified crop during Stage 4.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1. Setup & scan check | 2026-12-05 | — | 996 scanned / 942 transcribed | 3 vols. UIUC 500 ppi cached in Drive; `images/cover.jpg` from Vol. I title page (`p0007`). |
| 2. Draft | 2026-12-05 | Gemini Pro (+ Tesseract fallback) | 942/942 | 5 direct Pro (`p0007`, `p0082`, `p0133`, `p0283`, `p0284`), 3 blanks (`p0008`, `p1008`, `p2006`), 934 OCR fallback (`chunk-01`–`chunk-32`). Fixed 12 skipped `.corr` patches (`p0038`, `p0060`, `p0138`, `p0252`, `p1025`, `p1184`, `p2016`, `p2149`, `p2175`, `p2251`, `p2255`, `p2259`) -> 0 skipped patches; `check-draft` 942/942 complete; `normalize.py` complete. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
