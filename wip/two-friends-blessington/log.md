# The Two Friends — Marguerite, Countess of Blessington (1835)

IA: Vol. I `twofriendsnovel00bles` (302 leaves), Vol. II `twofriendsnovel00bles_0` (274 leaves), Vol. III `twofriendsnovel00bles_1` (290 leaves); 866 leaves total (Harry Ransom Center, University of Texas at Austin, digitized by IA in 2025).
Eligibility: checked 2026-12-15 (see `data/queue.json`): original English novel published in 1835 (London: Saunders and Otley, 3 vols.); complete crisp 2025 IA scans for all three volumes; no free digital reading edition elsewhere; no post-1914 reset print edition; author (1789–1849) died >70 years ago.

## Status
Stage reached: Stage 1 complete (IA fetch, working leaves, Drive cache, scan check, cover crop, initial `book.json` and `log.md`) | Next step: Stage 2 draft (`ocr_batch.py prepare-draft` on `--pages p0009,p0011,p0013-p0294,p1005,p1007-p1266,p2005,p2007-p2283`, 823 leaves).

## Page map
- **Volume I (`twofriendsnovel00bles`, offset 0, `p0000`–`p0301`, `hidden_leaves: [0, 301]`):**
  - `p0000` colour card (hidden) · `p0001` plain front cover (untitled) · `p0002` inside front cover / bookplate (`N. Thistlethwayte`)
  - `p0003`–`p0006` bound-in Saunders & Otley publisher’s advertisements (omitted)
  - `p0007` IA digitization notice · `p0008` blank verso
  - `p0009` half-title (`THE TWO FRIENDS. / VOL. I.`) · `p0010` blank verso
  - `p0011` title page (`VOL. I.`, London: Saunders and Otley, Conduit Street, 1835) · `p0012` blank verso
  - `p0013`–`p0294` body text, pp. [1]–282 (Chs. I–XVII, ending `END OF VOL. I.` + printer imprint `E. LOWE, PLAYHOUSE YARD, BLACKFRIARS.`)
  - `p0295`–`p0296` Saunders & Otley publisher’s advertisements (omitted) · `p0297`–`p0299` blank endpapers · `p0300` back cover · `p0301` colour card (hidden)
- **Volume II (`twofriendsnovel00bles_0`, offset 1000, `p1000`–`p1273`, `hidden_leaves: [0, 273]`):**
  - `p1000` colour card (hidden) · `p1001` plain front cover · `p1002` inside front cover / bookplate
  - `p1003` IA digitization notice · `p1004` blank verso
  - `p1005` half-title (`THE TWO FRIENDS. / VOL. II.`) · `p1006` blank verso
  - `p1007` title page (`VOL. II.`) · `p1008` title verso printer imprint (`E. LOWE, PRINTER, PLAYHOUSE YARD, BLACKFRIARS.`)
  - `p1009`–`p1266` body text, pp. [1]–258 (Chs. I–XIV, ending `END OF VOL. II.` + printer imprint)
  - `p1267`–`p1268` Saunders & Otley publisher’s advertisements (omitted) · `p1269`–`p1271` blank endpapers · `p1272` back cover · `p1273` colour card (hidden)
- **Volume III (`twofriendsnovel00bles_1`, offset 2000, `p2000`–`p2289`, `hidden_leaves: [0, 289]`):**
  - `p2000` colour card (hidden) · `p2001` plain front cover · `p2002` inside front cover / bookplate
  - `p2003`–`p2004` blank flyleaf
  - `p2005` half-title (`THE TWO FRIENDS. / VOL. III.`) · `p2006` IA digitization notice (verso of half-title)
  - `p2007` title page (`VOL. III.`) · `p2008` title verso printer imprint (`IBOTSON AND PALMER, PRINTERS, SAVOY STREET, STRAND.`)
  - `p2009`–`p2283` body text, pp. [1]–275 (Chs. I–XVII, ending `THE END.` + printer imprint; note duplicate `CHAPTER VI.` on `p2087` p. 79 and `p2117` p. 109)
  - `p2284`–`p2287` blank endpapers · `p2288` back cover · `p2289` colour card (hidden)

**Stage 2 `--pages` range:** `p0009,p0011,p0013-p0294,p1005,p1007-p1266,p2005,p2007-p2283` (823 leaves total: 284 Vol. I + 261 Vol. II + 278 Vol. III).

Scan check: all 22 contact sheets (`sheet-01.jpg`–`sheet-22.jpg`), 20 full-size leaves (`p0011`, `p0012`, `p0013`, `p0023`, `p0186`, `p0294`, `p1007`, `p1008`, `p1009`, `p1088`, `p1263`, `p1266`, `p2007`, `p2008`, `p2009`, `p2058`, `p2087`, `p2117`, `p2282`, `p2283`), `scandata.xml` pagination continuity, and PIL pixel-extent height scan across all 815 body leaves checked 2026-12-16; problems: none (zero missing, torn, duplicated, or clipped text pages; continuous pagination Vol. I pp. 1–282, Vol. II pp. 1–258, Vol. III pp. 1–275; no illustrations or ornaments).

## Decisions
- Front cover is plain untitled cloth/board, so `images/cover.jpg` (627×1000) is cropped from the full-colour Vol. I title page (`p0011`, box `0.02,0.07,0.97,0.96`, trimming the owner’s ink signature at top right) and visually verified.
- Drive cache uploaded to subfolder `two-friends-blessington` (`1mU_kaONTkT3_qK_HSLQa1CHbOO5U-DAn`, 12 zip parts, 867 files).
- Bound-in publisher’s advertisements (`p0003`–`p0006`, `p0295`–`p0296`, `p1267`–`p1268`), blank versos (`p0010`, `p0012`, `p1006`), and IA digitization notices (`p0007`, `p1003`, `p2006`) are omitted from Stage 2 transcription.
- In Volume III, both `p2087` (p. 79) and `p2117` (p. 109) are printed as `CHAPTER VI.` (followed by `CHAPTER VII.` on `p2129`, p. 121); preserve printed numbering.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-16 | — | 866 scanned / 823 to transcribe | 3 vols fetched, prepped (offsets 0/1000/2000), uploaded to Drive (`1mU_kaONTkT3_qK_HSLQa1CHbOO5U-DAn`), 22 sheets + 20 full-size leaves + PIL scan clean, `cover.jpg` cropped & verified. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
