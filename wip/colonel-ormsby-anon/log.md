# Colonel Ormsby; or, The Genuine History of an Irish Nobleman, in the French Service — Anonymous (1781)

IA: `bim_eighteenth-century_colonel-ormsby-or-the-g_1781_1` (Vol. I, 185 leaves) and `bim_eighteenth-century_colonel-ormsby-or-the-g_1781_2` (Vol. II, 218 leaves) — Internet Archive Eighteenth-Century microfilm scans of the Harvard College Library copy (403 leaves total; `hidden_leaves: []` in both volumes).
Drive cache: folder `colonel-ormsby-anon` (`1_RckudtYmuFhUUnbHWQ807_6OTmiFV0t`), 11 zip parts (82.4 MB); folder ID and all 11 part IDs verified exact match against `gdrive readonly ls`.
Eligibility: Checked 2026-12-07 (`data/queue.json`): complete 2-volume IA Eighteenth-Century scans (403 images, `_jp2.zip`, `_scandata.xml`, `_djvu.txt`, 0 gaps, 0 hidden leaves); original 1781 English epistolary novel; no free digital reading edition elsewhere; no post-1914 non-POD print edition.

## Status
Stage reached: Stage 1 complete (scans verified, Drive cached, cover cropped, initial metadata & 17 Stage 2 draft batches prepared) | Next step: Stage 2 Gemini Pro drafting (`batch-01.md`–`batch-17.md`).

## Page map
- **Volume I (`p0000`–`p0184`, 185 leaves):**
  - `p0000`: Title page (`COLONEL ORMSBY; OR THE GENUINE HISTORY OF AN IRISH NOBLEMAN, IN THE FRENCH SERVICE.`, epigraph from Dr. Watts, `VOL. I.`, `LONDON: Printed for J. MACGOWAN, No. 27, Pater-noster-Row. 1781.`).
  - `p0001`: Blank verso (Harvard College Library stamp, June 30, 1932, and call number in pencil).
  - `p0002`: Unnumbered p. [1], drop-head `COLONEL ORMSBY.` beneath plain printer’s rule, opening of `LETTER I. Colonel Ormsby to Mr. Neville.`.
  - `p0003`–`p0184`: Printed pp. 2–183 continuous (Letters I–XLIII, interspersed with unnumbered `The Answer.`, `Billet from …`, `Another Billet.`, `A Billet,`). Footnote on `p0174` (p. 173). Ends on `p0184` (p. 183) with `End of the First Volume.`.
- **Volume II (`p1000`–`p1217`, 218 leaves):**
  - `p1000`: Title page (`VOL. II.`, identical imprint).
  - `p1001`: Blank verso (Harvard College Library stamp).
  - `p1002`: Unnumbered p. [1], drop-head `COLONEL ORMSBY.` beneath plain printer’s rule, opening of `LETTER XLIV. Lady Beaumont to Colonel Ormsby.`.
  - `p1003`–`p1212`: Printed pp. 2–211 continuous (Letters XLIV–XCIV, interspersed with `The Answer.`, `Billet from …`, `Billet of Answer.`; editorial note `*.*` above Letter XCIV on `p1210` [p. 209]). Ends on `p1212` (p. 211) with `FINIS.`.
  - `p1213`: Blank verso of p. 211.
  - `p1214`–`p1217`: 4 unnumbered pages of publisher’s advertisements (`BOOKS printed for J. MACGOWAN, No. 27, Pater-noster-Row.`, Items I–VII).
- **Scan check:** Inspected all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`, 403 leaves), 26 full-size leaves across both volumes (`p0000`, `p0001`, `p0002`, `p0003`, `p0030`, `p0060`, `p0100`, `p0150`, `p0174`, `p0180`, `p0184`, `p1000`, `p1002`, `p1010`, `p1025`, `p1033`, `p1053`, `p1054`, `p1108`, `p1196`, `p1207`, `p1210`, `p1212`, `p1213`, `p1214`, `p1217`), `scandata.xml` pagination, and a full-volume Python pixel-extent/torn-corner/duplicate scan on 2026-12-07. Verdict: **CLEAN PASS** — 0 missing pages, 0 duplicates, 0 torn corners, 0 clipped lines, 0 hidden leaves.

## Decisions
- `images/cover.jpg`: cropped from full-size Vol. I title page `p0000` (`560×1000`, JPEG q75, visually verified). No plates, illustrations, or decorative ornaments (the opening bars on `p0002` and `p1002` are plain printer’s rules).
- Notable 18th-century typography to watch in Stage 2–4:
  - Long `ſ` throughout (watch `f↔s` in Stage 4).
  - Bottom-of-page catchwords and printer’s signatures (`VOL. I. B`, `C 3`, `VOL. II. B`, `K 2`, etc.) and drop-head running titles (`COLONEL ORMSBY.`) on `p0002` and `p1002` must be omitted.
  - Letter openings use a drop initial followed by full capitals (`AH`, `SINCE`, `YOUR`, `AM`, `TWO`) and small-caps salutations (`D<sc>ear</sc> O<sc>rmsby</sc>!`).
  - Unnumbered letters/notes (`The Answer.`, `Billet from Colonel Ormsby.`, `Another Billet.`, `Billet of Answer.`) appear between numbered Letters I–XCIV.
  - Dashes appear both as solid em dashes (`—`) and as triple-hyphens (`---`, e.g., `p0100`, `p0180`) representing em dashes; running quotation marks down the left margin on quoted speeches/extracts (e.g., `p1052`, `p1087`, `p1196`).
  - Embedded English, Italian (Guarini on `p1053`, plus `p1056`, `p1067`, `p1072`), and French (`p1054`) verse; footnotes (`p0174`) and asterisk editorial note (`p1210`); anonymized names printed with asterisks (`****`).
  - Already spotted printed typo on `p0180` (`tnat` for `that`) — drafters transcribe as printed; mark `[[corr]]` in Stage 4.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (ingest & scan check) | 2026-12-07 | worker (`ormsby`) | 403 (`p0000`–`p0184`, `p1000`–`p1217`) | Clean pass; 11 Drive parts cached; 17 draft batches prepared |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
