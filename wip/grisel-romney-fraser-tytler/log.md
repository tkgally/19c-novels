# Grisel Romney — M. E. Fraser-Tytler (1880)

IA: `griselromneynove01fras` (Vol. I, 246 scans), `griselromneynove02fras` (Vol. II, 240 scans) — University of Illinois Urbana-Champaign, 500 ppi (486 total leaves in `_jp2.zip` / `_scandata.xml`).
Eligibility: re-checked 2026-12-12 via web search and `data/queue.json`: original English novel first published in 1880 (London: Marcus Ward & Co., 2 vols.) by Mary Elizabeth Fraser-Tytler (1851–1934). No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, A Celebration of Women Writers, VWWP, or Online Books Page; only POD scan replicas (Nabu Press 2010, Forgotten Books 2016, Hansebooks 2017, Kessinger, Legare Street/Hassell Street 2023) and no post-1914 trade or scholarly print edition. Published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 2 complete (455/455 drafted & normalized; 19 Flash verify batches prepared) | Next step: Stage 3 Gemini Flash second-pass verification (`wip/grisel-romney-fraser-tytler/verify/batches/`).

## Page map
- **Vol. I (`p0000`–`p0245`, 246 leaves; printed pp. [7]–232, Chapters I–XVIII):**
  - `p0000` Delete (`addToAccessFormats=false`) · `p0001` front cover (dark green cloth, gilt `GRISEL ROMNEY.`, blind `By M. E. FRASER-TYTLER.`, used for `images/cover.jpg`) · `p0002` UIUC bookplate pastedown · `p0003`–`p0004` blank endpapers
  - `p0005` half-title (`GRISEL ROMNEY`) · `p0006` blank verso · `p0007` title page (`Vol. I.`, with Marcus Ward publisher emblem `images/p0007-1.jpg`) · `p0008` blank verso (IA digitization stamp only) · `p0009` `CONTENTS.` (Chaps. I–XVIII, pp. 7–222) · `p0010` blank verso
  - `p0011`–`p0236` body pp. [7]–232 (Chaps. I–XVIII; `p0011` opens with ornate headpiece `images/p0011-1.jpg` and drop-head `GRISEL ROMNEY.`; `p0236` ends with `Marcus Ward & Co., Printers, Royal Ulster Works, Belfast.`)
  - `p0237`–`p0239` blank rear flyleaves/endpapers · `p0240` rear board (UIUC barcode) · `p0241`–`p0245` Delete, Color Cards, White Cards (`addToAccessFormats=false`)
  - `hidden_leaves`: `[0, 241, 242, 243, 244, 245]`
- **Vol. II (`p1000`–`p1239`, 240 leaves; printed pp. [7]–223, Chapters I–XVI):**
  - `p1000` Delete (`addToAccessFormats=false`) · `p1001` front cover · `p1002` UIUC bookplate pastedown · `p1003`–`p1004` blank endpapers
  - `p1005` half-title (`GRISEL ROMNEY`) · `p1006` blank verso (IA digitization stamp only) · `p1007` title page (`Vol. II.`) · `p1008` blank verso · `p1009` `CONTENTS.` (Chaps. I–XVI, pp. 7–218) · `p1010` blank verso
  - `p1011`–`p1199` body pp. [7]–195 (`p1011` opens with ornate headpiece `images/p1011-1.jpg` and drop-head `GRISEL ROMNEY.`)
  - `p1200`–`p1201` Delete (`addToAccessFormats=false`, motion-blurred mid-page-turn shutter snap of pp. 194–195; excluded)
  - `p1202`–`p1229` body pp. 196–223 (verified continuous on full-size scans from `p1199` "...it alone was" to `p1202` "spared; she pleaded to herself..."; `p1229` ends with rose-sprig tailpiece `images/p1229-1.jpg` and printer colophon)
  - `p1230`–`p1233` blank rear flyleaves/endpapers · `p1234` rear board (UIUC barcode) · `p1235`–`p1239` Delete, Color Cards, White Cards (`addToAccessFormats=false`)
  - `hidden_leaves`: `[0, 200, 201, 235, 236, 237, 238, 239]`
- **Active drafting range:** `p0005-p0236,p1005-p1199,p1202-p1229` — **455 leaves** (232 Vol. I + 223 Vol. II, including 6 blank versos `p0006`, `p0008`, `p0010`, `p1006`, `p1008`, `p1010`).
- **Scan check:** all 13 contact sheets (`sheet-01.jpg`–`sheet-13.jpg`), 18+ full-size leaves (`p0001`, `p0005`–`p0011`, `p0060`, `p0150`, `p0236`–`p0237`, `p1007`, `p1009`, `p1011`, `p1055`, `p1140`, `p1199`–`p1202`, `p1229`), full pixel-extent height scan across all 445 body leaves (0 short/torn non-chapter-end pages), and all 34 chapter-opening folios verified against both printed Contents pages on 2026-12-12. Problems: none (aside from the benign excluded Vol. II `Delete` retake pair `p1200`–`p1201`).
- **Drive cache:** uploaded 10 parts (77.3 MB, all 486 prepared leaves + `leaves.json`) to subfolder `grisel-romney-fraser-tytler` (`1XuchrrsOF8vr46BTLNIpYOyiJ6Mri3s0`).

## Decisions
- Front cloth board of Volume I (`p0001`, dark green cloth with clearly readable gold-gilt `GRISEL ROMNEY.`) cropped as `images/cover.jpg` (631×1000, 57 KB).
- Extracted four distinctive ornaments (`--gray --max 600`): Marcus Ward & Co. title-page emblem (`images/p0007-1.jpg`), Volume I Chapter I headpiece (`images/p0011-1.jpg`), Volume II Chapter I headpiece (`images/p1011-1.jpg`), and final rose-sprig tailpiece on Volume II p. 223 (`images/p1229-1.jpg`); all 5 images verified visually with `view_file` and pass `crop_image.within_limits`. Repeating smaller printer’s stock chapter headpieces/tailpieces and Volume II’s duplicate title-page emblem are omitted.
- Chapter openings use an ornamental drop cap followed by full capitals (e.g., `OVER`, `THE`, `IT`); keep full capitals per `notes/lessons.md`.
- Drop-head running title `GRISEL ROMNEY.` above `CHAPTER I.` on `p0011` and `p1011` omitted so Volume I’s title page and the Volume part headings open cleanly.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (Fetch/Check/Cache) | 2026-12-12 | — | 486 (455 active) | 13/13 contact sheets + pixel-extent + retake continuity verified; 10 Drive parts uploaded (`1XuchrrsOF8vr46BTLNIpYOyiJ6Mri3s0`); 5 crops verified; draft batches prepared |
| Draft | 2026-12-12 | Gemini Pro (+ `ocr_fallback.py`) | 455 | 28 direct + 427 via `ocr_fallback.py` (0 skipped patches); `check-draft` 455/455 complete; normalized (17 files updated); 0 bad headers, exact 4 `[[image:]]` tags |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
