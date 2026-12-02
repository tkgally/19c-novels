# Farnorth — Theo Kennedy (1866)

IA: `farnorth01kenn`, `farnorth02kenn`, `farnorth03kenn` (University of Illinois Urbana-Champaign; 1,004 prepared leaves: 346 + 332 + 326).
Eligibility: checked 2026-12-01, re-checked 2026-12-02: original English novel (London: Chapman and Hall, 1866, 3 vols., by Theo. [Theodora] Kennedy, later Colquhoun, 1826–1894); complete 500 ppi UIUC scans with `_jp2.zip` for all 3 volumes; no free digital reading edition elsewhere; no post-1914 non-POD print edition.

## Status
Stage reached: Stage 2 draft complete (899 Pro direct + 59 `ocr_fallback.py`, 0 skipped patches) | Next step: Stage 3 second-pass verification (`Model: "flash"`)

## Page map
- **Volume I (`farnorth01kenn`, `p0000`–`p0345`, 346 leaves):** `p0000` platen (`Delete`/`false`) · `p0001` blind-stamped dark cloth cover (untitled) · `p0002` UIUC bookplate · `p0003`–`p0004` blank flyleaves · `p0005` title page (`cover.jpg`) · `p0006` verso Clowes imprint · `p0007` dedication (“Dedicated to Myles Kennedy, With the Affectionate Regards of the Writer.”) · `p0008` blank verso · `p0009`–`p0336` text pp. `[1]`–`328` (Ch. I–XXI, ending “END OF VOL. I.” + Clowes imprint) · `p0337`–`p0340` blank endpapers & back cover · `p0341`–`p0345` platen & color/white cards.
- **Volume II (`farnorth02kenn`, `p1000`–`p1331`, 332 leaves):** `p1000` platen · `p1001` front cover · `p1002` UIUC bookplate · `p1003`–`p1004` blank flyleaves · `p1005` Vol. II title page · `p1006` verso Clowes imprint · `p1007`–`p1321` text pp. `[1]`–`315` (Ch. I–XX, ending “END OF VOL. II.” + Clowes imprint) · `p1322`–`p1326` blank endpapers & back cover · `p1327`–`p1331` platen & color/white cards.
- **Volume III (`farnorth03kenn`, `p2000`–`p2325`, 326 leaves):** `p2000` platen · `p2001` front cover · `p2002` UIUC bookplate · `p2003`–`p2004` blank flyleaves · `p2005` Vol. III title page · `p2006` verso Clowes imprint · `p2007`–`p2053` text pp. `[1]`–`47` · `p2054`–`p2055` uncropped duplicate retakes of pp. `46`–`47` (`Delete`/`false`, omitted) · `p2056`–`p2315` text pp. `48`–`307` (Ch. I–XVIII + Conclusion, ending “THE END.” + Clowes imprint) · `p2316`–`p2320` blank endpapers & back cover · `p2321`–`p2325` platen & color/white cards.
- Transcribed range: `p0005-p0336,p1005-p1321,p2005-p2053,p2056-p2315` (`958` leaves incl. `1` blank verso `p0008`).
- Scan check: all 26 contact sheets (`sheet-01`–`sheet-26`) and 50+ full-size leaves visually verified 2026-12-02; problems: none (Vol. III `p2054`–`p2055` confirmed uncropped duplicates of `p2052`–`p2053`; Vol. I `p0250` p. 242 has printed `his reques` missing final `t` to mark with `[[corr]]`).

## Decisions
- Front cover `p0001` is blind-stamped dark cloth with no printed title; Vol. I title page `p0005` used as `images/cover.jpg`.
- No illustrations or decorative ornaments (plain/wavy typographic rules only).
- Combined 3-volume edition with Vol. II/III title pages & versos (`p1005`–`p1006`, `p2005`–`p2006`) preserved in JSON only (`reading: false`) and Volumes I–III grouped as `parts`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-02 | Gemini Pro | 899 direct + 59 `ocr_fallback.py` | 13 parallel Pro drafters; Drafter 04-06 fast-bailed at `p0096`–`p0097` (2 consecutive recitation blocks), routing `p0096`–`p0154` (59 pp.) to `ocr_fallback.py` (4 parallel Pro JSONL subagents, `0` skipped patches after fixing `p0102` and `p0148`); `check-draft` `958/958` complete, normalized |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
