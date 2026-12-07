# The Heart of the Doctor: A Story of the Italian Quarter — Mabel G. Foster (1902)

IA: `heartofdoctorsto00fost` (Boston Public Library; 282 leaves, 500 ppi).
Eligibility: re-checked 2026-12-06 (queued): complete single-volume BPL scan on IA (`_jp2.zip`), 1902 English novel, no free digital reading edition elsewhere, no post-1914 non-POD print edition, published before 1914.

## Status
Stage reached: Stage 2 complete (265/265 draft pages complete & normalized: 42 direct Pro + 223 `ocr_fallback.py` Tesseract + Pro JSONL with 0 skipped patches; 11 Stage 3 verify batches prepared) | Next step: Stage 3 Flash verification (`verify`).

## Page map
- `p0000`: colour card (excluded)
- `p0001`: front cloth cover (`THE · HEART · OF · THE · DOCTOR` / `MABEL · G · FOSTER`, cropped as `images/cover.jpg`)
- `p0002`–`p0007`: blank endpapers / flyleaves (`p0003` BPL Archive Collection stamp) (excluded)
- `p0008`: frontispiece (`MARGARET IN THE NORTH END (Page 250)`, signed Sears Gallagher; cropped as `images/frontispiece.jpg`)
- `p0009`–`p0010`: tissue guard (excluded)
- `p0011`: title page (with Riverside Press device cropped as `images/title-device.jpg`)
- `p0012`: copyright verso (`COPYRIGHT, 1902, BY MABEL G. FOSTER` / `Published October, 1902`)
- `p0013`: Italian dedication (`AD UN BUON AMICO …`)
- `p0014`: blank verso
- `p0015`: `CONTENTS` (Chapters I–XXIV, pp. 1–247)
- `p0016`: blank verso
- `p0017`–`p0271`: novel text, pp. 1–255 (Chapters I–XXIV, continuous pagination, zero gaps)
- `p0272`: Riverside Press colophon
- `p0273`–`p0274`: blank leaves (excluded)
- `p0275`–`p0276`: publisher’s advertisements (`THE CLAYBORNES`, `ROBERT TOURNAY`)
- `p0277`–`p0279`: blank endpapers (`p0278` BPL barcode) (excluded)
- `p0280`: untitled back cover (excluded)
- `p0281`: colour card (excluded)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), 14 full-size leaves (`p0001`, `p0008`, `p0011`–`p0013`, `p0015`, `p0017`, `p0050`, `p0100`, `p0150`, `p0200`, `p0247`, `p0271`–`p0272`), and pixel-extent height scan across all 255 body pages checked 2026-12-07; problems: none (0 dimension outliers, 0 short-text outliers, 0 pagination gaps).

Drive cache: 6 zip parts (46.2 MB) uploaded to `19C Novels/heart-of-the-doctor-foster` (`1ZOQnSptMTiAJSRFS54W9mK-7ps9jdvL8`).

## Decisions
- `images/cover.jpg`: full front cloth cover (`p0001`, 650×1000) — title and author clearly readable.
- `images/frontispiece.jpg`: illustration (`p0008`, 638×1000, cropped inside frame excluding printed caption).
- `images/title-device.jpg`: Riverside Press device (`p0011`, 461×600, greyscale).
- Excluded non-content leaves (`p0000`–`p0007`, `p0009`–`p0010`, `p0273`–`p0274`, `p0277`–`p0281`); transcribing 265 leaves (`p0008`, `p0011`–`p0272`, `p0275`–`p0276`).
- Automated recitation filter triggered on 4 of 5 initial direct Pro batches (`p0017`–`p0018`, `p0060`–`p0061`, `p0090`–`p0095`, `p0115`–`p0119`); routed remaining 223 pages through `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + 9 Gemini Pro JSONL correction batches, 0 skipped patches).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-07 | Gemini Pro | 42 | `p0008`, `p0011`–`p0016`, `p0035`–`p0059`, `p0085`–`p0089`, `p0110`–`p0114` |
| Draft (fallback) | 2026-12-07 | Tesseract + Gemini Pro | 223 | `p0017`–`p0034`, `p0060`–`p0084`, `p0090`–`p0109`, `p0115`–`p0272`, `p0275`–`p0276`; 0 skipped patches; normalized (23 files changed) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
