# The Fine Lady: A Novel — Sophia Briscoe (1772)

IA: `bim_eighteenth-century_the-fine-lady-a-novel-by_briscoe-sophia_1772_1` (Vol. I, 267 leaves, 800 ppi) and `bim_eighteenth-century_the-fine-lady-a-novel-by_briscoe-sophia_1772_2` (Vol. II, 275 leaves, 800 ppi); British Library copy (`BRITISH MUSEUM 29 AU 72` stamps), digitized from microfilm/scan `IA40310718-56` via Internet Archive.
Eligibility: re-checked 2026-12-14: PASS all 5 rules. Original English epistolary novel published anonymously (“By the Author of Miss Melmoth”) by T. Lowndes, London, 1772 (2 vols., first ed.). Not on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or A Celebration of Women Writers; Penn Online Books Page lists only HathiTrust page images. Google search confirms only the 1772 Lowndes edition and Gale ECCO print-on-demand scan replicas (2010, 2018), with no post-1914 reset print edition or free digital reading text. Published 1772 (< 1914) -> Rule 5 met.

## Status
Published v1 (2026-12-14) — full `preflight.py` PASS (`0 to fix, 0 waived`; W3C `epubcheck` 0/0/0, LibreOffice ODT->PDF OK) and rendered HTML visual inspection complete (`index.html`, `01.html` title page + arabesque ornament `p0000-1.jpg`, `02.html`/`34.html` Volume I & II part covers, `03.html` Letter I, `35.html` Letter XXXII, `81.html` Letter LXXVIII, `cover.jpg`).

## Page map
Total leaves: 542 (267 Vol. I + 275 Vol. II). Transcribed leaves: **540** (`p0000`–`p0265`, `p1000`–`p1273`). Excluded blank rear endleaves: `p0266`, `p1274`. `hidden_leaves`: `[]` in both volumes (`_scandata.xml` has zero `addToAccessFormats=false` leaves and zero internal Delete leaves).

- **Volume I** (`p0000`–`p0266`, 267 leaves):
  - `p0000`: Vol. I title page (`THE / FINE LADY / A NOVEL / By the AUTHOR of Miss MELMOTH.` + epigraph + `In TWO VOLUMES. / VOL. I.` + circular arabesque woodcut ornament `images/p0000-1.jpg` + `LONDON: / Printed for T. LOWNDES, No. 77, in Fleet-Street. / MDCCLXXII.`). Source for `images/cover.jpg`. (Omit pen underline under `LADY` and handwritten `K`.)
  - `p0001`: Blank verso (British Museum stamp; `[[blank]]`).
  - `p0002`–`p0265`: Printed pp. `[1]`–`264` (`leaf = page + 1`, continuous with zero gaps/duplicates), Letters I–XXXI (`p0002` opens with drop-head `The Fine Lady.` between rules above `LETTER I.`; `p0265` ends with `LOUISA SOMERVILLE.` and `End of VOL. I.` + `BRITISH MUSEUM 29 AU 72` stamp). Note: check printed letter Roman numerals around `p0197` (appears printed `LETTER XXVIII.` between XXIV and XXVI; transcribe exact printed numerals).
  - `p0266`: Blank rear endleaf (excluded).
- **Volume II** (`p1000`–`p1274`, 275 leaves):
  - `p1000`: Vol. II title page (`VOL. II.` + same circular arabesque woodcut ornament `images/p1000-1.jpg`; JSON only, `reading: false`).
  - `p1001`: Blank verso (British Museum stamp; `[[blank]]`).
  - `p1002`–`p1267`: Printed pp. `[1]`–`266` (`leaf = 1000 + page + 1`, continuous with zero gaps/duplicates; note `_scandata.xml` stops assigning `pageNumber` at `p1265`=264, while `p1266` prints `265` and `p1267` prints `266`), Letters XXXII–LXXIII (`p1002` opens with drop-head `The Fine Lady.` between rules above `LETTER XXXII.`; `p1267` ends `Your’s only, / CHARLES SOMERVILLE. / F I N I S.` + `BRITISH MUSEUM 29 AU 72` stamp).
  - `p1268`–`p1273`: Printed pp. `(1)`–`(6)`, `BOOKS printed for T. LOWNDES.` (numbered catalogue items 1–120; `advertisements`, JSON only).
  - `p1274`: Blank rear endleaf (excluded).

