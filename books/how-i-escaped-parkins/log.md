# How I Escaped: A Novel — W. H. Parkins (1889)

IA: `howiescapednovel00park_0` (University of Toronto / Thomas Fisher Rare Book Library; 202 leaves).
Eligibility: checked 2026-12-21 (see `data/queue.json`): original English novel by W. H. Parkins (1889, Ward, Lock, and Co., London and New York), complete 360 ppi scan with `_jp2.zip`, no free digital reading edition elsewhere, no post-1914 print edition, published before 1914.

## Status
Stage reached: Stage 5 preflight PASS (ready to publish) | Next step: `tools/publish.py how-i-escaped-parkins` and `tools/carousel.py add how-i-escaped-parkins --kind cover`.

## Page map
- `p0000`: colour card
- `p0001`: front cover (illustrated yellowback cover: “HOW I ESCAPED / A NOVEL / BY W. H. PARKINS. / WARD, LOCK & CO., LONDON & NEW YORK”, signed “P. PROWSE”) → cropped to `images/cover.jpg` (638×1000)
- `p0002`: inside front cover (advertisements + University of Toronto Library bookplate)
- `p0003`–`p0004`: front advertisements (Bazaar, Dr. Roberts’s Poor Man’s Friend, Barber & Company’s French Coffee, Albion Milk & Sulphur Soap)
- `p0005`: half-title (“HOW I ESCAPED.”; JSON only)
- `p0006`: blank verso (with IA/University of Toronto 2026 digitization stamp; `[[blank]]`)
- `p0007`: title page (“HOW I ESCAPED / A Novel. / BY / W. H. PARKINS. / COPYRIGHT. / WARD, LOCK, AND CO. / LONDON: WARWICK HOUSE, SALISBURY SQUARE, E.C. / NEW YORK: BOND STREET. / 1889. / [All rights reserved.]”)
- `p0008`: blank verso (`[[blank]]`)
- `p0009`–`p0010`: Contents (printed pp. 3–4; JSON only)
- `p0011`–`p0043`: Book I (“How I Stayed for Her.”), Chapters I–IV (printed pp. 5–37)
  - Ch. I p. 5 (`p0011`), Ch. II p. 14 (`p0020`), Ch. III p. 22 (`p0028`), Ch. IV p. 29 (`p0035`)
- `p0044`–`p0084`: Book II (“How I Fled from Her.”), Chapters V–IX (printed pp. 38–78)
  - Ch. V p. 38 (`p0044`), Ch. VI p. 45 (`p0051`), Ch. VII p. 54 (`p0060`), Ch. VIII p. 62 (`p0068`), Ch. IX p. 69 (`p0075`)
- `p0085`–`p0115`: Book III (“How I Won Her.”), Chapters X–XIII (printed pp. 79–109)
  - Ch. X p. 79 (`p0085`), Ch. XI p. 84 (`p0090`), Ch. XII p. 93 (`p0099`), Ch. XIII p. 103 (`p0109`)
- `p0116`–`p0186`: Book IV (“How I Came Back and Fought for Her.”), Chapters XIV–XX (printed pp. 110–180, ending “FINIS.” on p. 180)
  - Ch. XIV p. 110 (`p0116`), Ch. XV p. 118 (`p0124`), Ch. XVI p. 132 (`p0138`), Ch. XVII p. 144 (`p0150`), Ch. XVIII p. 151 (`p0157`), Ch. XIX p. 159 (`p0165`), Ch. XX p. 171 (`p0177`)
