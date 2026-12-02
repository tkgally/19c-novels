# Farnorth — Theo Kennedy (1866)

IA: `farnorth01kenn`, `farnorth02kenn`, `farnorth03kenn` (University of Illinois Urbana-Champaign; 1,004 prepared leaves: 346 + 332 + 326).
Eligibility: checked 2026-12-01, re-checked 2026-12-02: original English novel (London: Chapman and Hall, 1866, 3 vols., by Theo. [Theodora] Kennedy, later Colquhoun, 1826–1894); complete 500 ppi UIUC scans with `_jp2.zip` for all 3 volumes; no free digital reading edition elsewhere; no post-1914 non-POD print edition.

## Status
Stage reached: Published v1 | Next step: None

## Page map
- **Volume I (`farnorth01kenn`, `p0000`–`p0345`, 346 leaves):** `p0000` platen (`Delete`/`false`) · `p0001` blind-stamped dark cloth cover (untitled) · `p0002` UIUC bookplate · `p0003`–`p0004` blank flyleaves · `p0005` title page (`cover.jpg`) · `p0006` verso Clowes imprint · `p0007` dedication (“Dedicated to Myles Kennedy, With the Affectionate Regards of the Writer.”) · `p0008` blank verso · `p0009`–`p0336` text pp. `[1]`–`328` (Ch. I–XXI, ending “END OF VOL. I.” + Clowes imprint) · `p0337`–`p0340` blank endpapers & back cover · `p0341`–`p0345` platen & color/white cards.
- **Volume II (`farnorth02kenn`, `p1000`–`p1331`, 332 leaves):** `p1000` platen · `p1001` front cover · `p1002` UIUC bookplate · `p1003`–`p1004` blank flyleaves · `p1005` Vol. II title page · `p1006` verso Clowes imprint · `p1007`–`p1321` text pp. `[1]`–`315` (Ch. I–XX, ending “END OF VOL. II.” + Clowes imprint) · `p1322`–`p1326` blank endpapers & back cover · `p1327`–`p1331` platen & color/white cards.
- **Volume III (`farnorth03kenn`, `p2000`–`p2325`, 326 leaves):** `p2000` platen · `p2001` front cover · `p2002` UIUC bookplate · `p2003`–`p2004` blank flyleaves · `p2005` Vol. III title page · `p2006` verso Clowes imprint · `p2007`–`p2053` text pp. `[1]`–`47` · `p2054`–`p2055` uncropped duplicate retakes of pp. `46`–`47` (`Delete`/`false`, omitted) · `p2056`–`p2315` text pp. `48`–`307` (Ch. I–XVIII + Conclusion, ending “THE END.” + Clowes imprint) · `p2316`–`p2320` blank endpapers & back cover · `p2321`–`p2325` platen & color/white cards.
- Transcribed range: `p0005-p0336,p1005-p1321,p2005-p2053,p2056-p2315` (`958` leaves incl. `1` blank verso `p0008`).
- Scan check: all 26 contact sheets (`sheet-01`–`sheet-26`) and 50+ full-size leaves visually verified 2026-12-02; problems: none (Vol. III `p2054`–`p2055` confirmed uncropped duplicates of `p2052`–`p2053`).

## Decisions
- Front cover `p0001` is blind-stamped dark cloth with no printed title; Vol. I title page `p0005` used as `images/cover.jpg`.
- No illustrations or decorative ornaments (plain/wavy typographic rules only).
- Combined 3-volume edition with Vol. II/III title pages & versos (`p1005`–`p1006`, `p2005`–`p2006`) preserved in JSON only (`reading: false`) and Volumes I–III grouped as `parts`.
- Applied 42 verified `[[corr]]` marks for unmistakable 1866 Clowes compositor typos (dropped/wrong letters, repeated words across line breaks, and stray/omitted quotes/periods); joined two unhyphenated page-break word splits (`p0104`–`p0105` `pro-phesied`, `p0272`–`p0273` `Far-north`); added 10 `keep_hyphens` entries; preserved all Northern/Yorkshire/Cumberland dialect and period spellings (`secresy`, `connexion`, `imposter`, `woking`, `teed`, `wär`, `sä`, `äde`) verbatim.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-02 | Gemini Pro | 899 direct + 59 `ocr_fallback.py` | 13 parallel Pro drafters; Drafter 04-06 fast-bailed at `p0096`–`p0097` (2 consecutive recitation blocks), routing `p0096`–`p0154` (59 pp.) to `ocr_fallback.py` (4 parallel Pro JSONL subagents, `0` skipped patches after fixing `p0102` and `p0148`); `check-draft` `958/958` complete, normalized |
| Second pass | 2026-12-02 | Gemini Flash | 958 | 13 parallel Flash verifiers; 13 corrections applied (`0` skipped; 5 markup, 4 words, 4 punctuation); `1` `[[cont]]` removal (`p2215`) confirmed indented on scan |
| Blind judge | 2026-12-02 | Gemini Pro | 8 spots on 8 pp. | 4 draft / 4 verified; all 8 spots + 54 additional preflight/drafter spots verified against scans by 2 Pro spot-checkers (confirming `p0170` `dutiful`, `p1054` `[[corr locke|locks]]`, `p2196` `[[corr thein|them]]`, `p2287` `imposter` + `<i>poor Mrs.</i>`, and closing `p0286` dash spacing) |
| Completeness diff | 2026-12-02 | `worddiff.py` | 958 (193,666 words) | Full 3-volume diff against IA `_djvu.txt`: `0` dropped lines or sentences |
| Blind audit | 2026-12-02 | Gemini Pro | 7 (`p0026`, `p0119`, `p0143`, `p1017`, `p1167`, `p2218`, `p2272`) | Includes 2 fallback pages (`p0119`, `p0143`); `35/35` (`100%`) planted-error recall, `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-02 | `preflight PASS: farnorth-kennedy v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, folios 3, accents 16, rare-forms 8, serial-commas 3, catchwords 2 — tools@1d6b5e4b 2026-12-02` | `35/35` (`100%`) over 7 pp. (incl. 2 fallback), `0` real errors | First publication (30th novel on shelf; 65 reading divisions, 42 `[[corr]]` marks, carousel thumbnail added) |
