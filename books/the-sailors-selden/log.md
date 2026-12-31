# The Sailors: A Novel — Catharine Selden (1800)

## Status
Stage 1 (prep & inspection) complete; ready for Stage 2 (`prepare-draft`).

## Source & Eligibility
- Author: Catharine Selden (title page reads: “By the AUTHORESS of COUNT DE SANTERRE, THE ENGLISH NUN, AND LINDOR.”)
- Imprint: Reading, printed by R. Snare and Co., and sold by Crosby and Letterman, Stationer’s-Court, Paternoster-Row, London, 1800.
- Volumes: 2 (combined into a single digital volume)
  - Vol. I: `bim_eighteenth-century_the-sailors-a-novel-in_selden-catharine_1800_1` (237 leaves, `p0000`–`p0236`, microfilm of Bodleian Library copy, `hidden_leaves: []`)
  - Vol. II: `bim_eighteenth-century_the-sailors-a-novel-in_selden-catharine_1800_2` (181 leaves, `p1000`–`p1180`, microfilm of Bodleian Library copy, `hidden_leaves: []`)
- Duplicate check (`tools/check_duplicate.py` on both `*_djvu.txt`): PASS — 0 matches ≥ 10.0% across 401 published novels (highest: `thelamont-anon`: 0.01%, 1/16325 shared 8-word sequences).

## Leaf / Page Map

### Volume I (`p0000`–`p0236`, offset 0)
- `p0000`: Half-title (`THE / SAILORS. / VOL. I.`)
- `p0001`: Blank verso (skip)
- `p0002`: Title page (`VOL. I.`, `1800.`) — also cropped for `images/cover.jpg` (559×1000 px)
- `p0003`: Blank verso (skip)
- `p0004`–`p0235`: Text pp. [5]–236 (`printed = leaf + 1`). Starts `CHAP. I.` on `p0004`, ends `END OF THE FIRST VOLUME.` on `p0235` (with Bodleian Library stamp).
- `p0236`: Blank leaf (skip)

### Volume II (`p1000`–`p1180`, offset 1000)
- `p1000`: Half-title (`THE / SAILORS. / VOL. II.`)
- `p1001`: Blank verso (skip)
- `p1002`: Title page (`VOL. II.`, `1800.`)
- `p1003`: Blank verso (skip)
- `p1004`–`p1179`: Text pp. [5]–180 (`printed = (leaf - 1000) + 1`). Starts `CHAP. I.` on `p1004`, ends `FINIS. / [Printed by Snare and Co. Minster-street, Reading.]` on `p1179` (with Bodleian Library stamp).
- `p1180`: Blank leaf (skip)

## Inspection & Typography Notes
- All 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), full-leaf blank/size/aspect check (418 leaves, 0 suspect blank/small, median aspect ratio 0.579, 0 outliers > 0.15), and 16 full-size leaves inspected (`p0000`, `p0002`, `p0004`, `p0005`, `p0014`, `p0019`, `p0104`, `p0215`, `p0235`, `p0236`, `p1000`, `p1002`, `p1004`, `p1005`, `p1026`, `p1179`, `p1180`).
- Volume order verified on actual title pages (`p0002` = VOL. I., `p1002` = VOL. II.).
- Both volumes are complete with continuous pagination and no missing, duplicated, torn, or clipped leaves.
- **1800 typography notes for drafters/proofreaders:**
  - **Long `ſ`** throughout both volumes — transcribe as modern `s` and watch for `f↔s` misreads in proper names and rare words (e.g. `Russelstown`, `Russels`, `Lord Russel`, `Hortensia`).
  - **Printed catchwords** at bottom-right of every text page (including `CHAP.` at chapter ends, e.g. `p0019`) — **omit**.
  - **Drop-head running titles** (`THE SAILORS.`) above `CHAP. I.` in both volumes — **omit**.
  - **Printer’s signatures** (`B`, `B3`, `K 3`, `VOL. II. B`, `D 2`, etc.) — **omit**.
  - **Running quotation marks** on letters (e.g. `p0104`).
  - **Microfilm fading:** `p0215` (Vol. I, p. 216) has a faint patch in the middle lines — still readable, double-check carefully during drafting/verification.
  - **French verse** on `p1026` (Vol. II, p. 27) has irregular 1800 accents — verify carefully on the scan.
