# Miss Brooks: A Story — Eliza Orne White (1899)

IA: `missbrooksstory00whit` (Boston Public Library; Houghton Mifflin Reference Library Archive Collection copy; 296 leaves, 500 ppi).
Eligibility: re-checked 2026-12-06 (vetted 2026-12-06; `ia.py meta` verified intact: 296 images, `_jp2.zip` 113.9 MB, `_djvu.txt`, `_scandata.xml`; original English novel first published 1890, 1899 Houghton, Mifflin & Co. reprint; no free digital reading edition elsewhere; no real post-1914 print edition; Eliza Orne White 1856–1947).

## Status
Stage reached: Stage 4 complete, preflight PASS — ready for publish | Next step: `@coordinator` publish (`publish.py miss-brooks-white`, `carousel.py add miss-brooks-white --kind cover`, ledger/metrics/git)

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (tan linen cloth, navy lettering “Miss Brooks / ELIZA ORNE WHITE”, double border; BPL paper label lower left) → cropped to `images/cover.jpg`
- `p0002`: inside front board — Reference Library of Houghton Mifflin Company bookplate (“2 Park Street, Boston”, ms. “Sent to R. R. L. 9/19/29”)
- `p0003`: front flyleaf recto — oval rubber stamp (“REFERENCE LIBRARY * HOUGHTON MIFFLIN CO. * BOSTON, MASS. / Archive Collection”)
- `p0004`–`p0005`: blank flyleaves
- `p0006`: boxed publisher’s list “Books by Eliza Orne White.” (Houghton, Mifflin & Co., facing title page; `front`, `reading: false`)
- `p0007`: title page (“Miss Brooks / A Story / BY / ELIZA ORNE WHITE / [Riverside Press device: ‘Tout bien ou rien’] / BOSTON AND NEW YORK / HOUGHTON, MIFFLIN AND COMPANY / The Riverside Press, Cambridge / 1899”) → publisher device cropped to `images/p0007-1.jpg`
- `p0008`: copyright verso (“COPYRIGHT, 1890, BY ROBERTS BROTHERS / ALL RIGHTS RESERVED”)
- `p0009`: dedication (“TO / M. H. De W. / IN MEMORY OF THE ADIRONDACKS.”)
- `p0010`: blank verso
- `p0011`–`p0289`: novel text, pp. [5]–283 (25 chapters, continuous pagination, zero gaps):
  - Ch. I: `p0011` (p. [5]) · Ch. II: `p0023` (p. 17) · Ch. III: `p0036` (p. 30) · Ch. IV: `p0049` (p. 43) · Ch. V: `p0057` (p. 51)
  - Ch. VI: `p0063` (p. 57) · Ch. VII: `p0075` (p. 69) · Ch. VIII: `p0086` (p. 80) · Ch. IX: `p0096` (p. 90) · Ch. X: `p0107` (p. 101)
  - Ch. XI: `p0120` (p. 114) · Ch. XII: `p0135` (p. 129) · Ch. XIII: `p0146` (p. 140) · Ch. XIV: `p0153` (p. 147) · Ch. XV: `p0169` (p. 163)
  - Ch. XVI: `p0179` (p. 173) · Ch. XVII: `p0189` (p. 183) · Ch. XVIII: `p0198` (p. 192) · Ch. XIX: `p0209` (p. 203) · Ch. XX: `p0221` (p. 215)
  - Ch. XXI: `p0235` (p. 229) · Ch. XXII: `p0245` (p. 239) · Ch. XXIII: `p0253` (p. 247) · Ch. XXIV: `p0265` (p. 259) · Ch. XXV: `p0277` (p. 271)–`p0289` (p. 283, “THE END.”)
- `p0290`–`p0292`: blank back endpapers
- `p0293`: inside back board (BPL barcode sticker)
- `p0294`: back cover (blank cloth)
- `p0295`: colour card (`hidden_leaves`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), full-volume PIL ink-extent & pagination scan across all 296 leaves, and 18 full-size leaves (`p0001`, `p0002`, `p0003`, `p0006`, `p0007`, `p0008`, `p0009`, `p0011`, `p0019`, `p0049`, `p0107`, `p0153`, `p0198`, `p0218`, `p0235`, `p0236`, `p0254`, `p0284`, `p0289`, `p0290`) checked 2026-12-06; problems: none. Zero missing, duplicated, torn, clipped, or obscured text leaves; every short-ink text leaf is a chapter ending.

