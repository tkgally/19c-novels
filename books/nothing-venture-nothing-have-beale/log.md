# Nothing Venture, Nothing Have: A Novel — Anne Beale (1864)

## Source & Eligibility
- Slug: `nothing-venture-nothing-have-beale`
- Title: *Nothing Venture, Nothing Have: A Novel*
- Author: Anne Beale (1816–1900)
- Imprint: London: Richard Bentley, New Burlington Street, 1864. In three volumes.
- Printer: London: Printed by William Clowes and Sons, Stamford Street and Charing Cross.
- IA items (Harry Ransom Center, University of Texas at Austin, Wolff collection, 360 ppi):
  - Vol. I: `nothingventureno00beal` — 330 leaves (`p0000`–`p0329`, offset 0), `addToAccessFormats="false"`: `[0, 329]`
  - Vol. II: `nothingventureno00beal_0` — 328 leaves (`p1000`–`p1327`, offset 1000), `addToAccessFormats="false"`: `[0, 327]`
  - Vol. III: `nothingventureno00beal_1` — 320 leaves (`p2000`–`p2319`, offset 2000), `addToAccessFormats="false"`: `[0, 319]`
- Duplicate check (2027-01-01): `tools/check_duplicate.py --ia nothingventureno00beal nothingventureno00beal_0 nothingventureno00beal_1` → **PASS** (0 matches ≥ 10.0% across 416 published novels; highest: `phoebe-owings` at 0.01%, 4/53,015 shared 8-word sequences).

## Leaf / Page Map
All 25 contact sheets (`sheet-01.jpg`–`sheet-25.jpg`) and 16 full-size leaves across all three volumes inspected. Uniform image height 1800 px across all 978 leaves (width 1032–1119 px text leaves, 1200 px colour cards/covers). Clean, complete, legible text throughout; no illustrations beyond the Richard Bentley publisher roundel on each volume title page.

### Volume I (`p0000`–`p0329`, 330 leaves)
- `p0000`: colour card / camera rig (IA hidden leaf 0)
- `p0001`: pastedown / marbled endpaper / front board
- `p0002`–`p0003`: blank
- `p0004`: IA digitization card (2025)
- `p0005`–`p0006`: blank
- `p0007`: Title page (Vol. I) — also used for `images/cover.jpg` (1433×2465 full colour resized to 813×1400)
- `p0008`: Printer imprint (William Clowes and Sons)
- `p0009`–`p0010`: Contents (Chapters I–XXII)
- `p0011`–`p0321`: Body text, pp. [1]–311 (ends `END OF VOL. I.`)
- `p0322`: End printer colophon (prints `CHARING CRGSS.`)
- `p0323`–`p0328`: blank / endpapers
- `p0329`: back cover / camera rig (IA hidden leaf 329)

### Volume II (`p1000`–`p1327`, 328 leaves)
- `p1000`: colour card / camera rig (IA hidden leaf 0)
- `p1001`–`p1002`: endpaper / blank
- `p1003`: IA digitization card (2025)
- `p1004`–`p1006`: blank
- `p1007`: Title page (Vol. II)
- `p1008`: Printer imprint (William Clowes and Sons)
- `p1009`–`p1010`: Contents (Chapters I–XVII)
- `p1011`–`p1320`: Body text, pp. [1]–310 (ends `END OF VOL. II.`, with printer colophon at foot of p. 310)
- `p1321`–`p1326`: blank / endpapers
- `p1327`: back cover / camera rig (IA hidden leaf 327)

### Volume III (`p2000`–`p2319`, 320 leaves)
- `p2000`: colour card / camera rig (IA hidden leaf 0)
- `p2001`–`p2004`: endpapers / blank
- `p2005`: IA digitization card (2025)
- `p2006`: blank
- `p2007`: Title page (Vol. III)
- `p2008`: Printer imprint (William Clowes and Sons)
- `p2009`–`p2010`: Contents (Chapters I–XVII)
- `p2011`–`p2311`: Body text, pp. [1]–301 (ends `THE END.`)
- `p2312`: End printer colophon (William Clowes and Sons)
- `p2313`–`p2318`: blank / endpapers
- `p2319`: back cover / camera rig (IA hidden leaf 319)

