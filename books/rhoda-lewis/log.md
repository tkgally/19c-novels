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

## Stage 2 (Pro draft)

- 51 batches (`batch-01.md`–`batch-51.md`), 1,264/1,264 leaves drafted directly by Gemini Pro (`missing=[]`, `refused=[]`, 0 blanks).
- `normalize.py wip/rhoda-lewis/draft`: 645 files changed.
- Checkpointed as `e71929c46`.

## Stage 3 (Flash verify + Review + Pro blind judge)

- 51 Flash verify batches (`batch-01.md`–`batch-51.md`), 1,264/1,264 pages written, 283 corrections applied (`words: 243, punctuation: 32, markup: 8`), 0 skipped, 0 length outliers.
- `normalize.py wip/rhoda-lewis/verify`: 0 files changed.
- Blind A/B Pro judge on 152 pages / 275 spots (`3/3` slices): `{'draft': 28, 'verified': 247}`; 36 items in `judge/report.txt`.
- Systematic surname verification: IA `_djvu.txt` across all three volumes has `Strictland=827`, `Strictand=1`, `Strickland=0`. Restored all 85 remaining `Strickland` model drifts in `wip/rhoda-lewis/pages/` (49 files) to `Strictland`.
- Unjudged items checked on scans: `p0103` (`[[cont]]` removed — confirmed flush left), `p2399` (`[[cont]]` removed — confirmed indented), `p0314` (`knows <i>that,</i>”` — confirmed), `p1337` (`<i>better engaged,</i>` — confirmed).
- Low/medium spots & compositor errors checked on scans and marked `[[corr]]` where confirmed: `p0107` (`undóne`), `p0148` (`bnt`), `p0214` (`bê`), `p1115` (`to-inorrow`), `p1174` (`arguinent`), `p1263` (`s ntimental`), `p1343` (`aud`), `p1416` (`Strictand`), `p2009` (`Byrhley`, 2x), `p2042` (`a tist`), `p2173` (`des rve`), `p2223` (`consciousess`), `p2237` (`imaginatiou`), `p2424` (`Soulkey`). Fixed `p2355` `unrseist-` → `unresist-`, removed stray `]` on `p1218` (`girl—my`, noted in `notes_on_text`), fixed `p0193`, `p0228`, `p1042`, `p1279` quote marks, removed drop-head `RHODA.` on `p1011`, `p1257`, `p2009`, fixed `## Chap. I.`/`## Chap. II.` on `p0011`/`p0023`.

## Stage 4 (worddiff & preflight)

- `worddiff.py`:
  - Vol. I (`p0`): `djvu=53987 ours=52976 flagged=3` (0 dropped body lines; bookplate/cover OCR & library stamp).
  - Vol. II (`p1`): `djvu=77423 ours=75910 flagged=7` (0 dropped body lines; `vol ii part i/ii` signatures & barcode OCR).
  - Vol. III (`p2`): `djvu=67838 ours=66391 flagged=2` (0 dropped body lines; title/endpaper OCR & library stamp).
- `[[corr]]` count: 16 across 14 pages.
- `preflight.py` stamp:
  `preflight PASS: rhoda-lewis v1 — 0 to fix, 0 waived; to look at: hyphen-joins 10, folios 4, quote-balance 19, accents 5, rare-forms 13, serial-commas 4, lowercase-after-stop 2, catchwords 2 — tools@d1aa31dc0 2027-01-01`
