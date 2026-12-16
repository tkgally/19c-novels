# Henderson — Rose E. Young (1904)

IA: `hendersonanovel00youniala` (University of California Libraries; 212 leaves in `_jp2.zip`, 400 ppi, `iala3`).
Eligibility: 1904 English-language novel by Rose Emmet Young (1869–1941), complete 400 ppi IA `_jp2.zip` scan, single continuous 6-chapter novel (189 pp.).

## Status
Stage reached: Published v1 | Next step: none

## Page map
Archive leaves run `p0001`–`p0208` and `p0210`–`p0213` (212 images; `_0000.jp2` and `_0209.jp2` are absent from the IA zip).

- `p0001`: front cover (mahogany-brown cloth, gold-stamped `HENDERSON` / `ROSE E. YOUNG`, white triangle with cross, Art Nouveau border; cropped to `images/cover.jpg`)
- `p0002`: inside front cover / blank endpaper
- `p0003`: blank flyleaf with handwritten ownership signature (`E. Pauline ...`)
- `p0004`: blank verso
- `p0005`: half-title (`HENDERSON`)
- `p0006`: blank verso
- `p0007`: title page (`HENDERSON / By Rose E. Young / Author of “Sally of Missouri” / [Riverside Press device: images/p0007-1.jpg] / BOSTON AND NEW YORK / HOUGHTON, MIFFLIN AND COMPANY / The Riverside Press, Cambridge / 1904`)
- `p0008`: copyright verso (`COPYRIGHT 1904 BY ROSE E. YOUNG / ALL RIGHTS RESERVED / Published February 1904`)
- `p0009`: dedication (`Dedicated to / E. S. YOUNG AND J. W. YOUNG`; library accession stamp `2139021` at foot, omitted)
- `p0010`: blank verso
- `p0011`: printed `CONTENTS` (Chapters I–VI: pp. 1, 43, 78, 118, 152, 179)
- `p0012`: blank verso
- `p0013`–`p0054`: Chapter I (`I` / `THE DIFFICULT MINUTE`), pp. 1–42 (`p0013` has drop-head `HENDERSON` above rule)
- `p0055`–`p0089`: Chapter II (`II` / `THE LIFE ON THE TABLE`), pp. 43–77
- `p0090`–`p0129`: Chapter III (`III` / `THE ROSE-RED GLOW`), pp. 78–117
- `p0130`–`p0163`: Chapter IV (`IV` / `THE TRAIL OF THE TANGLER`), pp. 118–151
- `p0164`–`p0190`: Chapter V (`V` / `THE WAY OF THE STRONG`), pp. 152–178
- `p0191`–`p0201`: Chapter VI (`VI` / `THE BEGINNING`), pp. 179–189
- `p0202`: printer’s colophon (`The Riverside Press / Electrotyped and printed by H. O. Houghton & Co. / Cambridge, Mass., U. S. A.`)
- `p0203`–`p0206`: blank endpapers
- `p0207`: inside back cover with UC library barcode (`A 000 129 040 2`)
- `p0208`: back cover (dark cloth)
- `p0210`–`p0211`: colour target cards
- `p0212`–`p0213`: blank white leaves

