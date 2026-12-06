# The Silver Cord — Shirley Brooks (1861)

IA: `silvercordstory01broo` (Vol. I, 374 leaves / 372 images), `silvercordstory02broo` (Vol. II, 360 leaves / 358 images), `silvercordstory03broo` (Vol. III, 380 leaves / 378 images) — University of Illinois Urbana-Champaign, 400 ppi, 1,114 prepared leaves total.

Eligibility: re-checked 2026-12-06:
- Rule 1: complete, crisp 400-ppi UIUC scans of all three volumes (`_jp2.zip` present on all three; Bradbury & Evans 1861; Vol. I–III title pages verified in order).
- Rule 2: English novel, published 1861 (`1700 <= year <= 1913`).
- Rule 3: no free complete digital reading edition found on Project Gutenberg, Standard Ebooks, Faded Page, or web search; English Wikisource’s *Once a Week* serialization hub (`The silver cord`, last edited 2026-07-08) remains marked `{{incomplete}}` with empty transclusion stubs for Parts 22–25+ (verified via MediaWiki API).
- Rule 4: no post-1914 reset/scholarly print edition found (only 1861–1862 Bradbury & Evans / Harper / Tauchnitz editions and POD scan reprints such as Forgotten Books, Kessinger, BoD).
- Rule 5: published before 1914 (Charles William Shirley Brooks, 1816–1874).

## Status
Stage reached: Stage 2 (Pro draft + p1042 fallback complete, normalized; 43 Flash verify batches ready) | Next step: Stage 3 (Flash second-pass verification).

## Page map
- **Volume I (`silvercordstory01broo`, offset 0, `p0000`–`p0373`):**
  - `p0000` Delete (hidden) · `p0001` marbled library front cover (untitled; call number `823 B791si 1861a v.1`) · `p0002`–`p0006` endpapers, UIUC bookplate, blank flyleaves
  - `p0007` Vol. I title page (*THE SILVER CORD: A Story. By Shirley Brooks… In Three Volumes. Vol. I. London: Bradbury & Evans, 11, Bouverie Street. 1861.*) · `p0008` imprint (`LONDON: BRADBURY AND EVANS, PRINTERS, WHITEFRIARS.`)
  - `p0009` Dedication (`TO HIS WIFE, This Book IS AFFECTIONATELY INSCRIBED, BY THE AUTHOR.`) · `p0010` blank verso
  - `p0011`–`p0014` Preface (pp. [v]–viii, signed `S. B.`, `THE TEMPLE, September 1st, 1861.`)
  - `p0015`–`p0362` Chapters I–XXIX (pp. [1]–348, continuous, ending `END OF VOL. I.` + printer’s colophon)
  - `p0363`–`p0368` blank flyleaves & marbled back cover · `p0369`–`p0373` Delete / Color Card / White Card (hidden)
- **Volume II (`silvercordstory02broo`, offset 1000, `p1000`–`p1359`):**
  - `p1000` Delete (hidden) · `p1001` marbled library front cover · `p1002`–`p1006` endpapers, UIUC bookplate, blank flyleaves
  - `p1007` Vol. II title page (`VOL. II.`) · `p1008` imprint (`LONDON: BRADBURY AND EVANS, PRINTERS, WHITEFRIARS,`)
  - `p1009`–`p1348` Chapters I–XXXIV (pp. [1]–340, continuous, ending `END OF VOL. II.` + printer’s colophon)
  - `p1349`–`p1354` blank flyleaves & marbled back cover · `p1355`–`p1359` Delete / Color Card / White Card (hidden)
- **Volume III (`silvercordstory03broo`, offset 2000, `p2000`–`p2379`):**
  - `p2000` Delete (hidden) · `p2001` marbled library front cover · `p2002`–`p2006` endpapers, UIUC bookplate, blank flyleaves
  - `p2007` Vol. III title page (`VOL. III.`) · `p2008` imprint
  - `p2009`–`p2367` Chapters I–XXXIV (pp. [1]–359, continuous, ending `THE END.` + printer’s colophon)
  - `p2368`–`p2374` blank flyleaves & marbled back cover · `p2375`–`p2379` Delete / Color Card / White Card (hidden)

Scan check: all 28 contact sheets (`sheet-01.jpg`–`sheet-28.jpg`), PIL pixel-extent/torn-corner scan across all 1,114 leaves, and 21 full-size leaves (`p0001`, `p0005`–`p0015`, `p0150`, `p0159`, `p0242`, `p0300`, `p0362`–`p0365`, `p1007`–`p1009`, `p1039`, `p1100`, `p1250`, `p1348`, `p2007`, `p2009`, `p2100`, `p2250`, `p2321`, `p2367`) inspected 2026-12-06; problems: none (zero missing, duplicated, torn, clipped, or obscured text leaves; continuous printed page numbers across all three volumes).

## Decisions
- Outer covers are untitled marbled library bindings with spine call numbers; `images/cover.jpg` is cropped from the full-colour Volume I title page (`p0007`, 523×1000 px, JPEG quality 75, visually verified).
- No plates, illustrations, or decorative head/tail ornaments (only plain typographic rules).
- Transcribed leaf range: `p0007-p0362,p1007-p1348,p2007-p2367` (1,059 leaves total: 356 in Vol. I, 342 in Vol. II, 361 in Vol. III), omitting untitled outer boards, endpapers, library bookplates, blank flyleaves, and colour/white cards.
- Chapter openings use a tall initial capital followed by true small capitals for the remainder of the first word (e.g. `“F<sc>our</sc>,”`, `A<sc>cting</sc>`, `T<sc>hat</sc>`, `A<sc>ventayle</sc>`).
- Running heads (`THE SILVER CORD.`, `PREFACE.`), drop-head titles (`THE SILVER CORD.` above `CHAPTER I.` on `p0015`, `p1009`, `p2009`), printer’s signatures (`VOL. I. B`, `B 2`, etc.), and handwritten pencil library call numbers (`p0009`, `p1009`, `p2009`) are omitted.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-06 | Gemini Pro | 1,058 / 1,059 | 43 batches (`batch-01`–`batch-43`); 1 recitation block (`p1042` in B16) |
| Fallback draft | 2026-12-06 | Tesseract + Gemini Pro | 1 (`p1042`) | `ocr_fallback.py` (5 JSONL patches, 0 skipped); `check-draft` 1,059/1,059 complete; `normalize.py` changed 177 files |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