- No illustrations or plates; only `images/cover.jpg` cropped from `p0002` (Vol. I title page).
- `_scandata.xml` `addToAccessFormats="false"` hidden leaves: none (`[]` for both volumes).

## Draft Ranges
- Vol. I: `p0002,p0004-p0235` (233 leaves; or include half-title `p0000` if desired)
- Vol. II: `p1000,p1002,p1004-p1179` (178 leaves)

## Stage 4: Verification, Spot-Reads & Preflight (2026-12-31)
- **Word count & files:** 414 page files (`p0002`, `p0003`–`p0235`, `p1000`–`p1179`, including 3 `[[blank]]` internal versos: `p0003`, `p1001`, `p1003`), **47,215 words** (excluding markup). 0 OCR fallback pages.
- **Judge & verify spot-checks (magnified scan crops):**
  - `p0004`: `A<sc>bout</sc>` verified (small caps after drop cap `A`).
  - `p0034`: `Eng-` verified (page-end hyphenated word before catchword `land.`).
  - `p0095`: `bé,` confirmed printed acute accent (wrong sort) → marked `[[corr bé|be]]`.
  - `p0102`→`p0103`→`p0104` and `p1043`→`p1044`: wrapped continuation pages of quoted letters in `<blockquote>…</blockquote>`.
  - `p0127`: `Ld,` confirmed printed comma → marked `Ld[[corr ,|.]]`.
  - `p0162`: `the. writing` confirmed printed baseline period → marked `the[[corr .|]] writing`.
  - `p0189`: removal of `[[cont]]` verified (indented paragraph).
  - `p0216`: removed erroneous mid-page `[[cont]]` after centered verse line.
  - `p1004`: `<i>of hope</i>` and `p1047`: `<i>him</i> too` verified on scans.
- **`[[corr]]` count:** **21** inline tags (20 distinct errors + 1 split period shift on `p0153`):
  - Vol. I: `p0005` (`accomodations`), `p0012` (`homwards`), `p0055` (`interruping`), `p0095` (`bé`), `p0110` (dittography `had ` repeated across `p0109`→`p0110`), `p0113` (`contined`), `p0124` (`geneous`), `p0127` (`Ld,`), `p0138` (`repled`), `p0153` (`Mrs` + `Davenant.` → 2 tags), `p0162` (`the.`), `p0187` (`interrnpted`), `p0229` (`retùrn`).
  - Vol. II: `p1008` (`dipleasure`), `p1017` (`mounful`), `p1038` (`enegy`), `p1056` (`conclnded`), `p1113` (`perceptibie`), `p1121` (`heautiful`), `p1178` (`aud`).
- **`f↔s` proper-name sweep:** 0 misreads across all 411 transcribed pages.
- **`worddiff.py`:**
  - Vol. I (`p0` vs `src-v1/*_djvu.txt`): `djvu=31098 ours=26883 flagged=63` — IA OCR noise from long `ſ`, running headers, catchwords, and signatures; long blocks spot-checked (`p0063` etc.) show **0 dropped lines/sentences**.
  - Vol. II (`p1` vs `src-v2/*_djvu.txt`): `djvu=23571 ours=20535 flagged=46` — same microfilm/long-`ſ` OCR noise; **0 dropped lines/sentences**.
- **Remaining `to look at` items (all benign):** `hyphen-joins 16`, `folios 1` (Vol. II restarts at p. 6 on `p1005`), `quote-balance 18` (multi-paragraph speeches/letters), `accents 5` (`p1026` French verse + `p0167` `Ré`), `rare-forms 3` (`p1026` French verse `addresse`, `ceil`, `accens`), `serial-commas 2` (two-item phrases in summary).
- **Preflight:** `PASS` (`epubcheck` 0/0/0, LibreOffice ODT ok).
