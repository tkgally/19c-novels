# The Contrast: A Novel — Elizabeth Sarah Villa-Real Gooch (1795)

IA: `bim_eighteenth-century_the-contrast-a-novel-i_gooch-elizabeth-sarah-v_1795_1` (Vol. I, 216 leaves) and `bim_eighteenth-century_the-contrast-a-novel-i_gooch-elizabeth-sarah-v_1795_2` (Vol. II, 224 leaves) (British Library / Gale ECCO Eighteenth-Century scans, 800 ppi; 440 leaves total).
Eligibility: re-checked 2026-12-03: complete 800 ppi BL Eighteenth-Century scans of both volumes (`_jp2.zip`, 0 deletes, 0 hidden); 1795 English novel by Elizabeth Sarah Villa-Real Gooch (1757–1807); no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, OBP, CWW, or web search; no post-1914 non-POD print edition.

## Status
Stage reached: Published v1 | Next step: none.

## Page map
- **Vol. I (`p0000`–`p0215`, 216 leaves):** `p0000` half-title · `p0001` half-title verso publisher ad (*The Life of Mrs. Gooch*) · `p0002` title page · `p0003` blank verso (pencil shelfmark `*68-147 V. I`) · `p0004`–`p0212` body (printed pp. `[1]`–`209`, Chapters I–XVII, ending `END OF THE FIRST VOLUME.`) · `p0213`–`p0215` C. and G. Kearsley publisher ads.
- **Vol. II (`p1000`–`p1223`, 224 leaves):** `p1000` half-title · `p1001` blank verso · `p1002` title page · `p1003` blank verso (pencil shelfmark `*68-147 Vol. 2`) · `p1004`–`p1222` body (printed pp. `[1]`–`219`, Chapters I–XV, ending `THE END.`) · `p1223` C. and G. Kearsley publisher ad.
Scan check: all 11 contact sheets and 38 full-size leaves checked 2026-12-03; problems: none (0 missing, 0 duplicated, 0 clipped, 0 illegible).

## Decisions
- 1795 typography: long `ſ` normalized to `s`; omit bottom-right catchwords, printer’s signatures (`VOL. I. B`, `B 2`, etc.), running heads (`THE CONTRAST:` / `A NOVEL.`), and drop-head titles above Chap. I.
- Running left-margin quotation marks in quoted letters/speeches stripped per `notes/style.md`.
- Blank versos `p0003`, `p1001`, `p1003` transcribed as `[[blank]]` to preserve contiguous leaf numbering.
- Half-titles (`p0000`–`p0001`, `p1000`–`p1001`), Vol. II title page (`p1002`–`p1003`), and Kearsley publisher ads (`p0213`–`p0215`, `p1223`) kept in JSON only; Volumes I and II presented as Parts in the reading editions.
- Magnified 2×–5× scan crops verified all 9 drop-cap chapter openings (standardized to `<sc>`), confirmed `p1054`–`p1055` continuous 8-line poem (`[[cont]]` kept), fixed `p0214` `E<sc>legant</sc>`, dehyphenated `p1021` `all fascinating` to match `p0100`, restored `p0070` opening quote on `[[right]] “E<sc>dward</sc> G<sc>lencairn</sc>.”` (bringing `quote-balance` to 0), and marked 5 unmistakable 1795 printer’s errors with `[[corr]]` (`p0004` `Chap`, `p0174` `paroxsyms`, `p1028` `Colonel’s`, `p1136` `liis`, `p1191` `Mr,`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-03 | Gemini Pro (`pro`) + `ocr_fallback.py` | 440/440 | 335 Pro direct + 105 `ocr_fallback.py` (`0` skipped patches) after platform recitation filter |
| Second pass | 2026-12-03 | Gemini Flash (`flash`) | 440/440 | 12 parallel batches; 24 corrections applied, 0 skipped, 0 `[[cont]]` changes |
| Blind judge | 2026-12-03 | Gemini Pro (`pro`) | 19 spots / 13 pp. | All 19 spots settled and verified on 2×–5× scan crops (`p0214` `E<sc>legant</sc>`, `p1021` `all fascinating`) |
| Word diff & crops | 2026-12-03 | Gemini Pro (`pro`) | 440 | `worddiff.py` confirmed 0 dropped body lines across Vol. I & Vol. II; 5 `[[corr]]` marks; `openings`, `quote-balance`, `rare-forms` all `0` |
| Blind audit | 2026-12-03 | Gemini Pro (`pro`) | 7 (`--min-chars 450`, incl. fallback `p0122`) | `p0074`, `p0122`, `p0158`, `p0168`, `p0193`, `p0194`, `p1190`; `34/34` (100%) recall, 0 candidates, 0 real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-03 | `preflight PASS: contrast-gooch v1 — 0 to fix, 0 waived; to look at: hyphen-joins 14, joins 1, folios 1, verse-joins 1, accents 1, serial-commas 1, catchwords 1 — tools@dcabdf08 2026-12-03` | `34/34` (100%, 7 pp. incl. fallback `p0122`, 0 real errors) | First publication (48th novel; 2 vols combined; 35 reading divisions). |