### Pages to transcribe
- Vol. I: `p0007-p0322` (316 pages)
- Vol. II: `p1007-p1320` (314 pages)
- Vol. III: `p2007-p2312` (306 pages)
- Total: **936 pages**

## Pipeline Results
- **Stage 1 (Fetch, prep, inspect, Drive cache)**:
  - Duplicate check: `check_duplicate.py` PASS (0 matches ≥ 10.0% across 416 published novels; highest: `phoebe-owings` at 0.01%).
  - Drive cache: 23 parts (180.8 MB) uploaded to subfolder `1McCcFFcSgst_TOPjRyxtGzB-n0L6pmFV`.
  - Images: `images/cover.jpg` (813×1400, Vol. I title page `p0007`), `images/p0007-1.jpg` (500×516), `images/p1007-1.jpg` (500×506), `images/p2007-1.jpg` (500×492) — Richard Bentley publisher roundels on each volume title page.
- **Stage 2 (Draft with Pro)**:
  - 936/936 pages (`p0007-p0322`, `p1007-p1320`, `p2007-p2312`), 38 batches, 0 blanks, 0 refusals.
  - `normalize.py`: 531 files changed.
- **Stage 3 (Verify with Flash + Review + Blind Judge with Pro)**:
  - Flash verify: 936/936 pages, 16 corrections applied (`markup: 4, words: 6, punctuation: 6`), 1 skipped (`p1280`: already normalized to `that she’ve reelly`), 0 length outliers.
  - Blind A/B Pro judge: 12 spots on 11 pages (`verified: 11, draft: 1`).
  - Magnified crop checks on all judged spots + `p1165` (`[[cont]]`) + `p2052` (`to a certain extent`):
    - Kept `her` (`p2125`), `—` (`p1122`), `[[cont]]` (`p1165`).
    - Reverted Flash ink-speck/italic hallucinations: `p1082` (`Nux, he`), `p1222` (`pardon`), `p1226` (`Aline`), `p2046` (`ambitious`), `p2052` (plain roman `to a certain extent`), `p2233` (`morning of`), `p2255` (`we shall be!”`).
    - Marked compositor errors: `p1128` (`[[corr Kezia..|Kezia.]]`), `p1279` (`[[corr ed|bed]]`).
- **Stage 4 (Structure, typos, worddiff, preflight)**:
  - Additional confirmed printer typos marked: `p0011` (`[[corr ou|out]]`), `p0322` (`[[corr CRGSS.|CROSS.]]`), `p1096` (`[[corr auxiety|anxiety]]`), `p1106` (`[[corr Squoire,”|Squoire,]]`, `[[corr ha|had]]`), `p2051` (`[[corr him. the|him, the]]`).
  - Removed duplicate `# Contents.` headings on `p0010` and `p1010`; set `reading: false` on Vol. I Contents (`p0009`) and Vols. II/III front matter (`p1007`–`p1009`, `p2007`–`p2009`).
  - `worddiff.py`:
    - Vol. I (`p0`): `djvu=65722 ours=64353 flagged=26` (0 dropped body lines)
    - Vol. II (`p1`): `djvu=60144 ours=58660 flagged=68` (0 dropped body lines)
    - Vol. III (`p2`): `djvu=57364 ours=55758 flagged=31` (0 dropped body lines)
  - Preflight: `preflight PASS: nothing-venture-nothing-have-beale v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, folios 4, quote-balance 13, contents 4, drop-head-title 3, verse-joins 1, accents 5, rare-forms 4, serial-commas 2, missing-stop 4, catchwords 1 — tools@d60274004 2027-01-01`
