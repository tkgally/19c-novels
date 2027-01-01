# Brambletye House; or, Cavaliers and Roundheads: A Novel — log

- **Author:** Horace Smith (published anonymously as “By One of the Authors of the ‘Rejected Addresses.’”)
- **Imprint:** London: Henry Colburn, New Burlington Street, 1826 (printed by S. and R. Bentley, Dorset Street)
- **Volumes:** 3
- **IA items:**
  - Vol. 1: `brambletyehouseo01smituoft` (offset 0, 396 leaves on disk, 400 ppi, `scandata.xml` hidden: 394–397)
  - Vol. 2: `brambletyehouseo02smituoft` (offset 1000, 418 leaves on disk, 500 ppi, `scandata.xml` hidden: 416–419)
  - Vol. 3: `brambletyehouseo03smituoft` (offset 2000, 434 leaves on disk, 500 ppi, `scandata.xml` hidden: 432–435)
- **Duplicate check:** `check_duplicate.py --ia brambletyehouseo01smituoft brambletyehouseo02smituoft brambletyehouseo03smituoft` — PASS (0 matches ≥ 10.0% across 416 published novels; highest: `husband-hunting-sljn`, 0.02% / 20/120443 shared 8-word sequences).

## Leaf / page map

Full visual inspection of all 21 contact sheets (1248 prepared leaves) plus full-size title, opening, and closing leaves confirmed clean, complete, unclipped, un-skewed scans with zero missing or duplicate pages and zero corrupt images. No illustrations or decorative plates are present.

| Volume | Leaves | Contents | Action |
|---|---|---|---|
| Vol. I | `p0001`–`p0006` | Library cover (barcode), pastedown, blank flyleaves | skip |
| Vol. I | `p0007` | Title page (recto) — also cropped as `images/cover.jpg` | transcribe (`kind: "titlepage"`) |
| Vol. I | `p0008` | Printer’s imprint (verso) | transcribe (`kind: "front"`, `reading: false`) |
| Vol. I | `p0009`–`p0386` | Text, printed pp. 1–378 (`p0009` Ch. I, `p0386` `END OF VOL. I.` + colophon) | transcribe (378 pp.) |
| Vol. I | `p0387`–`p0397` | Blank endpapers, library pocket, back cover, colour/white cards (`p0393` absent in `_jp2.zip`) | skip |
| Vol. II | `p1001`–`p1006` | Library cover (barcode), pastedown, blank flyleaves | skip |
| Vol. II | `p1007` | Title page (recto, `VOL. II.`) | transcribe (`kind: "front"`, `reading: false`) |
| Vol. II | `p1008` | Printer’s imprint (verso) | transcribe (`kind: "front"`, `reading: false`) |
| Vol. II | `p1009`–`p1407` | Text, printed pp. 1–399 (`p1009` Ch. I, `p1407` `END OF VOL. II.` + colophon) | transcribe (399 pp.) |
| Vol. II | `p1408`–`p1419` | Blank endpapers, library pocket, back cover, colour/white cards | skip |
| Vol. III | `p2001`–`p2006` | Library cover (barcode), pastedown, blank flyleaves | skip |
| Vol. III | `p2007` | Title page (recto, `VOL. III.`) | transcribe (`kind: "front"`, `reading: false`) |
| Vol. III | `p2008` | Printer’s imprint (verso) | transcribe (`kind: "front"`, `reading: false`) |
| Vol. III | `p2009`–`p2421` | Text, printed pp. 1–413 (`p2009` Ch. I, `p2372` `THE CONCLUSION.`, `p2421` `FINIS.` + colophon) | transcribe (413 pp.) |
| Vol. III | `p2422` | Blank verso | skip |
| Vol. III | `p2423`–`p2424` | Publisher’s advertisements (`Works lately published.`) | skip |
| Vol. III | `p2425`–`p2435` | Blank endpapers, library pocket, back cover, colour/white cards | skip |

Total leaves to transcribe: **1196** (Vol. I: 380, Vol. II: 401, Vol. III: 415).

## Processing summary

- **Stage 2 (Draft):** Pro direct on 1,195/1,196 leaves (48 batches); `p2361` (Vol. III, p. 353) blocked by automated recitation filter and transcribed via `tools/ocr_fallback.py` (Tesseract + Pro JSONL corrections, 4 patches). `check-draft`: 1,196/1,196 complete; `normalize.py`: 741 files changed.
- **Stage 3 (Verify):** Flash second pass on 1,196/1,196 leaves (48 batches); `apply-verify`: 38 corrections applied (`words: 16, punctuation: 10, markup: 12`), 0 skipped, 0 length outliers. Unjudged `[[cont]]` (3: `p0139`, `p0327`, `p2390`) and inline markup (5: `p1187` ×2, `p2040`, `p2280`, `p2407`) visually verified on scans.
- **Stage 3 (Blind judge):** Fresh Pro blind A/B on 26 spots (26 pages): `verified: 16, draft: 10`. All `judge/report.txt` items and borderline spots inspected on scans.
- **Stage 4 (Scan-crop & preflight fixes):**
  - Removed 6 stray `[[cont]]` tags after `<verse>`/`<quote>` (`p0040`, `p0098`, `p1103`, `p1235`, `p2020`, `p2384`).
  - Removed 3 repeated drop-head book titles (`BRAMBLETYE HOUSE.`) above `# Chapter I.` (`p0009`, `p1009`, `p2009`).
  - Marked 19 confirmed compositor errors with `[[corr printed|corrected]]` (`p0025`, `p0138`, `p0155`, `p0225`, `p0254`, `p0307`, `p0347`, `p0384`, `p1241`, `p2069`, `p2096`, `p2112`, `p2122`, `p2140`, `p2220`, `p2281`, `p2372`, `p2398`, plus `[[supplied Sell]]` on `p2372`).
  - Removed 4 ink-speck spurious accents (`p1024` `élicited`, `p1250` `gréen`, `p2123` `ón’t`, `p2316` `secrèt`).
- **Word-stream completeness (`tools/worddiff.py`):**
  - Vol. I (`p0`): `djvu=65218 ours=63198 flagged=1` (back library pocket only; 0 dropped body lines).
  - Vol. II (`p1`): `djvu=67512 ours=65392 flagged=3` (volume signatures & back library pocket only; 0 dropped body lines).
  - Vol. III (`p2`): `djvu=72678 ours=69739 flagged=1` (omitted Colburn publisher’s ads only; 0 dropped body lines).
- **Google Drive cache:** 36/36 parts (278.8 MB) in subfolder `1E3vUDf5FJkJ8YysgPBTZGF9jJC-9YbdJ`.
- **Preflight stamp:** `preflight PASS: brambletye-house-smith v1 — 0 to fix, 0 waived; to look at: hyphen-joins 21, joins 1, folios 2, quote-balance 26, verse-joins 4, accents 6, rare-forms 22, serial-commas 3, lowercase-after-stop 2, catchwords 2 — tools@77917a47c 2027-01-01`
  - `epubcheck`: 0 fatals / 0 errors / 0 warnings; LibreOffice ODT conversion OK.
