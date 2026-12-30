# Stanley Thorn — Henry Cockton (1841)

IA: `stanleythorn01cock` (350 leaves), `stanleythorn02cock` (336 leaves), `stanleythorn03cock` (344 leaves), University of Illinois Urbana-Champaign, 500 ppi.
Eligibility: re-checked 2026-11-29 (`data/queue.json`, `blog_2021` #18): original English novel published in 1841 (London: Richard Bentley, 3 vols., first book edition after serialization in *Bentley’s Miscellany* 1840–1841; illustrated with 15 etched plates by George Cruikshank, John Leech, and Alfred Crowquill). Not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Online Books Page reading editions; no post-1914 non-POD print edition. Author Henry Cockton (1807–1853).

## Status
Stage reached: Published (`v1`) | Next step: none.

## Page map
**Important binder swap in UIUC copy (corrected via `leaf_order` in `book.json`):** the Victorian binder swapped the bodies of Volume I and Volume III after printed p. 2 (also noted in pencil on `p0011`, `p0014`, `p0015`, `p2012`, `p2013`). Every leaf remains under its original IA leaf ID so all scan links point to the exact IA page; `leaf_order` restores the true Vol. I → Vol. II → Vol. III reading sequence.

- **`stanleythorn01cock` (`p0000`–`p0349`; hidden `[0, 345, 346, 347, 348, 349]`):**
  - `p0000`–`p0007`: cover, marbled endpapers, UIUC bookplate/due slip, dealer pencil note, blank flyleaves, tissue/blank before frontispiece (omitted).
  - `p0008`: Vol. I frontispiece (*The Elopement.*, George Cruikshank).
  - `p0009`–`p0010`: Vol. I title page (`VOL. I. ... 1841.`) and imprint verso (`Schulze and Co.`).
  - `p0011`–`p0012`: `ILLUSTRATIONS.` list (all 3 volumes, 15 plates) and blank verso.
  - `p0013`–`p0014`: **Vol. I pp. [1]–2** (Ch. I opening, ending `and that he`).
  - `p0015`–`p0338`: **Vol. III pp. 3–318** (continuing from `p2012` `at her` → `hands, that...`, ending `THE END.` + colophon on `p0338`), containing 4 Vol. III plates + blank backs: `p0049`/`p0050` (facing p. 37), `p0167`/`p0168` (facing p. 153), `p0235`/`p0236` (bound before p. 219; listed p. 223), `p0293`/`p0294` (after p. 274).
  - `p0339`–`p0349`: rear blanks, marbled pastedown, back cover, cards (omitted).
- **`stanleythorn02cock` (`p1000`–`p1335`; hidden `[0, 331, 332, 333, 334, 335]`):**
  - `p1000`–`p1007`: cover, marbled endpapers, bookplate, blanks (omitted).
  - `p1008`: Vol. II frontispiece (*Mr. Bouncewell and his Colleagues “trying it on”*, J. Leech).
  - `p1009`–`p1010`: Vol. II title page and imprint verso (`reading: false`).
  - `p1011`–`p1324`: **Vol. II pp. [1]–304** (Ch. I–XVI, ending `END OF VOL. II.` + colophon), containing 5 Vol. II plates + blank backs: `p1025`/`p1026` (after p. 14), `p1129`/`p1130` (after p. 116), `p1185`/`p1186` (after p. 170), `p1253`/`p1254` (after p. 236), `p1301`/`p1302` (after p. 282).
  - `p1325`–`p1335`: rear blanks, endpapers, back cover, cards (omitted).
- **`stanleythorn03cock` (`p2000`–`p2343`; hidden `[0, 339, 340, 341, 342, 343]`):**
  - `p2000`–`p2007`: cover, endpapers, bookplate, blanks (omitted).
  - `p2008`: Vol. III frontispiece (*Sir William Wormwell receives Satisfaction.*, John Leech).
  - `p2009`–`p2010`: Vol. III title page and imprint verso (`reading: false`).
  - `p2011`–`p2012`: **Vol. III pp. [1]–2** (Ch. I opening, ending `conduct at her`).
  - `p2013`–`p2331`: **Vol. I pp. 3–315** (continuing from `p0014` `and that he` → `had then been...`, Ch. I–XVI, ending `END OF VOL. I.` + colophon), containing 3 Vol. I plates + blank backs: `p2023`/`p2024` (after p. 12), `p2185`/`p2186` (before p. 173), `p2243`/`p2244` (after p. 228).
  - `p2332`–`p2343`: rear blanks, endpapers, back cover, cards (omitted).

Scan check (2026-11-29): all 26 contact sheets (`sheet-01.jpg`–`sheet-26.jpg`) and 100+ full-size leaves inspected across all three volumes; zero pagination gaps in `_scandata.xml` and scans; all 15 plates intact; crisp 1841 Bentley letterpress throughout. Small missing triangular paper notch at the bottom-outer corner of leaf `p2321`/`p2322` (Vol. I pp. 305–306) obscures `e` in `the` and `t` in `conception`, cleanly marked `th[[supplied e]]` and `concep[[supplied t]]ion,`.

## Decisions
- Used `leaf_order` in `book.json` to restore the exact Vol. I (`p0008`–`p0014`, `p2013`–`p2331`) → Vol. II (`p1008`–`p1324`) → Vol. III (`p2008`–`p2012`, `p0015`–`p0338`) reading sequence while keeping every leaf’s exact IA item and page link intact, documented in `notes_on_text`.
- Cropped `images/cover.jpg` from the full-colour Vol. I title page (`p0009`, `591×1000`) and all 15 etched plates by George Cruikshank, John Leech, and Alfred Crowquill with `crop_image.py --gray --max 1000` (retaining artist signatures and Leech’s leech-in-bottle rebus, cropping out lower engraved captions rendered via `[[caption]]`); positioned the three frontispieces (`p0008-1`, `p1008-1`, `p2008-1`) via `frontispiece` in `book.json`.
- Added `"keep_hyphens": ["p1024", "p0079", "p0197"]` (`half-and-half`, `a-letting`, `drawing-room`).
- Standardized all six Schulze and Co. imprint/colophon lines (`p0010`, `p1010`, `p2010`, `p0338`, `p1324`, `p2331`) to uniform small caps (`<sc>london</sc>:` / `<sc>printed by schulze and co.,</sc> 13, <sc>poland street.</sc>`) after magnified crops overturned the blind judge on initial cap heights, and standardized 6 sentence-case chapter subtitles to Title Case matching the other 43 chapters.
- Marked 61 scan-verified unmistakable printer’s errors with `[[corr printed|corrected]]` across 47 leaves (32 compositor/typos/stops and 29 quotation-mark omissions/stray marks/wrong-fount single quotes); preserved all Cockney, Scots, and French-accented dialect, archaic spellings (`pourtrayed`, `villany`, `dulness`, `farther`, `ancles`, `teazing`, `rivetted`, `Shakspeare`, `curtseying`, `manœuvres`), and unpunctuated dialect letter (`p0068`) faithfully as printed.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-11-29 | `gemini-pro` | 972 (`p0008`–`p0338`, `p1008`–`p1324`, `p2008`–`p2331`) | 39 batches; 0 recitation blocks (`ocr_fallback.py` not needed); 0 `〓`; 15 plates cropped |
| Verify | 2026-11-29 | `gemini-flash` | 972 | 39 batches; 31 changes applied (`0` skipped, `0` outliers); restored `[[cont]]` on `p1203` after scan check; full `_djvu.txt` word-stream diff showed `0` dropped lines across 166,456 words |
| Judge | 2026-11-29 | `gemini-pro` (blind A/B) | 13 (14 spots) | `verified`: 10, `draft`: 2, `neither`: 2; magnified crop inspections (80+ crops) overturned 3 colophon cap-height picks (`p0010`, `p2010`, `p2331`) and verified all 61 `[[corr]]` marks, accents, and dialect forms |
| Audit | 2026-11-29 | `gemini-pro` (blind) | 6 (`p0318`, `p1031`, `p2021`, `p2088`, `p2213`, `p2258`) | Planted-error recall `29/29` (`100%`); 1 candidate (`p1031` `themselves` vs `themselves,`) verified at 4× zoom as faint paper speck next to `with` (`0` real errors) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-11-29 | `preflight PASS: stanley-thorn-cockton v1 — 0 to fix, 0 waived; to look at: hyphen-joins 15, folios 2, accents 6, misprints 1, rare-forms 20, serial-commas 3, missing-stop 1, lowercase-after-stop 1, catchwords 1 — tools@5b17065 2026-11-29` | 6 pages (`p0318`, `p1031`, `p2021`, `p2088`, `p2213`, `p2258`), recall `29/29` (`100%`), `0` real errors | First publication (first 1840s novel and first illustrated novel with 15 etched plates; restores UIUC Vol. I/III binder swap via `leaf_order`) |
| 3 | 2026-12-30 | `preflight PASS: stanley-thorn-cockton v3 — 0 to fix, 0 waived; to look at: hyphen-joins 15, folios 2, drop-head-title 3, accents 6, misprints 1, rare-forms 24, serial-commas 3, missing-stop 1, lowercase-after-stop 1, catchwords 1 — tools@03b611418 2026-12-30` | audit-027 | Removed soft line-break hyphen from printed field of [[corr reef|relief]] on Vol. III p. 58 (p2070). |
