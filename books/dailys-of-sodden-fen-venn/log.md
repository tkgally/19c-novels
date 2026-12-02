# The Dailys of Sodden Fen — work log

- **Slug:** `dailys-of-sodden-fen-venn`
- **Author:** Susannah C. Venn (1843–1931; published anonymously as “By the author of ‘Four Crotchets to a Bar,’ etc.”)
- **Edition:** London: Richard Bentley and Son, 1884, 3 vols. (first edition)
- **IA items:** `dailysofsoddenfe01venn` (Vol. I, 330 leaves), `dailysofsoddenfe02venn` (Vol. II, 310 leaves), `dailysofsoddenfe03venn` (Vol. III, 336 leaves)

## Status

- **Stage 1 (Get, Inspect, Cache):** complete (2026-12-02). All 25 contact sheets and 90+ full-size leaves visually verified (`p0120`–`p0121`, `p0230`–`p0231`, `p2296`–`p2297` confirmed as defective/uncropped duplicates of clean adjacent leaves). 21 zip parts cached in Drive subfolder `dailys-of-sodden-fen-venn` (`1CQWEXP6HoJzBe3dt_cuBWQc1yWD8OKRM`).
- **Stage 2 (Draft):** complete (2026-12-02). 921/921 leaves drafted and normalized (`172` Gemini Pro direct + `749` via `ocr_fallback.py` with `0` skipped patches after fixing 3 `.corr` mismatches).
- **Stage 3 (Verify & Judge):** complete (2026-12-02). Independent Gemini Flash second pass on all 921 leaves (`20` corrections applied, `0` real skipped; all `3` `[[cont]]` additions `p0236`/`p2121`/`p2165` verified flush-left on scans). Blind Gemini Pro judge on `13` spots across `12` pages (`5` draft, `8` verified, `0` neither).
- **Stage 4 (Structure, Crops, Preflight):** complete (2026-12-02). `worddiff.py` across 139,656 words confirmed `0` dropped lines. Scan checks harmonized drop-cap full-cap chapter openings on `p1182` (`MR. SMITH`) and `p2176` (`THE Vicarage`), removed drop-head title on `p2009`, marked `15` unmistakable printer’s errors with `[[corr]]` (clearing `quote-balance` to `0`), added `6` `keep_hyphens`, and verified all `10` `rare-forms` as genuine English words in context.
- **Stage 5 (Audit & Publish):** complete (2026-12-02). Blind Gemini Pro sampled audit across 6 random pages (`p0258`, `p1018`, `p1053`, `p2058`, `p2132`, `p2180`, incl. 5 fallback pages): `30/30` planted errors found (`100%` recall), `0` candidates, `0` real errors. Final `preflight.py`: `PASS — 0 to fix, 0 waived — tools@60e3c74b 2026-12-02`. Published as `books/dailys-of-sodden-fen-venn` v1 with carousel thumbnail (`title`).

## Leaf / page map

- **Volume I (`p0000`–`p0329`, 330 leaves):**
  - `p0000`–`p0008`: platen, blind-stamped cloth front cover, UIUC bookplate, front flyleaves with pasted 1884 newspaper reviews
  - `p0009`–`p0010`: Vol. I title page (`p0009`, used as `cover.jpg`) and blank verso (with pasted review clipping ignored)
  - `p0011`–`p0012`: `CONTENTS OF VOL. I.` and blank verso (owner signature ignored)
  - `p0013`–`p0119`: Introductory + Ch. I–III (pp. [1]–107)
  - `p0120`–`p0121`: blurry hand-obscured duplicate scans of pp. 106–107 (`Delete`) — omitted
  - `p0122`–`p0229`: pp. 108–215 (Ch. III cont.–Ch. VI)
  - `p0230`–`p0231`: blurry hand-turning duplicate scans of pp. 214–215 (`Delete`) — omitted
  - `p0232`–`p0319`: pp. 216–303 (Ch. VI cont.–Ch. VIII, `END OF VOL. I.`)
  - `p0320`–`p0329`: blank verso, rear endpapers, back cover, calibration cards
- **Volume II (`p1000`–`p1309`, 310 leaves):**
  - `p1000`–`p1004`: platen, front cover, UIUC bookplate, blank endpapers
  - `p1005`–`p1006`: Vol. II title page and blank verso (IA slip)
  - `p1007`–`p1008`: `CONTENTS OF VOL. II.` and blank verso
  - `p1009`–`p1300`: Ch. I–X (pp. [1]–292, `END OF VOL. II.`)
  - `p1301`–`p1309`: rear endpapers, back cover, calibration cards
- **Volume III (`p2000`–`p2335`, 336 leaves):**
  - `p2000`–`p2004`: platen, front cover, UIUC bookplate, blank endpapers
  - `p2005`–`p2006`: Vol. III title page and blank verso (IA slip)
  - `p2007`–`p2008`: `CONTENTS OF VOL. III.` (prints `HAPTER`) and blank verso
  - `p2009`–`p2295`: Ch. I–X (pp. [1]–287)
  - `p2296`–`p2297`: uncropped duplicate scans of pp. 286–287 (`Delete`) — omitted
  - `p2298`–`p2324`: pp. 288–314 (Ch. X cont.–Ch. XI, `THE END.`)
  - `p2325`–`p2335`: 1-page *Temple Bar Magazine* ad (`p2325`), blank verso, rear endpapers, back cover, calibration cards

- **Transcribed leaf range (921 leaves):** `p0009`–`p0119`, `p0122`–`p0229`, `p0232`–`p0319` (307); `p1005`–`p1300` (296); `p2005`–`p2295`, `p2298`–`p2324` (318).
