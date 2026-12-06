# Castaway — work log

- **Slug:** `castaway-yates`
- **Author:** Edmund Yates (1831–1894)
- **Edition:** London: Chapman and Hall, 1872, 3 vols. (first edition)
- **IA items:** `castawaynovel01yate` (Vol. I, 296 leaves), `castawaynovel02yate` (Vol. II, 318 leaves), `castawaynovel03yate` (Vol. III, 332 leaves)

## Status

- **Stage 1 (Get, Inspect, Cache):** complete (2026-12-02). All 24 contact sheets and 81 full-size leaves visually verified (`p2016`–`p2017` confirmed as defective blurry/uncropped duplicate scans of Vol. III pp. 8–9, cleanly re-scanned on `p2018`–`p2019`). 17 zip parts cached in Drive subfolder `castaway-yates` (`1-IltRg_U2vHBAE54yrnIyd47MPBJzDrb`).
- **Stage 2 (Draft):** complete (2026-12-02). 899/899 leaves drafted and normalized (`275` Gemini Pro direct + `624` via `ocr_fallback.py` with `0` skipped patches).
- **Stage 3 (Verify & Judge):** complete (2026-12-02). Independent Gemini Flash second pass on all 899 leaves (`32` corrections applied, `0` skipped; `1` `[[cont]]` addition on `p1298` verified on scan). Blind Gemini Pro judge on `23` spots across `23` pages (`7` draft, `16` verified, `0` neither).
- **Stage 4 (Structure, Crops, Preflight):** complete (2026-12-02). `worddiff.py` across 154,068 words confirmed `0` dropped lines. 20 magnified 2× scan crops inspected (overturning 5 blind judge picks on `p0151`/`p1022`/`p1168`/`p2228`/`p2233`, fixing `p0084`/`p0141`/`p1153`, confirming `p1135` `tanks`, `p1307` `sender`, `p2256` `pieced`, and marking `24` unmistakable printer’s errors with `[[corr]]` so `quote-balance` and `lowercase-after-stop` are `0`); 9 `keep_hyphens` added; Vol. I title page (`p0007`), dedication (`p0009`), and cipher key (`p2036`) spot-read word-for-word; Vol. II/III printed Contents marked `reading: false`.
- **Stage 5 (Audit & Publish):** complete (2026-12-02). Blind Gemini Pro sampled audit across 6 random pages (`p0130`, `p1278`, `p2075`, `p2153`, `p2190`, `p2319`, incl. 3 fallback pages): `30/30` planted errors found (`100%` recall), `0` candidates, `0` real errors. Final `preflight.py`: `PASS — 0 to fix, 0 waived — tools@8e512c42 2026-12-02`. Published as `books/castaway-yates` v1 with carousel thumbnail (`title`).

## Leaf / page map

- **Volume I (`p0000`–`p0295`, 296 leaves):**
  - `p0000`: platen/spine edge (`Delete`)
  - `p0001`: front cover (blind-stamped dark cloth, untitled)
  - `p0002`–`p0004`: UIUC bookplate pastedown, IA digitization slip, blank flyleaf verso
  - `p0005`–`p0006`: half-title (`CASTAWAY.`) and printer’s imprint (`ROBSON AND SONS`)
  - `p0007`–`p0008`: Vol. I title page (`p0007`, used as `cover.jpg`) and blank verso
  - `p0009`–`p0010`: dedication (`TO SHIRLEY BROOKS.`) and blank verso
  - `p0011`–`p0012`: `CONTENTS OF VOL. I.` and blank verso
  - `p0013`–`p0070`: Prologue, Ch. I–IV (pp. [1]–58, `END OF THE PROLOGUE.`)
  - `p0071`–`p0284`: Book the First, Ch. I–X (pp. [59]–272, `END OF BOOK THE FIRST.`)
  - `p0285`–`p0295`: blank rear flyleaves, back cover, calibration cards
- **Volume II (`p1000`–`p1317`, 318 leaves):**
  - `p1000`–`p1004`: platen, front cover, UIUC bookplate, blank flyleaf
  - `p1005`–`p1006`: half-title and printer’s imprint
  - `p1007`–`p1008`: Vol. II title page and blank verso
  - `p1009`–`p1010`: `CONTENTS OF VOL. II.` and blank verso (with IA slip)
  - `p1011`–`p1308`: Book the Second, Ch. I–XII (pp. [1]–298, `END OF BOOK THE SECOND.`)
  - `p1309`–`p1317`: blank rear flyleaves, back cover, calibration cards
- **Volume III (`p2000`–`p2331`, 332 leaves):**
  - `p2000`–`p2004`: platen, front cover, UIUC bookplate, IA slip, blank flyleaf (no half-title)
  - `p2005`–`p2006`: Vol. III title page and printer’s imprint
  - `p2007`–`p2008`: `CONTENTS OF VOL. III.` and blank verso
  - `p2009`–`p2015`: Book the Third, Ch. I opening, pp. [1]–7
  - `p2016`–`p2017`: defective uncropped/blurry duplicate scans of pp. 8–9 (`Delete` in `_scandata.xml`) — omitted
  - `p2018`–`p2321`: Book the Third, pp. 8–311 (Ch. I cont.–Ch. XIII, `THE END.`)
  - `p2322`–`p2331`: blank rear flyleaves, back cover, calibration cards

- **Transcribed leaf range (899 leaves):** `p0005`–`p0284` (280), `p1005`–`p1308` (304), `p2005`–`p2015` (11), `p2018`–`p2321` (304).

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 2 | 2026-12-06 | `preflight PASS: castaway-yates v2 — 0 to fix, 0 waived; to look at: hyphen-joins 11, folios 2, accents 1, rare-forms 4, serial-commas 5, catchwords 6 — tools@91d8c5d5 2026-12-06` | Quality audit #1 (`data/audits.json`) | Quality audit #1 (`audit-001`): removed spurious `[[corr ”|’]]` on `p2152` (scan prints single quote `’`). |
