# In Shallow Waters: A Novel — Annie Armitt (1886)

IA: `inshallowwatersn00armi` (The Library of Congress; 246 leaves, 300 ppi).
Eligibility: re-checked 2026-12-14 (from `data/queue.json`): original English novel (first published 1885 in London in 2 vols. by F. V. White & Co.; here the complete 1886 single-volume American edition, New York: Harper & Brothers, Harper’s Handy Series No. 64, March 26, 1886; by Annie Armitt, 1850–1933). Complete 300 ppi Library of Congress copyright-deposit scan on IA (`_jp2.zip` present, continuous pagination pp. `[1]`–`217` ending cleanly with “THE END.” before ads). Not on Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, A Celebration of Women Writers, or Penn Online Books Page (which links only to HathiTrust page images of the 1885 edition); no post-1914 non-POD print edition. Published 1886 (before 1914).

## Status
Stage reached: Published v1 (2026-12-15) | Next step: None.

## Page map
- `p0000` Color card (`APRIL2013`, hidden)
- `p0001` Library binding front cover (plain pebbled leather/cloth, no title; omitted)
- `p0002`–`p0003` Marbled endpapers with Library of Congress bookplate (`Chap. PZ3 / Shelf A732 I`; omitted)
- `p0004`–`p0008` Blank front flyleaves (5 leaves; omitted)
- `p0009` Front paper wrapper serving as title page (`No. 64`, `25 Cts.`, `HARPER'S HANDY SERIES / Issued Weekly`, `March 26, 1886`, `IN SHALLOW WATERS / A Novel / By ANNIE ARMITT`, epigraph by Dr. Johnson, `NEW YORK / HARPER & BROTHERS, PUBLISHERS / 1886`, Library of Congress copyright stamp `MAR 25 1886`; source for `images/cover.jpg`)
- `p0010` Inside front wrapper: `HARPER'S HANDY SERIES. / Latest Issues.` Nos. 29–64 (`reading: false`)
- `p0011`–`p0058` Part I. Less Than Friends, Chapters I–VII, pp. `[1]`–`48` (`p0011` Ch. I, `p0020` Ch. II, `p0025` Ch. III, `p0030` Ch. IV, `p0037` Ch. V, `p0045` Ch. VI, `p0051` Ch. VII)
- `p0059`–`p0142` Part II. Love Unrequited and Strength That Availed Not, Chapters I–XI, pp. `[49]`–`132` (`p0059` Ch. I, `p0068` Ch. II, `p0077` Ch. III, `p0082` Ch. IV, `p0092` Ch. V, `p0098` Ch. VI, `p0103` Ch. VII, `p0111` Ch. VIII, `p0123` Ch. IX, `p0131` Ch. X, `p0135` Ch. XI)
- `p0143`–`p0227` Part III. Father and Daughter, Chapters I–XII, pp. `[133]`–`217` (`p0143` Ch. I, `p0151` Ch. II, `p0159` Ch. III, `p0164` Ch. IV, `p0170` Ch. V, `p0178` Ch. VI, `p0184` Ch. VII, `p0190` Ch. VIII, `p0197` Ch. IX, `p0203` Ch. X, `p0209` Ch. XI, `p0219` Ch. XII Supplementary), ending cleanly with `THE END.` on `p0227`
- `p0228` Blank verso after p. 217 (`[[blank]]`)
- `p0229`–`p0236` 8 pages of Harper & Brothers publisher’s advertisements (`AT THE RED GLOVE`, `UPON A CAST`, `BOOTS AND SADDLES`, `“AS WE WENT MARCHING ON.”`, `NATURE’S SERIAL STORY`, `FLY-RODS AND FLY-TACKLE`, `STORMONTH’S ENGLISH DICTIONARY` [inside rear wrapper], `HARPER’S WEEKLY FOR 1886` [outside rear wrapper]; `reading: false`)
- `p0237`–`p0241` Blank rear flyleaves (5 leaves; omitted)
- `p0242`–`p0243` Marbled rear endpapers (omitted)
- `p0244` Rear library cover with LoC barcode (omitted)
- `p0245` Color card (`APRIL2013`, hidden)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`) and 18 full-size leaves (`p0009`, `p0010`, `p0011`, `p0045`, `p0058`, `p0059`, `p0092`, `p0123`, `p0142`, `p0143`, `p0170`, `p0197`, `p0219`, `p0227`, `p0228`, `p0229`, `p0235`, `p0236`) visually verified 2026-12-15, plus full-resolution pixel-extent, corner-darkness, and cosine-similarity near-duplicate scan across all 246 leaves and scandata pagination check across all 217 body pages (`p0011`–`p0227` = pp. `[1]`–`217`); problems: none (0 missing leaves, 0 duplicated leaves, 0 torn corners, 0 clipped edges; sharp 300 ppi Library of Congress scan throughout).

## Decisions
- Transcription range: `p0009`–`p0236` (228 leaves: title page/front wrapper, inside front wrapper series list, 217 body pages, blank verso `p0228`, and 8 rear advertisement pages). `76,967` reading words across `34` reading divisions (`Title Page` + `3` Part divisions + `30` Chapters; `36` JSON divisions total including both `reading: false` advertisement sections).
- `images/cover.jpg` (`642 × 1000` px, 69 KB, `within_limits` OK) cropped from full-color front wrapper/title page `p0009` (`p0001` is a plain untitled library binding). Removed `[[image: ...]]` from `p0009.txt` because the Harper’s Handy Series banner woodcut weaves directly into the arched lettering (`HARPER'S HANDY SERIES` / `Issued Weekly`) and cannot be rectangularly cropped without clipping text; the full banner appears intact on `images/cover.jpg`. No body illustrations or ornaments.
- Working leaves cached in Google Drive subfolder `in-shallow-waters-armitt` (`1JeB39-QX49UF_g_YElQ_vThux2CSEG8w`, 9 parts, 65.6 MB).
- Parts I–III (`p0011`, `p0059`, `p0143`) each share a page with Chapter I in print and are configured with `"n": 1, "kind": "part"` in `book.json` `divisions` so Parts I–III nest Chapters I–VII, I–XI, and I–XII cleanly in the TOC.
- All 5 set-off letters (`p0101`, `p0101`–`p0102`, `p0130`, `p0202`–`p0203`, `p0204`) consistently wrapped in `<blockquote>` … `</blockquote>` after scan verification; both Longfellow verse quotations (`p0043`, `p0044`) spot-read verbatim against scans.
- Leaves `p0010`–`p0033` and `p0036`–`p0236` (225 pages) hit the recitation filter during direct Pro drafting and were drafted via `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + 9 Gemini Pro correction tasks, `0` skipped patches after fixing 2 ad-page patch formatting typos on `p0010` & `p0230`), followed by independent Gemini Flash proofreading across all 228 pages, blind Gemini Pro judging, and full-volume `_djvu.txt` comparison.
- Ten unmistakable printer’s errors confirmed on zoomed scan crops and marked `[[corr printed|corrected]]`: `p0050` (`o’clock,` → `o’clock.`), `p0058` (`creature,` → `creature.`), `p0061` (`that` → `than`), `p0064` (`murmer` → `murmur`), `p0085` (`speak,` → `speak.`), `p0109` (`them,` → `them.`), `p0176` (`proceded` → `proceeded`), `p0187` (`Mrs` → `Mrs.`), and `p0227` (`loftly` → `lofty`; `generatious` → `generations`).
- Kept as printed: American Harper spellings (`humored`, `favored`, `color`, `vigor`, `honor`, `gray`, `dulness`, `in-doors`), French `necessité` (`p0029`, crop-verified), Northern dialect (`theeself`, `mun`), biblical capitalized `He` (`p0099` `loveth He`), and interrupted dialogue `“But—”` / `“But I’ll change` (`p0177`→`p0178`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-15 | Gemini Pro + `ocr_fallback.py` | 228 (`p0009`–`p0236`) | 3 Pro direct (`p0009`, `p0034`, `p0035`) + 225 `ocr_fallback.py` (fixed 2 ad-page patch typos on `p0010` & `p0230` → `0` skipped patches); `normalize.py` changed 2 files; 0 folio/continuity errors |
| Second pass | 2026-12-15 | Gemini Flash | 228 | 22 corrections applied, 1 harmless no-op skipped (`p0021` already had `<i>…themselves?</i>`); 4 unjudged inline/block edits (`p0021`, `p0033`, `p0087`, `p0204`) verified on scans; 0 length outliers |
| Blind judge | 2026-12-15 | Gemini Pro | 7 (8 spots) | `verified: 5, draft: 3`; all 8 spots (incl. all 3 `report.txt` items `p0048`, `p0050` #2, `p0176`) verified on zoomed crops |
| Stage 4 checks | 2026-12-15 | Gemini Pro + tools | 228 | `worddiff.py` + 1-to-1 `_djvu.txt` body diff: **0** dropped/swapped words across 76,967 reading words; corpus-vocab/punctuation sweeps + 14 zoomed crops confirmed 10 `[[corr]]` printer’s errors; title page, both verse blocks, and all 5 letters spot-read; `preflight --skip-odt --skip-epubcheck`: `0 to fix, 0 waived`; headless Chrome screenshots of `index.html`, `01.html`, `02.html`, `03.html`, `16.html`, `34.html` visually verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-15 | `preflight PASS: in-shallow-waters-armitt v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, serial-commas 3, missing-stop 1, catchwords 1 — tools@a7514387e 2026-12-15` | pending periodic corpus audit | 34 reading divisions (Title Page + Parts I–III + 30 Chapters), 76,967 reading words, 10 `[[corr]]` |
