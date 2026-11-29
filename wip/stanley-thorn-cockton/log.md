# Stanley Thorn — Henry Cockton (1841)

IA: `stanleythorn01cock` (350 leaves), `stanleythorn02cock` (336 leaves), `stanleythorn03cock` (344 leaves), University of Illinois Urbana-Champaign, 500 ppi.
Eligibility: re-checked 2026-11-29 (`data/queue.json`, `blog_2021` #18): original English novel published in 1841 (London: Richard Bentley, 3 vols., first book edition after serialization in *Bentley’s Miscellany* 1840–1841; illustrated with 15 etched plates by George Cruikshank, John Leech, and Alfred Crowquill). Not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Online Books Page reading editions; no post-1914 non-POD print edition. Author Henry Cockton (1807–1853).

## Status
Stage reached: Stage 2 (Pro draft 972/972 complete, 0 blocks; 15 plates cropped) | Next step: Stage 3 Flash verification (`batch-01`–`batch-39`) and blind Pro judging.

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

Scan check (2026-11-29): all 26 contact sheets (`sheet-01.jpg`–`sheet-26.jpg`) and 100+ full-size leaves inspected across all three volumes; zero pagination gaps in `_scandata.xml` and scans; all 15 plates intact; crisp 1841 Bentley letterpress throughout.

## Decisions
- Use `leaf_order` in `book.json` to restore the exact Vol. I (`p0008`–`p0014`, `p2013`–`p2331`) → Vol. II (`p1008`–`p1324`) → Vol. III (`p2008`–`p2012`, `p0015`–`p0338`) reading sequence while keeping every leaf’s exact IA item and page link intact, and document the UIUC binder swap in `notes_on_text`.
- Extract full-colour high-resolution crops for `images/cover.jpg` (Vol. I title page `p0009`) and all 15 etched plates.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
