# Professions: A Novel — work log

- **Slug:** `professions-tayleure`
- **Author:** Floyd Tayleure
- **Edition:** London: Thomas Cautley Newby, 1852, 3 vols. (first edition)
- **IA items:** `professionsnovel01tayl` (Vol. I, 370 leaves), `professionsnovel02tayl` (Vol. II, 356 leaves), `professionsnovel03tayl` (Vol. III, 326 leaves)

## Status

- **Stage 1 (Get, Inspect, Cache):** complete (2026-12-02). All 27 contact sheets and 80 full-size leaves visually verified. 22 zip parts cached in Drive subfolder `professions-tayleure` (`1W6C6lVWPC4YwOCHFuJsoswyWUnqU0s-w`).
- **Stage 2 (Draft):** complete (2026-12-02). 994/994 leaves drafted directly by Gemini Pro (`0` recitation blocks, `0` fallback pages) and normalized.
- **Stage 3 (Verify & Judge):** complete (2026-12-02). Independent Gemini Flash second pass applied 14 corrections (`0` skipped; 5 words, 6 punctuation, 3 markup). Both `[[cont]]` changes inspected on scans (`p2240` confirmed flush-left; `p0187` restored as flush-left continuation of Brown’s speech from `p0186`). Fresh blind Gemini Pro judge decided 11 spots on 11 pages (`3` draft / `8` verified / `0` `neither`).
- **Stage 4 (Check, Crops, Metadata):** complete (2026-12-02). `worddiff.py` across all 3 volumes (147,510 words) confirmed `0` dropped lines. Magnified 2× crops and full-scan checks verified `p0278` `gaped`, `p1140` `banded`, `p0200` `party. and`, `p1290` `maid. and`, `p2047` `Prince B’s. ball`, `p2235` `to night.`, and `p0007` Vol. I title page. Marked 72 unmistakable 1852 Newby printer’s errors with `[[corr]]` (reducing `quote-balance` from 38 to 6 legitimate multi-paragraph quoted letters, `misprints` to `0`, and `lowercase-after-stop` to 1 genuine `B’s. ball`).
- **Stage 5 (Audit & Publish):** complete (2026-12-02). Fresh Gemini Pro blind sampled audit across 6 pages (`p0297`, `p1091`, `p1325`, `p2048`, `p2060`, `p2181`): `30/30` (`100%`) recall, `1` candidate (`p1091` wrong-sort numeral `1` for `I` in `“1 wish, Frank,`, verified on scan and marked `[[corr 1|I]]`; `1` real error, `1` fixed).
- **Preflight stamp:** `preflight PASS: professions-tayleure v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, folios 4, quote-balance 6, rare-forms 3, serial-commas 3, missing-stop 2, lowercase-after-stop 1, catchwords 1 — tools@3ff6fcfc 2026-12-02` (W3C `epubcheck`: 0 fatals / 0 errors / 0 warnings; LibreOffice ODT conversion: ok).
- **Published:** v1 on 2026-12-02 (`books/professions-tayleure`, 29th published novel; carousel thumbnail `site/carousel/professions-tayleure.jpg` from Vol. I title page).

## Leaf / page map

- **Volume I (`p0000`–`p0369`, 370 leaves):**
  - `p0000`–`p0006`: platen, blind-stamped cloth cover, UIUC bookplate, blank flyleaf, front publisher’s ads (`p0005`–`p0006`)
  - `p0007`–`p0008`: Vol. I title page (`p0007`, used as `cover.jpg`) and blank verso (IA slip)
  - `p0009`–`p0107`: Ch. I–VI (pp. [1]–99)
  - `p0108`–`p0109`: blurry finger-obscured duplicate scans of pp. 98–99 (`Delete`) — omitted
  - `p0110`–`p0191`: pp. 100–181 (Ch. VII–XI)
  - `p0192`–`p0193`: blurry duplicate scans of pp. 182–183 (`Delete`) — omitted
  - `p0194`–`p0229`: pp. 182–217 (Ch. XII–XIV opening)
  - `p0230`–`p0231`: motion-blurred duplicate scans of pp. 218–219 (`Delete`) — omitted
  - `p0232`–`p0309`: pp. 218–295 (Ch. XIV cont.–Ch. XVIII opening)
  - `p0310`–`p0311`: hand-obscured duplicate scans of pp. 296–297 (`Delete`) — omitted
  - `p0312`–`p0360`: pp. 296–344 (Ch. XVIII cont.–Ch. XX, `END OF VOL. I.`)
  - `p0361`–`p0369`: blank rear leaves, back cover, calibration cards
- **Volume II (`p1000`–`p1355`, 356 leaves):**
  - `p1000`–`p1006`: platen, front cover, UIUC bookplate, flyleaf, front publisher’s ads (`p1005`–`p1006`)
  - `p1007`–`p1008`: Vol. II title page and blank verso (IA slip)
  - `p1009`–`p1127`: Ch. I–VI (pp. [1]–119)
  - `p1128`–`p1129`: uncropped duplicate scans of pp. 120–121 (`Delete`) — omitted
  - `p1130`–`p1346`: pp. 120–336 (Ch. VII–XIV, `END OF VOL. II.`)
  - `p1347`–`p1355`: blank rear leaves, back cover, calibration cards, rear ad leaf
- **Volume III (`p2000`–`p2325`, 326 leaves):**
  - `p2000`–`p2006`: platen, front cover, UIUC bookplate, flyleaf, IA slip, front publisher’s ads (`p2005`–`p2006`)
  - `p2007`–`p2008`: Vol. III title page and blank verso
  - `p2009`–`p2316`: Ch. I–XIII (pp. [1]–308, `THE END.`)
  - `p2317`–`p2325`: blank rear leaves, back cover, calibration cards

- **Transcribed leaf range (994 leaves):** `p0007`–`p0107`, `p0110`–`p0191`, `p0194`–`p0229`, `p0232`–`p0309`, `p0312`–`p0360` (346); `p1007`–`p1127`, `p1130`–`p1346` (338); `p2007`–`p2316` (310).
