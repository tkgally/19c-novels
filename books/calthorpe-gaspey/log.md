# Calthorpe; or, Fallen Fortunes: A Novel — Transcription Log

- **Slug:** `calthorpe-gaspey`
- **Author:** Thomas William Gaspey (1788–1871), published anonymously as “By the Author of *The Mystery; or, Forty Years Ago.*”
- **Edition:** London: Printed for Longman, Hurst, Rees, Orme, and Brown, Paternoster-Row, 1821. 3 volumes (Printed by A. and R. Spottiswoode, Printers-Street, London).
- **IA items (UIUC, 500 ppi scans):**
  - Vol. I: `calthorpeorfalle01gasp` (offset `0`, 346 leaves in `_scandata.xml`; hidden: `[0, 341, 342, 343, 344, 345]`)
  - Vol. II: `calthorpeorfalle02gasp` (offset `1000`, 316 leaves in `_scandata.xml`; hidden: `[0, 311, 312, 313, 314, 315]`)
  - Vol. III: `calthorpeorfalle03gasp` (offset `2000`, 366 leaves in `_scandata.xml`; hidden: `[0, 361, 362, 363, 364, 365]`)
- **Printed volume numbers verified on full-size title pages:**
  - `p0007`: `VOL. I.` (confirmed)
  - `p1007`: `VOL. II.` (confirmed)
  - `p2007`: `VOL. III.` (confirmed)
- **Duplicate check (`tools/check_duplicate.py` on all three `*_djvu.txt`):** PASS — 0 matches ≥ 10.0% across 446 published novels (highest: `king-of-the-peak-bennet`: 0.01%, 17/148265 shared 8-word sequences).

## Leaf / page map

### Volume I (`calthorpeorfalle01gasp`, offset 0)
- `p0000`: Delete (hidden)
- `p0001`: Front cover (plain black embossed cloth with library call number `823 / G22c / v.1` only; omitted)
- `p0002`: Bookplate / pastedown (omitted)
- `p0003`: Circulation slip (omitted)
- `p0004`–`p0006`: Blank flyleaves (omitted)
- `p0007`: Title page (`VOL. I.`) — **transcribed**; also used for `images/cover.jpg` (full colour)
- `p0008`: Blank verso behind title page (show-through only)
- `p0009`–`p0010`: Preface (pp. v–vi) — **transcribed**
- `p0011`–`p0334`: Novel text, pp. 1–324 (`CHAPTER I.`–`CHAPTER XVI.`, ending `END OF THE FIRST VOLUME.` + Spottiswoode colophon) — **transcribed**
- `p0335`–`p0339`: Blank rear flyleaves (omitted)
- `p0340`: Back cover with barcode (omitted)
- `p0341`–`p0345`: Delete / color cards / white cards (hidden)

### Volume II (`calthorpeorfalle02gasp`, offset 1000)
- `p1000`: Delete (hidden)
- `p1001`: Front cover (omitted)
- `p1002`: Bookplate / pastedown (omitted)
- `p1003`: Circulation slip (omitted)
- `p1004`–`p1006`: Blank flyleaves (omitted)
- `p1007`: Title page (`VOL. II.`) — **transcribed** (`reading: false`, JSON only)
- `p1008`: Blank verso behind title page (show-through only)
- `p1009`–`p1303`: Novel text, pp. 1–295 (`CHAPTER I.`–`CHAPTER XVIII.`, ending `END OF THE SECOND VOLUME.` + Spottiswoode colophon) — **transcribed**
- `p1304`–`p1309`: Blank rear flyleaves (omitted)
- `p1310`: Back cover with barcode (omitted)
- `p1311`–`p1315`: Delete / color cards / white cards (hidden)

### Volume III (`calthorpeorfalle03gasp`, offset 2000)
- `p2000`: Delete (hidden)
- `p2001`: Front cover (omitted)
- `p2002`: Bookplate / pastedown (omitted)
- `p2003`: Circulation slip (omitted)
- `p2004`–`p2006`: Blank flyleaves (omitted)
- `p2007`: Title page (`VOL. III.`) — **transcribed** (`reading: false`, JSON only)
- `p2008`: Blank verso behind title page (show-through only)
- `p2009`–`p2353`: Novel text, pp. 1–345 (`CHAPTER I.`–`CHAPTER XIX.`, ending `THE END.` + Spottiswoode colophon) — **transcribed**
- `p2354`–`p2359`: Blank rear flyleaves (omitted)
- `p2360`: Back cover with barcode (omitted)
- `p2361`–`p2365`: Delete / color cards / white cards (hidden)