- `p0187`–`p0199`: publisher’s advertisements (omitted)
- `p0200`: back cover (Fennings’ advertisements; omitted)
- `p0201`: colour card

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`) and 14 full-size leaves (`p0001`, `p0005`, `p0007`, `p0009`–`p0012`, `p0044`, `p0085`, `p0115`, `p0116`, `p0147`, `p0168`, `p0186`) inspected via `view_file`, plus PIL margin-trimmed pixel-extent height/width scan across all 176 body leaves (`p0011`–`p0186`) and `scandata.xml` page-number continuity check (pp. 3–180 continuous, 0 gaps, 0 duplicates). Only 5 height outliers (`p0044`, `p0085`, `p0116` Book openings; `p0115`, `p0186` Book endings), all legitimate. No missing, duplicated, torn, clipped, or obscured text leaves; no interior illustrations or ornaments. Problems: none.

## Decisions
- Cover image: front cover (`p0001`) is a clearly legible colour illustrated yellowback cover with title, author, and publisher; extracted at full colour and cropped to `images/cover.jpg` (638×1000).
- Transcribable range: `p0005`, `p0007`, `p0009`–`p0186` (180 transcribed leaves, plus blank versos `p0006` and `p0008` as `[[blank]]` = 182 page files total).
- Recitation fallback: 11 pages drafted directly by Gemini Pro (`p0005`, `p0007`, `p0009`, `p0011`–`p0013`, `p0032`–`p0036`); 169 pages (`p0010`, `p0014`–`p0031`, `p0037`–`p0186`) drafted via `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + 5 parallel Gemini Pro JSONL correction tasks; 0 skipped patches after fixing 1 find-string typo in `p0118.corr`).
- Divisions: `# Book I.`–`# Book IV.` compile as nested `part` divisions containing Chapters I–XX (25 reading divisions total: Title Page, 4 Books, 20 Chapters; 2 JSON-only divisions: Half-title and Contents). Omitted drop-head title `HOW I ESCAPED.` above `# Book I.` on `p0011`.
- Judge & crop-verified fixes:
  - Fixed 4 transcription/judge/markup errors on magnified crops: `p0015` `straight line.` (period), `p0076` `corn meal` (line-break hyphen, matching unhyphenated `corn meal` on `p0077`/`p0085`), `p0132` `“Who are <i>you?</i>”` (italic `?`), `p0146` `nearly fallen.` (period), `p0164` `artillery` (scan prints `artillery`, not `artiilery`).
  - Confirmed `p0066` `speaking tube` (no hyphen), `p0087` `[[cont]]`, `p0007` `C<sc>opyright.</sc>`, `p0027`/`p0033`/`p0041` `<i>tête-à-tête</i>`, `p0120` `by-|path` → `bypath` (matches `p0142`), `p0124` `luxuri-|ous` → `luxurious`, and all 11 dialect/real-word rare-forms (`p0014` `sucide`, `p0046` `longin’`, `p0062` `pokin’`, `p0100` `capping`/`har`, `p0119` `oders`, `p0161` `twistin’`/`windin’`/`’cluded`, `p0166` `’sider`, `p0179` `’sists`).
  - Marked 8 scan-verified 1889 printer’s errors with `[[corr]]`: `p0011` `mav`→`may`, `p0018` `“You`→`You`, `p0045` `form.`→`form,`, `p0057` `almos tmade`→`almost made`, `p0087` missing `“` before `Remember,`, `p0094` stray `,` after `the fort.`, `p0111` missing `”` after `<i>sister?</i>`, `p0164` `occurences`→`occurrences`.
- `worddiff.py` against IA `_djvu.txt`: `djvu=72631 ours=67184 flagged=7` (all 7 are omitted front/back ads, IA digitization stamp, or running heads; 0 dropped lines/words/sentences).
- HTML check: rendered 25 reading HTML files (`index.html`, `01.html`–`25.html`) plus EPUB/ODT/JSON to `/tmp/novels/how-i-escaped-parkins/html_check/books/how-i-escaped-parkins/` and verified nested Book/Chapter TOC, title page, `[[corr]]` tooltips, and ending `FINIS.` clean.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (scan check, Drive cache, cover crop, draft prep) | 2026-12-21 | book4 | 202 leaves (180 transcribable) | Clean scan; 7 Drive parts (51.0 MB); colour yellowback `cover.jpg` |
| Stage 2 (draft + OCR fallback) | 2026-12-21 | Gemini Pro | 180 (11 direct + 169 fallback) | 0 skipped fallback patches; `check-draft` 180/180; 7 normalized |
| Stage 3 (verify + blind judge) | 2026-12-21 | Gemini Flash + Gemini Pro | 180 verified; 14 spots on 13 pp judged | 23 Flash patches (0 skipped); judge 2 draft / 12 verified |
| Stage 4–5 (crops, worddiff, HTML check, preflight) | 2026-12-21 | book4 | 182 page files (180 + 2 blank) | 65,863 reading words; 8 `[[corr]]`; 0 `keep_hyphens`; `worddiff` 0 dropped; `preflight` PASS |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: how-i-escaped-parkins v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, accents 1, rare-forms 11, serial-commas 1 — tools@be621c21c 2026-12-21` | — | First publication (ready for `publish.py`). |
