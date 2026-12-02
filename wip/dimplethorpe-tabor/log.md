# Dimplethorpe — Eliza Tabor (1880)

IA: `dimplethorpe01tabo`, `dimplethorpe02tabo`, `dimplethorpe03tabo` (University of Illinois Urbana-Champaign; 986 prepared leaves: 328 + 322 + 336).
Eligibility: checked 2026-11-30, re-checked 2026-12-02: original English novel published anonymously (“By the Author of ‘St. Olave’s,’ ‘Janita’s Cross,’ ‘Annette,’ ‘Little Miss Primrose,’ &c., &c.”) in 1880 (London: Hurst and Blackett, 3 vols., first ed.; by Eliza Tabor Stephenson, 1835–1914); complete 500 ppi UIUC scans with `_jp2.zip` for all 3 volumes; no free digital reading edition elsewhere; no post-1914 non-POD print edition.

## Status
Stage reached: Stage 2 draft complete (128 Pro direct + 2 blank versos + 798 `ocr_fallback.py`, 0 skipped patches) | Next step: Stage 3 second-pass verification (`Model: "flash"`)

## Page map
- **Volume I (`dimplethorpe01tabo`, `p0000`–`p0327`, 328 leaves):** `p0000` platen · `p0001` stamped cloth front cover (`cover.jpg`) · `p0002`–`p0004` floral bookplate & endpapers · `p0005` half-title (“DIMPLETHORPE. / VOL. I.”) · `p0006` blank verso overlaid with IA digitization notice (`[[blank]]`) · `p0007` title page · `p0008` verso Duncan Macdonald imprint · `p0009`–`p0318` text pp. `[1]`–`310` (Ch. I–XXIII, ending “END OF THE FIRST VOLUME.” + Macdonald imprint) · `p0319`–`p0322` endpapers & back cover · `p0323`–`p0327` platen & calibration cards.
- **Volume II (`dimplethorpe02tabo`, `p1000`–`p1321`, 322 leaves):** `p1000`–`p1004` platen, cover, bookplate, endpapers · `p1005` Vol. II half-title · `p1006` blank verso overlaid with IA notice (`[[blank]]`) · `p1007` Vol. II title page · `p1008` verso Macdonald imprint · `p1009`–`p1312` text pp. `[1]`–`304` (Ch. I–XX, ending “END OF THE SECOND VOLUME.” + Macdonald imprint) · `p1313`–`p1321` endpapers, back cover, cards.
- **Volume III (`dimplethorpe03tabo`, `p2000`–`p2335`, 336 leaves):** `p2000`–`p2004` platen, cover, bookplate, endpapers · `p2005` Vol. III half-title · `p2006` blank verso overlaid with IA notice (`[[blank]]`) · `p2007` Vol. III title page · `p2008` verso Macdonald imprint · `p2009`–`p2310` text pp. `[1]`–`302` (Ch. I–XXIII, ending “THE END.” + Macdonald imprint) · `p2311`–`p2326` 16-page Hurst & Blackett catalogue (excluded) · `p2327`–`p2335` endpapers, back cover, cards.
- Transcribed range: `p0005-p0318,p1005-p1312,p2005-p2310` (`928` leaves incl. `3` blank half-title versos `p0006`, `p1006`, `p2006`).
- Scan check: all 25 contact sheets (`sheet-01`–`sheet-25`) and 50+ full-size leaves visually verified 2026-12-02; problems: none (zero missing, duplicated, clipped, or obscured leaves).

## Decisions
- Original teal stamped cloth front cover (`p0001`, “DIMPLETHORPE / BY / THE AUTHOR OF ST OLAVE’S”) cropped and verified as `images/cover.jpg`.
- Half-title versos (`p0006`, `p1006`, `p2006`) carry only Internet Archive’s 2010 digitization notice overlaid on blank versos; transcribed as `[[blank]]`.
- Chapter openings use a 2-line drop initial followed by full capitals (confirmed on `p0009.jpg`), transcribed in full capitals rather than `<sc>`.
- No illustrations or decorative ornaments (plain typographic rules only).
- Combined 3-volume edition: Vol. I half-title (`p0005`–`p0006`) and Vol. II/III half-titles, title pages, and versos (`p1005`–`p1008`, `p2005`–`p2008`) preserved in JSON only (`reading: false`), Vol. I title page (`p0007`–`p0008`) opens reading editions, and Volumes I–III grouped as `parts`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-02 | Gemini Pro | 128 direct + 2 blank versos + 798 `ocr_fallback.py` | 13 parallel Pro drafters fast-bailed cleanly on heavy recitation blocking; 798 missing pages routed to parallel `OMP_THREAD_LIMIT=1` Tesseract + 16 parallel Pro JSONL fallback subagents (`0` blocks, `0` skipped patches after fixing `p0123`/`p1154`/`p1217`/`p2027`); `check-draft` `928/928` complete, normalized |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