## Contact-sheet inspection
- All 26 contact sheets (`sheet-01.jpg`–`sheet-26.jpg`) inspected visually.
- Zero dimension outliers across all 972 title/text leaves (`p0007`–`p0334`, `p1007`–`p1303`, `p2007`–`p2353`).
- Zero missing leaves, zero duplicated leaves, zero torn corners, zero clipped text, zero upside-down pages.
- `_scandata.xml` page numbering runs continuously with zero anomalies in every volume (Vol. I: 2–324, Vol. II: 2–295, Vol. III: 2–345).
- Visual note: `p2319` (Vol. III p. 311) has tight word spacing on line 1 (`Georgethoughtherecognisedhisoffspring,`), fully legible.
- Total pages to transcribe: 327 + 296 + 346 = **969 pages**.

## Stage 2–4: Transcription, verification, judging, and preflight
- **Pro draft:** 969/969 leaves drafted directly by Gemini Pro (`0` recitation blocks, `0` fallback pages). `normalize.py`: 677 files changed.
- **Flash verify:** 969/969 leaves verified (`25` corrections applied, `0` skipped, `missing=[]`). `normalize.py`: `0` files changed.
- **Review & unjudged scan checks:** `{'markup': 8, 'punctuation': 8, 'words': 9}`, `not applied: 0`, `length outliers: []`, `error pages: []`. Verified all 6 unjudged edits on scans:
  - `p1219`: `[[cont]]` kept (unindented continuation).
  - `p2325`: `[[cont]]` removed (indented new paragraph).
  - `p2213`: roman `‘that would I learn of you.’` (verifier right).
  - `p1181`: italic `‘<i>little hospitality!</i>’` (reverted verifier).
  - `p0007`, `p0011`: roman `OR,` (reverted verifier); `p0011` `W<sc>arwick</sc>’s <i>Spare Minutes.</i>` (verifier right).
- **Pro blind A/B spot judge:** 17 spots on 16 pages (`{'neither': 1, 'verified': 13, 'draft': 3}`). Checked all 7 `report.txt` spots on scans / magnified crops:
  - `p0061`: restored paragraph break after `with the gout.”`.
  - `p0146`: removed stray comma (`arrangements which may be` — speck sits below baseline).
  - `p0208`: kept `——`.
  - `p0219`: kept period (`longer stay.`).
  - `p0334`: marked `[[corr Spottiswocde|Spottiswoode]]` (wrong-sort `c` for `o` on scan crop).
  - `p1267`: kept `melancholy.”` (verso bleed-through `;`).
  - `p1272`: marked `[[corr 1|I]]` (wrong-sort numeral `1` for `I`).
- **Additional scan-verified fixes & `[[corr]]` marks (10 total across book):**
  - Created `[[blank]]` (with `[[page ?]]`) for the 3 unprinted versos behind the title pages (`p0008`, `p1008`, `p2008`).
  - Removed 3 drop-head titles above `# Chapter I.` (`p0011`, `p1009`, `p2009`).
  - Removed stray mid-page `[[cont]]` after `</verse>` on `p1106`.
  - Marked compositor misprints: `p0227` `[[corr discolured|discoloured]]`, `p1015` `[[corr mnch|much]]`, `p1029` `[[corr snddenly|suddenly]]`, `p1133` `[[corr inconveneince|inconvenience]]` & `[[corr fidler|fiddler]]`, `p1184` `[[corr cying|crying]]`, `p1260` `[[corr onraments|ornaments]]`, `p1266` `propose[[corr .|,]] that`.
  - Confirmed genuine archaic/literary forms left unmarked: `p1234` `beautie` (epigraph), `p2110` `thinke` (epigraph), `p2313` `darings`.
- **Worddiff (`tools/worddiff.py`):** 0 dropped lines/sentences across all 3 volumes (Vol. I `djvu=50759 ours=49110 flagged=3`; Vol. II `djvu=45560 ours=44200 flagged=3`; Vol. III `djvu=53861 ours=52185 flagged=2` — UIUC circulation slips and library stamps only).
- **Metrics:** 972 page files (969 transcribed + 3 `[[blank]]`), 60 divisions (58 reading), 53 chapters (Vol. I: 16, Vol. II: 18, Vol. III: 19), **142,296 reading words**.
- **Cover / carousel recommendation:** `images/cover.jpg` (562×1000, quality 75, 56K, full-colour Vol. I title page) — **`title`**.
- **Preflight stamp:**
  `preflight PASS: calthorpe-gaspey v1 — 0 to fix, 0 waived; to look at: hyphen-joins 16, folios 9, quote-balance 30, verse-joins 3, rare-forms 3, serial-commas 3, lowercase-after-stop 1, catchwords 2 — tools@d083e9fbc 2027-01-02`
