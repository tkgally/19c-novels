# How Mr. Skelton’s Sin Found Him Out — Douglas Harrison (1888)

IA: `howmrskeltonssin00harr` (Fisher - University of Toronto; 166 leaves).
Eligibility: checked 2026-12-16 (complete 360 ppi Thomas Fisher Rare Book Library scan on IA with `_jp2.zip`; original 1888 English detective novel by Douglas Harrison, London & New York: Ward, Lock, and Co.; no free digital reading edition elsewhere; no post-1914 print edition; pre-1914 rule met).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, 0 waivers, HTML inspected) | Next step: Stage 5 publish (`tools/publish.py` + `carousel.py add --kind cover`).

## Page map
- `p0000`: front colour card (hidden)
- `p0001`: front pictorial wrapper cover (chromolithograph, signed “R. Prowse”; cropped to `images/cover.jpg`)
- `p0002`–`p0004`: front advertisements (inside front wrapper + 2 ad pages; excluded)
- `p0005`: half-title (*HOW MR. SKELTON’S SIN FOUND HIM OUT.*)
- `p0006`: advertisement verso (Mellin’s Food; recorded as `[[blank]]` in `pages/p0006.txt` inside non-reading Half-title division)
- `p0007`: title page (*HOW MR. SKELTON’S SIN FOUND HIM OUT. / A Novel. / BY DOUGLAS HARRISON. / WARD, LOCK, AND CO. …*)
- `p0008`: blank verso of title page with IA digitization notice (recorded as `[[blank]]` in `pages/p0008.txt`)
- `p0009`–`p0010`: Contents (pp. [vii]–viii; Books I–IV, Chapters I–XVII)
- `p0011`–`p0150`: body text, printed pp. 9–148 (`printed_page = leaf_num - 2`; continuous, zero gaps or duplicates):
  - `p0011`–`p0041` (pp. 9–39): Book I. *Mr. Skelton’s Sin* (Chapters I–V)
  - `p0042`–`p0088` (pp. 40–86): Book II. *Buried Alive* (Chapters VI–X)
  - `p0089`–`p0118` (pp. 87–116): Book III. *The Triumph of Evil* (Chapters XI–XIII)
  - `p0119`–`p0150` (pp. 117–148): Book IV. *Retribution* (Chapters XIV–XVII; ends `THE END.` + colophon `WARD, LOCK, AND CO., LONDON AND NEW YORK.` on p. 148; pencil inscription “Stirling, August 1889.” in lower margin)
- `p0151`–`p0164`: Ward, Lock & Co. and commercial advertisements (including Pears’ Soap back wrapper on `p0164`; excluded)
- `p0165`: back colour card (hidden)

Scan check: all 5 contact sheets (`sheet-01.jpg`–`sheet-05.jpg`), 14 full-size leaves (`p0001`, `p0005`, `p0007`, `p0009`, `p0010`, `p0011`, `p0032`, `p0042`, `p0070`, `p0089`, `p0100`, `p0119`, `p0128`, `p0150`), and PIL ink bounding-box height checks across all 146 text leaves (`p0005`–`p0150`) checked 2026-12-16; problems: none (crisp typography, continuous printed pagination pp. 9–148, zero missing, duplicated, torn, clipped, or obscured text leaves; no interior illustrations or ornaments beyond plain typographic rules).

## Decisions
- Drafting page range: `5,7,9-150` (144 text leaves; `p0006` and `p0008` added as `[[blank]]` so `leaves` passes with 0 waivers).
- Cover image: cropped colour front pictorial wrapper `p0001` (`607x1000`, `images/cover.jpg`), visually verified. No interior illustrations or ornaments.
- `book.json` omits `parts` because `# Book I.`–`# Book IV.` headings on `p0011`, `p0042`, `p0089`, `p0119` already generate nested `part` divisions in `compile_book.py`.
- `ocr_fallback.py` used on 115 recitation-blocked leaves: `p0010–p0031, p0037–p0056, p0061, p0064–p0081, p0084–p0131, p0145–p0150`.
- Judge report & scan-verified edits in Stage 4:
  - Fixed OCR typo on `p0052` (`countenauce` -> `countenance`).
  - Fixed `p0150` closing lines from small caps to uniform all-caps (`THE END.`, `WARD, LOCK, AND CO., LONDON AND NEW YORK.`) per magnified scan crop.
  - Confirmed `p0054` (`general,”`), `p0080` calling card (`“<i>Mr. Pringle,</i>` / `<i>Private Inquiry Agent.</i>”`), `p0070` (`5 ft. 10 in. high`), `p0105` (`pièces de conviction`), all 6 page-break hyphen joins (`passengers`, `without`, `possession`, `continued`, `difficulties`, `Skelton`), and all 11 remaining `rare-forms` dialect/period words (`masher`, `personalty`, `bobby`, `bashed`, `sowls`, `sile`, `robbin`, `labourin`, `charing`, `garding`, `horder`) against scans.
  - Marked 10 unmistakable printer’s errors with `[[corr]]`: `p0047` (`John’s` -> `“John’s`), `p0055` (`to` -> `“to`), `p0061` (`“A` -> `A`), `p0063` (`Well,”` -> `“Well,”`), `p0084` (`ali` -> `all`), `p0085` (`delirous` -> `delirious`), `p0091` (`’o` -> `o’`), `p0107` (`atten-` -> `attention`), `p0144` (`ayslum` -> `asylum`), `p0144` (`longed` -> `longer`).
- `worddiff.py` against `howmrskeltonssin00harr_djvu.txt`: 21 flagged spans, all front/rear ads, IA stamp, or running heads (0 dropped lines or words).
- Rendered HTML inspected (`index.html`, `01.html` title page, `02.html` Book I, `03.html` Chapter I, `22.html` Chapter XVII ending, nested TOC, corrections table, page-number toggle).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, inspect, Drive cache, cover, prepare-draft) | 2026-12-16 | — | 5,7,9-150 (144 leaves) | Complete scan verified; 6 draft batches prepared; Drive folder `1aEkZpcDAEZgyXqFZdrGYIOXFdaggW983` (6 parts) |
| Stage 2 (draft + fallback) | 2026-12-16 | Pro + Tesseract/Pro fallback | 144 leaves | 29 Pro direct + 115 `ocr_fallback.py` |
| Stage 3 (verify + blind judge) | 2026-12-16 | Flash + Pro judge | 144 leaves | 15 Flash edits (0 skipped); 6 blind Pro judge spots on 5 pages |
| Stage 4 (spot checks, worddiff, preflight, HTML inspection) | 2026-12-16 | — | 146 page files | 10 `[[corr]]` marks, 2 OCR/caps fixes, 0 dropped lines (`worddiff.py`), `preflight PASS` (0 waivers), HTML verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: how-mr-skeltons-sin-found-him-out-harrison v1 — 0 to fix, 0 waived; to look at: hyphen-joins 1, quote-balance 2, accents 1, rare-forms 11, serial-commas 1, lowercase-after-stop 1 — tools@6bd2ee1d7 2026-12-16` | — | Ready for Stage 5 publish |