Scan check: All 14 contact sheets (`sheet-01.jpg`–`sheet-14.jpg`) visually inspected 2026-12-14; pure-PIL pixel-extent / ink-height / 4×4 dark-cell scan across all 542 leaves flagged zero torn corners, zero clipped edges, and zero abnormal leaf widths (min 1042, max 1137, median 1088 px at height 1800); 20 full-size leaves inspected (`p0000`, `p0001`, `p0002`, `p0003`, `p0060`, `p0123`, `p0126`, `p0135`, `p0148`, `p0210`, `p0265`, `p0266`, `p1000`, `p1002`, `p1003`, `p1144`, `p1193`, `p1194`, `p1202`, `p1266`, `p1267`, `p1268`, `p1273`), including all 6 heavier-ink / show-through pages (`p0123`, `p0126`, `p0148`, `p1193`, `p1194`, `p1202`) — every line is 100% legible.

## Decisions
- **18th-century typography notes for drafters & verifiers:**
  - Long `ſ` throughout → transcribe as modern `s` (watch proper names and `f↔s` pairs closely).
  - Bottom-right catchwords (including catchwords with leading `“` such as `p0210`), bottom volume/gathering signatures (`VOL. I.   B`, `D 6`, `VOL. II.   N`), and press figures (`4` on `p1144`, etc.) → omit.
  - Drop-head title `The Fine Lady.` between rules at top of `p0002` and `p1002` → omit (volume-opening drop-head running title; begin with `# Letter I.` / `# Letter XXXII.`).
  - Running opening double quotation marks (`“`) repeated down the left margin of quoted passages (including the title-page epigraph and prose dialogues such as `p0060`, `p0210`, `p0265`) → omit repeats, keeping only each quotation’s opening and closing marks.
  - Letter openings use a large 2-line drop initial followed by FULL CAPITALS (`YES!`, `MY`, `O BAB,`) — transcribe in plain full capitals, NOT `<sc>`.
  - Archaic spellings (`your’s`, `intitled`, `chearful`, `connexion`, `shew`, `publickly`, `recompence`, `sollicitation`, `thro’`, `tho’`, etc.) and 1-em / 2-em dashes (`—` / `——`) → preserve exactly as printed.
  - Footnotes exist (e.g., `* Mr. Montague’s letter is omitted.` on `p1042` and similar on `p1184`) and verse couplets/extracts exist (e.g., `p1005`, `p1046`, `p1144`).
  - Omit handwritten pen underline + `K` on `p0000` and British Museum stamps (`p0001`, `p0265`, `p1001`, `p1267`).
- **Drive cache:** Uploaded 15 zip parts (116.9 MB) to Drive subfolder `fine-lady-briscoe` (`1GnToVB_NP53QxrukvV99VS0PGIUEP-we`).
- **Images:** `images/cover.jpg` (561×1000, 80 KB, colour crop of Vol. I title page `p0000`), `images/p0000-1.jpg` (600×583, 59 KB, greyscale crop of Vol. I title-page arabesque woodcut), `images/p1000-1.jpg` (600×583, 57 KB, greyscale crop of Vol. II title-page arabesque woodcut). All three visually verified and pass `crop_image.within_limits`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, inspect, Drive cache, crops, batch prep) | 2026-12-14 | main | 542 (540 to transcribe) | Clean 800-ppi BL scans; 15 Drive parts; 22 draft batches |
| Stage 2 (Pro draft + check-draft + normalize) | 2026-12-14 | pro | 540/540 | 0 recitation blocks; 32 files normalized; 22 Flash verify batches prepared |
| Stage 3 (Flash verify + apply + review) | 2026-12-14 | flash | 540/540 | 22 edits applied, 0 skipped; 5 unjudged markup edits checked on scans (2 bogus italics reverted on `p0006`/`p0024`); 17 spots on 17 pages sent to blind judge |
| Stage 3 (Blind Pro judge + apply) | 2026-12-14 | pro | 17 spots / 17 pp. | `verified`: 14, `draft`: 3, `neither`: 0; 6 items in `report.txt` all checked on zoomed crops (`p0032` `ſound`→`sound` and `p1140` single `—` restored to Flash reading) |
| Stage 4 (QA, worddiff, sweeps, crops, compile) | 2026-12-14 | main | 540/540 | `worddiff.py` 0 dropped lines both vols.; `f↔s` + corpus==0 + all `preflight` observe items + all 11 prior `[[corr]]` tags crop-verified (1 bogus `dimined` removed on `p1198`; 30 confirmed `[[corr]]` marks total; `keep_hyphens: ["p1166"]`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-14 | `preflight PASS: fine-lady-briscoe v1 — 0 to fix, 0 waived; to look at: hyphen-joins 11, folios 7, accents 2, rare-forms 4, serial-commas 2 — tools@7d877fc49 2026-12-14` | — | First publication (2 volumes combined, 540 leaves, 80,226 reading words, 30 `[[corr]]`); rendered HTML visually checked |
