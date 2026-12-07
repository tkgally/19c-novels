# The Heart of the Doctor: A Story of the Italian Quarter — Mabel G. Foster (1902)

IA: `heartofdoctorsto00fost` (Boston Public Library; 282 leaves, 500 ppi).
Eligibility: re-checked 2026-12-06 (queued): complete single-volume BPL scan on IA (`_jp2.zip`), 1902 English novel, no free digital reading edition elsewhere, no post-1914 non-POD print edition, published before 1914.

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS, `worddiff.py` 0 dropped lines, HTML verified) | Next step: ready for `@coordinator` to publish (`publish.py` + `carousel.py add`).

## Page map
- `p0000`: colour card (excluded)
- `p0001`: front cloth cover (`THE · HEART · OF · THE · DOCTOR` / `MABEL · G · FOSTER`, cropped as `images/cover.jpg`)
- `p0002`–`p0007`: blank endpapers / flyleaves (`p0003` BPL Archive Collection stamp) (excluded)
- `p0008`: frontispiece (`MARGARET IN THE NORTH END (Page 250)`, signed Sears Gallagher; cropped as `images/p0008-1.jpg`)
- `p0009`–`p0010`: tissue guard (`[[blank]]` page files for leaf continuity)
- `p0011`: title page (with Riverside Press device cropped as `images/p0011-1.jpg`)
- `p0012`: copyright verso (`COPYRIGHT, 1902, BY MABEL G. FOSTER` / `Published October, 1902`)
- `p0013`: Italian dedication (`AD UN BUON AMICO …`)
- `p0014`: blank verso
- `p0015`: `CONTENTS` (Chapters I–XXIV, pp. 1–247)
- `p0016`: blank verso
- `p0017`–`p0271`: novel text, pp. 1–255 (Chapters I–XXIV, continuous pagination, zero gaps)
- `p0272`: Riverside Press colophon
- `p0273`–`p0274`: blank leaves (`[[blank]]` page files for leaf continuity)
- `p0275`–`p0276`: publisher’s advertisements (`THE CLAYBORNES` with illustration `images/p0275-1.jpg`, `ROBERT TOURNAY`)
- `p0277`–`p0279`: blank endpapers (`p0278` BPL barcode) (excluded)
- `p0280`: untitled back cover (excluded)
- `p0281`: colour card (excluded)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), 14 full-size leaves (`p0001`, `p0008`, `p0011`–`p0013`, `p0015`, `p0017`, `p0050`, `p0100`, `p0150`, `p0200`, `p0247`, `p0271`–`p0272`), and pixel-extent height scan across all 255 body pages checked 2026-12-07; problems: none (0 dimension outliers, 0 short-text outliers, 0 pagination gaps).

Drive cache: 6 zip parts (46.2 MB) uploaded to `19C Novels/heart-of-the-doctor-foster` (`1ZOQnSptMTiAJSRFS54W9mK-7ps9jdvL8`).

## Decisions
- `images/cover.jpg`: full front cloth cover (`p0001`, 650×1000) — title and author clearly readable (carousel kind: `cover`).
- `images/p0008-1.jpg`: frontispiece (`p0008`, 638×1000, cropped inside frame excluding printed caption).
- `images/p0011-1.jpg`: Riverside Press title-page device (`p0011`, 461×600, greyscale ornament).
- `images/p0275-1.jpg`: advertisement illustration (`p0275`, 640×1000, greyscale, JSON-only advertisements division).
- Excluded non-content leaves (`p0000`–`p0007`, `p0277`–`p0281`); 269 page files (`p0008`–`p0276`, including 4 `[[blank]]` tissue/blank leaves `p0009`–`p0010`, `p0273`–`p0274`).
- Automated recitation filter triggered on 4 of 5 initial direct Pro batches (`p0017`–`p0018`, `p0060`–`p0061`, `p0090`–`p0095`, `p0115`–`p0119`); routed remaining 223 pages through `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + 9 Gemini Pro JSONL correction batches, 0 skipped patches), noted in `notes_on_text`.
- Scan-verified all 6 unjudged Flash markup/`[[cont]]` edits: kept Flash’s removals of spurious `<i>` on `p0080` (2× `La Signorina`), `p0099` (`know`), `p0202` (`Diavolo!`) and `[[cont]]` removal on `p0222`; restored italic `!` in `<i>me!</i>”` on `p0065`.
- Scan-verified all Stage 4 preflight observe items: added `"keep_hyphens": ["p0036"]` (`lady-managers`), marked stray printed opening quote on `p0098` as `[[corr “|]]`, fixed small-cap possessive `C<sc>elestia’s</sc>` on `p0187`, confirmed continuous stanzas across `p0188`–`p0189` and `p0213`–`p0214`, confirmed Italian `e`/`è` on `p0190`, and confirmed all 12 `rare-forms` dialect/foreign spellings (`orter`, `clare`, `landin’`, `prett’`, `pring`, `gentl’`, `’longside`, `quant’`, `steppin’`, `droopin’`, `’xcept`, `noticin’`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-07 | Gemini Pro | 42 | `p0008`, `p0011`–`p0016`, `p0035`–`p0059`, `p0085`–`p0089`, `p0110`–`p0114` |
| Draft (fallback) | 2026-12-07 | Tesseract + Gemini Pro | 223 | `p0017`–`p0034`, `p0060`–`p0084`, `p0090`–`p0109`, `p0115`–`p0272`, `p0275`–`p0276`; 0 skipped patches; normalized (23 files changed) |
| Verify (2nd pass) | 2026-12-07 | Gemini Flash | 265 | 11 batches via coordinator; 7 corrections applied (1 word, 6 markup), 0 skipped |
| Judge (blind A/B) | 2026-12-07 | Gemini Pro (fresh) | 1 | 1 spot on `p0012` (`draft` won, uniform-height copyright capitals confirmed on scan) |
| Preflight + worddiff | 2026-12-07 | `preflight.py` / `worddiff.py` | 269 | `worddiff.py`: 0 dropped lines/sentences (19 flagged = running heads/DjVu noise); `preflight.py`: PASS (0 to fix, 0 waived; EPUBCheck 0/0/0; ODT ok); HTML verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-07 | `preflight PASS: heart-of-the-doctor-foster v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, verse-joins 2, accents 1, rare-forms 12 — tools@05dd5495 2026-12-07` | — | Ready for publication (51,398 reading words; 26 reading divisions: Title Page, Dedication, Chapters I–XXIV; 1 `[[corr]]`) |