Hidden leaves (in `book.json` `source.hidden_leaves`): `[0, 209, 210, 211, 212, 213]` (`_0000.jp2` absent so IA BookReader `n0` = `p0001`, `n12` = `p0013`/p. 1, `n200` = `p0201`/p. 189; `_0209.jp2` absent; `p0210`–`p0213` target cards and trailing blanks).

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`), automated pixel-extent height/corner check across all 212 prepared leaves, and 17 full-size leaves (`p0001`, `p0005`, `p0007`, `p0008`, `p0009`, `p0011`, `p0013`, `p0055`, `p0063`, `p0090`, `p0092`, `p0110`, `p0130`, `p0164`, `p0191`, `p0201`, `p0202`) checked 2026-12-16; problems: none. Printed page numbers run continuously from 1 (`p0013`) to 189 (`p0201`) with zero missing, duplicated, torn, clipped, or obscured text leaves; confirmed continuous 6-chapter novel.

## Decisions
- Drive cache: 6 parts (`pages-001.zip`–`pages-006.zip`, 40.9 MB) uploaded to per-book subfolder `henderson-young` (`11m-ZvLaRnTQogOcZUmEkWOIFqlLXglfd`).
- Images: `images/cover.jpg` (638×1000 px, colour, from `p0001`, front cover title and author clearly legible) and `images/p0007-1.jpg` (428×551 px, greyscale, Riverside Press woodcut device on `p0007`, listed in `ornaments: ["p0007-1"]`); both visually verified and within `crop_image.py` limits.
- Transcribed leaf range: `p0005-p0202` (198 leaves: half-title through colophon, including intervening blank versos for continuous leaf numbering; excluding cover, flyleaves, endpapers, library barcode, and colour target cards).
- Chapter headings & openings: verified on all 6 chapter opening scans (`p0013`, `p0055`, `p0090`, `p0130`, `p0164`, `p0191`). All six print centered roman numerals without periods (`# I`..`# VI`), centered subtitles (`[[subtitle]] The Difficult Minute`, etc.), and full-cap initial + small capitals on the first word (`F<sc>rom</sc>`, `F<sc>irst</sc>`, `G<sc>ray</sc>`, `T<sc>he</sc>`, `F<sc>or</sc>`, `T<sc>he</sc>`). Chapter I (`p0013`) drop-head `HENDERSON` above a rule is omitted.
- Library accession stamp `2139021` at the foot of `p0009` (Dedication) is omitted.
- Recitation-filter fallback pages (17 leaves): `p0182` and `p0187`–`p0202`, drafted via `ocr_fallback.py` (local Tesseract OCR + Gemini Pro JSONL corrections against scans) and independently verified in Stage 3 by Gemini Flash; spot-read on scans (`p0182`, `p0188`, `p0191`, `p0195`, `p0200`, `p0201`, `p0202`) and full-book worddiff confirmed 0 dropped lines or words.
- Stage 4 crop & spot-read fixes:
  - `p0049`: the sole Flash second-pass edit (`“Zu, <i>is Mrs. Shore</i> here now?”` → `“Zu, <i>is</i> Mrs. Shore here now?”`) was checked on a 3× magnified scan crop (`p0049.jpg`); a faint pencil hairline above the line had caused phantom italics, while the printed type is upright roman throughout (`“Zu, is Mrs. Shore here now?”`). Removed `<i>…</i>`.
  - `p0008`: changed `C<sc>opyright</sc> 1904 <sc>by</sc> R<sc>ose</sc> E. Y<sc>oung</sc>` to `COPYRIGHT 1904 BY ROSE E. YOUNG` to match the uniform small-point all-caps print on the scan (matching `ALL RIGHTS RESERVED` below it).
- `preflight.py` observe items checked on magnified crops:
  - `hyphen-joins` (15 total; 3 unattested: `south-|ward`, `un-|sentimental`, `suf-|ficiently`): all 15 are non-compound line-break splits; `keep_hyphens` not needed.
  - `rare-forms` (4): `p0078` `abidin’`, `p0143` `’pathy`, `p0170` `reveled`, `p0194` `slowed` — all 4 confirmed as printed on magnified crops.
  - `worddiff.py` + 1-to-1 body diff against IA `_djvu.txt`: 0 dropped lines/words; flagged `p0079` (`anæsthetic`), `p0137` (`unclamped`), `p0165` (`Huccome`) confirmed as printed on crops.
  - `[[corr]]` count: 0 (no unmistakable printer’s errors found).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, check, Drive cache, crops, batch prep) | 2026-12-16 | — | 212 scanned / 198 to transcribe (`p0005-p0202`) | 6 Drive parts (`11m-ZvLaRnTQogOcZUmEkWOIFqlLXglfd`), 8 draft batches (`batch-01.md`..`batch-08.md`) |
| Stage 2 (draft + fallback) | 2026-12-16 | Gemini Pro | 198 (`p0005-p0202`) | 181 direct Pro + 17 `ocr_fallback.py` (`p0182`, `p0187`–`p0202`) after output-filter blocks; normalized |
| Stage 3 (verify + review) | 2026-12-16 | Gemini Flash | 198 (`p0005-p0202`) | 0 judged text spots (`spots.json` empty); 1 inline-markup edit (`p0049`) deferred to Stage 4 crop check |
| Stage 4 (structure, crop check, worddiff, preflight prep) | 2026-12-16 | — | 198 (`p0005-p0202`) | `p0049` phantom italic removed, `p0008` caps fixed; `worddiff.py` 0 dropped words; all 4 `rare-forms`, 15 hyphen joins, 6 chapter openings, front matter, `p0076`, `p0106`, `p0108`, and 7 fallback pages spot-read against scans; `preflight.py --skip-odt --skip-epubcheck` 0 enforce fails |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: henderson-young v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, rare-forms 4, serial-commas 4 — tools@05152c103 2026-12-16` | — (periodic corpus audit) | First publication (180th novel; 198 pp., 32,092 reading words, 17 ocr_fallback pp., 0 [[corr]]). |
