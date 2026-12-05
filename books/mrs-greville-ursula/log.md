# Mrs. Greville: The Story of a Woman’s Life — Ursula (1874)

IA: `mrsgrevillestory01ursu` (Vol. I, 326 leaves), `mrsgrevillestory02ursu` (Vol. II, 330 leaves), `mrsgrevillestory03ursu` (Vol. III, 340 leaves) — University of Illinois Urbana-Champaign, 500 ppi, 996 total scanned leaves (`blog_2021` #42).
Eligibility: re-checked 2026-12-05:
- Rule 1: complete 500 ppi UIUC scans on Internet Archive with `_jp2.zip` in all three volumes; all 25 contact sheets and 16 full-size leaves inspected with zero missing, duplicated, clipped, or obscured text pages.
- Rule 2: original novel written in English, published 1874 (London: Chapman and Hall, 193, Piccadilly, 3 vols.; pseudonymous author “Ursula, A Somewhile Sister of Mercy”, also listed as “Ursula” in *At the Circulating Library*).
- Rule 3: no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, A Celebration of Women Writers, Online Books Page, or Google Search.
- Rule 4: no real post-1914 trade or scholarly print edition; only 1874 Chapman and Hall and modern print-on-demand scan replicas (Forgotten Books, Clear Prints).
- Rule 5: published 1874 (< 1914); author assumed died more than 70 years ago.

## Status
Stage reached: Stage 5 complete (READY TO PUBLISH) | Next step: `@coordinator` to run `publish.py`, `carousel.py add mrs-greville-ursula --kind title`, update `notes/metrics.md`, `notes/sessions.md`, and `data/queue.json`, and push.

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
- Recitation filter during Stage 2 direct Pro drafting routed 934 of 942 leaves through `tools/ocr_fallback.py` (local `tesseract` + Gemini Pro JSONL corrections against the scan across 32 chunks); only 5 direct Pro pages (`p0007`, `p0082`, `p0133`, `p0283`, `p0284`) and 3 blank versos (`p0008`, `p1008`, `p2006`) did not use fallback. All 934 fallback pages were independently verified by Flash in Stage 3, are included in the blind Pro audit in Stage 5, and are noted in `book.json` `notes_on_text`.
- Magnified 4× crop of `p0138` folio confirmed worn `130` (broken middle bar on `3`), fixed from `120` to `[[page 130]]`.
- `keep_hyphens`: `["p0096", "p0132", "p0279"]` (`to-morrow`, `narrow-minded`, `to-day`).
- Unmistakable printer’s errors marked `[[corr]]` (10 on 9 pages): `p0080` (`aganst`→`against`), `p0089` (`for`→`“for`), `p0172` (`will a`→`will be a`), `p1013` (`usnally`→`usually`, `you,’`→`you,”`), `p1153` (`en`→`on`), `p1192` (`organ.”`→`organ.`), `p1208` (`recklesssly`→`recklessly`), `p1238` (`Pamela.”`→`Pamela.`), `p1318` (`devil,’`→`devil,”`); plus 1 `[[supplied]]` on `p2098` (`h[[supplied er]]`, uninked bottom-right corner).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1. Setup & scan check | 2026-12-05 | — | 996 scanned / 942 transcribed | 3 vols. UIUC 500 ppi cached in Drive; `images/cover.jpg` from Vol. I title page (`p0007`). |
| 2. Draft | 2026-12-05 | Gemini Pro (+ Tesseract fallback) | 942/942 | 5 direct Pro (`p0007`, `p0082`, `p0133`, `p0283`, `p0284`), 3 blanks (`p0008`, `p1008`, `p2006`), 934 OCR fallback (`chunk-01`–`chunk-32`). Fixed 12 skipped `.corr` patches -> 0 skipped; `check-draft` 942/942 complete; `normalize.py` clean. |
| 3. Second pass & judge | 2026-12-05 | Gemini Flash / Gemini Pro (judge) | 942/942 / 19 spots | `apply-verify`: 52 applied, 0 skipped (`markup: 33, punctuation: 11, words: 8`; 1 `[[cont]]` `p2119` verified on scan). All 18 unjudged markup/para/`[[cont]]` pages crop-checked: reverted 5 false italic edits (`p1011`, `p1079`, `p1087` comma, `p1299`, `p2140`). Blind Pro judge: 19 spots (`verified: 12, draft: 6, neither: 1`); all 19 crop-checked, overturned 3 (`p0165` ink blot, `p0267` ink speck, `p1011` `laughter`). |
| 4. Structure & preflight | 2026-12-05 | — | 942 | `worddiff.py` across all 3 vols (176,746 words) confirmed 0 dropped lines/sentences; spot-read all 3 title pages (fixed `p0007` 4 dots) and volume endings; crop-checked all `rare-forms`, `accents`, `quote-balance`, and `verse-joins` (fixed `p0107` broken-top `n` `now`, removed 2 stanza-boundary `[[cont]]` on `p2148`/`p2150`, marked 10 `[[corr]]`). |
| 5. Blind sampled audit & HTML preview | 2026-12-05 | Gemini Pro (audit) | 6 random pp (`p0154`, `p0221`, `p0285`, `p1169`, `p1241`, `p2183`, all fallback, across all 3 vols.) | `audit_sample.py --score`: `29/30` (`97%` recall: capital `2/2`, dropped word `5/6`, letter `6/6`, modernized `4/4`, punctuation `6/6`, real word `6/6`), `0` candidates / `0` real errors. Built full HTML preview in `/tmp/novels/mrs-greville-ursula/preview/site/books/mrs-greville-ursula/` and inspected `index.html`, `01.html`, `03.html`, `24.html`, `25.html`, `48.html`, `49.html`, `58.html`, `76.html` — all clean. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-05 | `preflight PASS: mrs-greville-ursula v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, folios 2, quote-balance 9, verse-joins 2, accents 12, rare-forms 12, serial-commas 3, missing-stop 7, catchwords 1 — tools@5efada38 2026-12-05` | 6 pp, 29/30 (97%), 0 real errors | First publication (3 vols. combined into 1 digital volume; 76 reading divisions, 78 total; 10 `[[corr]]`, 1 `[[supplied]]`, 0 `〓`). |
