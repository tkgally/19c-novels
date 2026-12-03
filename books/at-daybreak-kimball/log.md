# At Daybreak: A Novel — Annie Lydia McPhail Kimball (1884)

IA: `atdaybreaknovel00kimb_0` (Boston Public Library; 330 leaves, 360 ppi).
Eligibility: re-checked 2026-12-03: complete Boston Public Library scan (`_jp2.zip`, 0 deletes, hidden `[0, 329]`); 1884 English novel published under the pseudonym “A. Stirling” (Annie Lydia McPhail Kimball); no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, OBP, CWW, or web search; no post-1914 non-POD print edition.

## Status
Stage reached: Published v1 | Next step: none.

## Page map
`p0000` front colour target · `p0001` gilt-stamped dark cloth front cover · `p0002`–`p0006` front endpapers & blank flyleaves (Houghton Mifflin Reference Library stamp on `p0003`) · `p0007` title page (`[1]`) · `p0008` copyright verso (`[2]`) · `p0009`–`p0010` Contents (`[3]`–`4`, Chapters I–XXV) · `p0011`–`p0322` body (`[5]`–`316`, Chapters I–XXV, ending with colophon `C. J. Peters & Son, Electrotypers, Boston.`) · `p0323`–`p0327` blank rear flyleaves & BPL barcode · `p0328` back cloth cover · `p0329` rear colour target.
Scan check: all 9 contact sheets and 46 full-size leaves checked 2026-12-03; problems: none (0 missing, 0 duplicated, 0 clipped, 0 illegible).

## Decisions
- Printed Contents (`p0009`–`p0010`) kept in JSON only (`kind: "contents"`).
- Chapter openings use 2-line drop initials followed by full capitals on the first word (transcribe in full capitals, not `<sc>`).
- Author published under pseudonym “A. Stirling”; catalogued under Annie Lydia McPhail Kimball.
- Front cloth cover (`p0001`, gilt `AT DAYBREAK`) and title-page JRO & Co. monogram (`p0007-1.jpg`) cropped from `--full` scans and visually verified.
- 4× magnified scan crops verified all judge/preflight spots: kept `p0052` `They` (ink speck) & `p0156` `week-days`, verified all 5 `rare-forms`, accents (`Don César` vs `Don Cesar`, `Opéra comique` vs `opera`), `p0157` `Mus.`, and `p0259` letter closing `[[right]] <sc>c</sc>.”`; harmonized all 4 drop-cap dialogue openings (`p0096`, `p0123`, `p0148`, `p0270`) and marked 10 unmistakable printer’s errors with `[[corr]]` (incl. `p0039` `Mr. and [[corr Mr.|Mrs.]]`, `p0041` `dressing-room,`, `p0066` `pleace`, `p0091` `susperseded`, `p0095` `un loving`, `p0211` `amusement [[corr it|in it]]`); added 4 `keep_hyphens` (`p0019`, `p0052`, `p0062`, `p0125`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-03 | Gemini Pro (`pro`) + `ocr_fallback.py` | 316/316 | 33 Pro direct + 283 `ocr_fallback.py` (`0` skipped patches) after platform recitation filter |
| Second pass | 2026-12-03 | Gemini Flash (`flash`) | 316/316 | 10 parallel batches; 9 corrections applied, 0 skipped, 0 `[[cont]]` changes |
| Blind judge | 2026-12-03 | Gemini Pro (`pro`) | 5 spots / 5 pp. | 4 verified, 1 `neither` (`p0052` confirmed `They` on 4× crop) |
| Word diff & crops | 2026-12-03 | Gemini Pro (`pro`) | 316 | `worddiff.py` confirmed 0 dropped lines across 78,717 words; 10 `[[corr]]` marks; 4 `keep_hyphens` |
| Blind audit | 2026-12-03 | Gemini Pro (`pro`) | 6 (5 fallback) | `p0020`, `p0039`, `p0140`, `p0234`, `p0244`, `p0259`; `30/30` (100%) recall, 0 candidates, 0 real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-03 | `preflight PASS: at-daybreak-kimball v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 2, accents 3, rare-forms 5, serial-commas 3, lowercase-after-stop 1 — tools@7d88a81f 2026-12-03` | `30/30` (100%, 6 pp. incl. 5 fallback, 0 real errors) | First publication (46th novel; 26 reading divisions). |
