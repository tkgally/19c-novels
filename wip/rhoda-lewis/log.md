# Rhoda: A Novel (`rhoda-lewis`)

Alethea Lewis (1749–1827), *Rhoda: A Novel*, Second Edition, in three volumes (Volume II bound in two separately paginated parts). London: Printed for Henry Colburn, Conduit Street; and G. and S. Robinson, Paternoster Row, 1816. Printer: W. Flint, Old Bailey, London.

## Sources

- Vol. I: `rhodanovel01lewi` (UIUC, 362 leaves, offset 0, `p0000`–`p0361`)
  - IA `_scandata.xml` `addToAccessFormats="false"` hidden leaves: `[0, 232, 233, 357, 358, 359, 360, 361]`
- Vol. II: `rhodanovel02lewi` (UIUC, 522 leaves, offset 1000, `p1000`–`p1521`)
  - IA `_scandata.xml` `addToAccessFormats="false"` hidden leaves: `[0, 517, 518, 519, 520, 521]`
- Vol. III: `rhodanovel03lewi` (UIUC, 446 leaves, offset 2000, `p2000`–`p2445`)
  - IA `_scandata.xml` `addToAccessFormats="false"` hidden leaves: `[0, 441, 442, 443, 444, 445]`

## Eligibility & duplicate check

- `python3 tools/check_duplicate.py --ia rhodanovel01lewi rhodanovel02lewi rhodanovel03lewi` -> PASS (0 matches >= 10.0% across 416 published novels; highest: `isabella-moore`, 0.01% = 20/153731 shared 8-word sequences).

## Complete leaf & page map

Inspected all 34 contact sheets (`sheet-01.jpg`–`sheet-34.jpg`) and 13 full-size leaves (`p0001`, `p0009`, `p0011`, `p0100`, `p0231`, `p0234`, `p0348`, `p1011`, `p1255`, `p1257`, `p1508`, `p2009`, `p2432`). All 1,330 working images are 970–1200 × 1800 px, zero dimension anomalies, clean modern-`s` letterpress, no catchwords, no illustrations/plates/ornaments.

### Volume I (`p0000`–`p0361`, 338 leaves to transcribe)
- `p0000`: scan padding (`Delete`/`false`)
- `p0001`: marbled front board (no title)
- `p0002`: library bookplate (`823 R346 1816 v.1`)
- `p0003`–`p0006`: blank endpapers
- `p0007`: IA digitization notice
- `p0008`: blank verso (show-through of title page)
- `p0009`: Title page (`RHODA: A NOVEL. ... Second Edition. ... VOL. I. ... 1816.`) — used as `images/cover.jpg`
- `p0010`: Printer’s imprint verso (`W. Flint, Printer, Old Bailey, London.`)
- `p0011`–`p0231`: Body text, pp. 1–221 (Chap. I–XIV; call number & pencil note in left margin of `p0011`)
- `p0232`–`p0233`: Blurred duplicate scans of pp. 220–221 (flagged `Delete`/`false` in IA scandata; omitted)
- `p0234`–`p0348`: Body text, pp. 222–336 (Chap. XIV–XIX, ends `END OF VOL. I.` + printer imprint)
- `p0349`–`p0361`: blank endpapers, back board, delete, color/white cards

### Volume II (`p1000`–`p1521`, 500 leaves to transcribe)
- `p1000`–`p1008`: padding, marbled board, bookplate, blank endpapers
- `p1009`: Title page (`VOL. II. PART I.`)
- `p1010`: Printer’s imprint verso
- `p1011`–`p1254`: Vol. II, Part I body text, pp. 1–244 (Chap. I–XIII, ends `END OF VOL. II. PART I.`)
- `p1255`: Title page (`VOL. II. PART II.`)
- `p1256`: Printer’s imprint verso
- `p1257`–`p1508`: Vol. II, Part II body text, pp. 1–252 (Chap. I–XVI, ends `END OF VOL. II. PART II.`)
- `p1509`–`p1521`: blank endpapers, back board, delete, color/white cards

### Volume III (`p2000`–`p2445`, 426 leaves to transcribe)
- `p2000`–`p2006`: padding, marbled board, bookplate, blank endpapers
- `p2007`: Title page (`VOL. III.`)
- `p2008`: Printer’s imprint verso
- `p2009`–`p2432`: Body text, pp. 1–424 (Chap. I–XXVI, ends `THE END.` + printer imprint)
- `p2433`–`p2445`: blank endpapers, back board, delete, color/white cards

**Total leaves to transcribe:** 338 + 500 + 426 = **1,264** (`p0009-p0231,p0234-p0348,p1009-p1508,p2007-p2432`).

## Images

- `images/cover.jpg` (550×900): Vol. I title page cropped from full-size colour leaf `p0009`. Marbled cover has no title; carousel kind: `title`.

## Stage 1 status

- Fetched, prepped, contact sheets & full-size leaves inspected, cover cropped.
- Packing & uploading to Google Drive (`19C Novels/rhoda-lewis`).