## Decisions
- Transcribed range: `p0006`–`p0289` (284 leaves), omitting colour cards, outer cloth boards, library bookplate/stamp, and blank endpapers.
- `images/cover.jpg` cropped from front cover (`p0001`, 628×1000, readable navy title & author on tan linen cloth); `images/p0007-1.jpg` cropped from Riverside Press device on `p0007` (greyscale, 378×500). Both visually verified.
- Chapter openings use a drop initial followed by FULL CAPITALS (`ONE`, `GRAHAM’S`, `JOHN`, `THERE`, `IT`, etc.), verified across all 25 chapters (`preflight.py` `openings`: ok).
- Drive cache uploaded to folder `miss-brooks-white` (`1v2KWT7GTGUCA3hR81LUFuUTNKZG--3LU`), 7 zip parts (54.4 MB).
- Body pages `p0011`–`p0289` (279 pages) triggered the automated recitation filter during direct Pro drafting and were drafted via `tools/ocr_fallback.py` (local Tesseract OCR + Gemini Pro visual JSONL corrections); `p0010` visually verified blank verso; `p0006`–`p0009` drafted directly by Gemini Pro.
- `keep_hyphens`: `["p0231", "p0252"]` (`sweet-faced`, `to-day`; all other 15 cross-page hyphens are unhyphenated single words).
- Scan-crop verification settled all 5 blind-judge spots, both unjudged inline-markup edits (`p0225` roman `you`, `p0282` italic `Yes`), all preflight observe items, and a single-word `_djvu.txt` + corpus rare-word sweep:
  - Fixed 2 Flash/judge misreads on 3× magnified crops: `p0170` restored closing double quote `sorry.”` (worn left tick of `”`), `p0281` restored `could` (flaked right stem of `u` misread as `cocld`).
  - Marked 4 scan-verified unmistakable printer’s errors with `[[corr]]`: `p0047` (`[[corr calied|called]]`, p. 41), `p0115` (`[[corr party|party.]]`, p. 109), `p0118` (`[[corr fragance|fragrance]]`, p. 112), `p0159` (`[[corr discreetly,|discreetly.]]`, p. 153).
  - Confirmed as printed and kept unmarked: `Tolstoï` (`p0077`, `p0078`, `p0122`) vs. `Tolstoi’s` (`p0254`), `<i>tête-à-tête</i>` (`p0041`), `millionnaires` (`p0047`), child’s `‘indopt’` (`p0267`), and `Beaver-band` / `arc—arc—”` (`p0058`).
- Full-volume `worddiff.py` and single-word `_djvu.txt` sweep confirmed 0 dropped lines, sentences, or words across all 279 body pages.
- Built HTML preview (`build_site.build_book`) and verified `index.html`, `01.html` (Title Page + ornament), `02.html` (Dedication), `03.html`–`27.html` (Chapters I–XXV, verse/prose epigraphs, letters, printer’s-errors table, `#showpb` page-number toggle, 0 stray markup leaks).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, scan check, Drive cache, crops, draft batches) | 2026-12-06 | — | `p0006`–`p0289` (284) | Complete, clean copy; 7 parts (54.4 MB) uploaded to Drive; 12 draft batches prepared |
| Stage 2 (Pro direct + OCR fallback draft) | 2026-12-06 | Gemini Pro (+ Tesseract fallback) | `p0006`–`p0289` (284) | `p0006`–`p0009` direct Pro; `p0010` blank verso; `p0011`–`p0289` (279 pp.) via `ocr_fallback.py` (11 chunks, 0 skipped patches); `check-draft` 284/284 complete; `normalize.py` 0 changed |
| Stage 3 (Flash verify + blind Pro judge) | 2026-12-06 | Gemini Flash + Gemini Pro (judge) | `p0006`–`p0289` (284) | `apply-verify` 284/284 (9 applied, 0 skipped); 2 inline-markup edits verified on crops; 5 spots judged (`draft: 2, verified: 3`); all 5 spots inspected on magnified crops (restored `p0170` `”` and `p0281` `could`) |
| Stage 4 (preflight, worddiff, crop checks, HTML preview) | 2026-12-06 | — | `p0006`–`p0289` (284) | 4 printed misprints marked `[[corr]]`; `worddiff.py` + single-word diff: 0 dropped text; `preflight.py` PASS (0 to fix, epubcheck 0/0/0, ODT ok); HTML preview verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-06 | `preflight PASS: miss-brooks-white v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, accents 2, serial-commas 2 — tools@4ce8e6fa 2026-12-06` | periodic | Ready for first publication (74,054 reading words; 27 reading divisions; 284 leaves) |
