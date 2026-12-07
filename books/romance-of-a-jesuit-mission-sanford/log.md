# The Romance of a Jesuit Mission — Mary Bourchier Sanford (1897)

IA: `31383023763520` (Vancouver Public Library; 310 leaves, 500 ppi, digitized 2024).
Drive cache: folder `1e3wipYQvparTJEl_lVbIkJyD7KMLjj2J` (`romance-of-a-jesuit-mission-sanford`, 9 parts, 69.2 MB).
Eligibility: checked 2026-12-07 — Rule 1: complete 1-vol. VPL scan with `_jp2.zip`, `_scandata.xml`, `_djvu.txt`, 0 Delete leaves, 0 pagination gaps across pp. 7–292 + 4 pp. ads. Rule 2: original Canadian historical novel in English, 1897. Rule 3: not in PG, Standard Ebooks, Wikisource, Faded Page, CEWW, Online Books Page, or quoted-phrase search. Rule 4: only 1897 editions and POD scan reprints (Forgotten Books, Palala Press). Rule 5: published before 1914.

## Status
Stage reached: Published v1 | Next step: —

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (crimson cloth, gilt Gothic vesica emblem: “THE RO-MANCE OF A JESVIT MISSION / SANFORD”; cropped as `images/cover.jpg`)
- `p0002`: front pastedown (Vancouver Public Library bookplate)
- `p0003`: front flyleaf (E. A. Breckenridge, Toronto library stamp)
- `p0004`–`p0005`: blank flyleaves
- `p0006`: IA 2024 digitization notice leaf (omitted from transcription)
- `p0007`: half-title (“The Romance of a Jesuit Mission”) [transcription start]
- `p0008`: blank verso
- `p0009`: title page (red & black blackletter; Baker & Taylor woodcut device “NEMO SOLVS SAPIT / B&T CO.” cropped as `images/p0009-1.jpg`; Toronto: Fleming H. Revell Company, 140 and 142 Yonge Street)
- `p0010`: copyright verso (Copyright, 1897, by The Baker & Taylor Company; printed by The Trow Directory, Printing and Bookbinding Company, New York, U. S. A.; library call number & stamp)
- `p0011`: Dedication (to Rev. William S. Rainsford, D.D., and the Assistant Clergy of St. George’s Church, New York)
- `p0012`: blank verso
- `p0013`–`p0014`: Preface (pp. 7–8, signed M. B. S.)
- `p0015`–`p0016`: Contents (pp. 9–10; 33 chapters, I–XXXIII)
- `p0017`–`p0298`: Novel body, Chapters I–XXXIII (pp. 11–292; leaf = printed page + 6 throughout):
  - Ch. I (`p0017`, p. 11) · Ch. II (`p0025`, p. 19) · Ch. III (`p0031`, p. 25) · Ch. IV (`p0035`, p. 29) · Ch. V (`p0042`, p. 36)
  - Ch. VI (`p0054`, p. 48) · Ch. VII (`p0061`, p. 55) · Ch. VIII (`p0070`, p. 64) · Ch. IX (`p0078`, p. 72) · Ch. X (`p0090`, p. 84)
  - Ch. XI (`p0100`, p. 94) · Ch. XII (`p0106`, p. 100) · Ch. XIII (`p0112`, p. 106) · Ch. XIV (`p0116`, p. 110) · Ch. XV (`p0125`, p. 119)
  - Ch. XVI (`p0135`, p. 129) · Ch. XVII (`p0143`, p. 137) · Ch. XVIII (`p0157`, p. 151) · Ch. XIX (`p0173`, p. 167) · Ch. XX (`p0181`, p. 175)
  - Ch. XXI (`p0185`, p. 179) · Ch. XXII (`p0197`, p. 191) · Ch. XXIII (`p0207`, p. 201) · Ch. XXIV (`p0222`, p. 216) · Ch. XXV (`p0231`, p. 225)
  - Ch. XXVI (`p0235`, p. 229) · Ch. XXVII (`p0242`, p. 236) · Ch. XXVIII (`p0251`, p. 245) · Ch. XXIX (`p0257`, p. 251) · Ch. XXX (`p0271`, p. 265)
  - Ch. XXXI (`p0280`, p. 274) · Ch. XXXII (`p0287`, p. 281) · Ch. XXXIII (`p0293`, p. 287; ends cleanly on `p0298`, p. 292)
- `p0299`–`p0302`: Baker & Taylor Co.’s Publications advertisements (4 unnumbered pages) [transcription end]
- `p0303`–`p0307`: blank rear flyleaves & pastedown
- `p0308`: back cover
- `p0309`: colour card (`hidden_leaves`)

Scan check: all 8 contact sheets (`sheet-01`–`sheet-08`), 18 full-size leaves (`p0001`, `p0007`, `p0009`, `p0010`, `p0011`, `p0013`–`p0017`, `p0031`, `p0106`, `p0158`, `p0171`, `p0234`, `p0296`, `p0298`, `p0299`), `scandata.xml`, and full-volume pixel-extent/duplicate scan checked 2026-12-07; problems: none (crisp 500 ppi scan, zero missing/duplicated/torn/clipped pages; faint blind library perforation across lower `p0009`/`p0010`/`p0017` and accession number `79581` on `p0011`/`p0031` do not obscure any text).

## Decisions
- Cover image: front cover (`p0001`, crimson cloth with clearly readable gilt title and author name) cropped as `images/cover.jpg` (613×1000); visually re-verified in Stage 4.
- Title-page ornament: Baker & Taylor woodcut device (“NEMO SOLVS SAPIT / B&T CO.”) on `p0009` cropped as `images/p0009-1.jpg` (482×600, greyscale) and listed in `ornaments` as `"p0009-1"` (verified `"ornament": true` in compiled JSON). No other plates or ornaments exist in the volume.
- Transcription leaf range: `p0007`–`p0302` (296 leaves: half-title through 4 pp. publisher’s advertisements).
- OCR fallback: 291 leaves (`p0012`–`p0302`) routed through `tools/ocr_fallback.py` (local Tesseract OCR + Gemini Pro JSONL scan corrections, 0 skipped patches) after automated output-filter blocks; all 291 fallback leaves documented in `book.json` `notes_on_text`.
- Chapter headings: all 33 chapters (`I`–`XXXIII`) checked on a composite heading sheet and 3× zoomed crops (`p0054` `VI`, `p0070` `VIII`, `p0078` `IX`, `p0090` `X`, `p0157` `XVIII`, `p0181` `XX`). All 33 print Roman numerals without trailing periods (the marks after `VI` on `p0054` and `VIII` on `p0070` are rising-space/ink flecks, not periods); `# VI.` and `# VIII.` changed to `# VI` and `# VIII`. Blank lines between `#` and `[[subtitle]]` standardized on `p0157`, `p0173`, and `p0181`.
- Judge & verification crop checks:
  - `p0018` (`in the roof; and where`): confirmed semicolon `;` on zoomed crop (`p0018_roof.jpg`) — judge confirmed (0 overturns).
  - `p0181`: Flash diff was only a blank line between `# XX` and `[[subtitle]]` (no textual change).
- Printer’s errors marked with `[[corr]]` (3 total, all verified on zoomed crops):
  - `p0278` (p. 272): `[[corr countenance|countenance.]]` — missing full stop at paragraph end (`p0278_countenance.jpg`).
  - `p0300` (ad p. 2): `[[corr Greeley|Greeley.]]` — missing full stop before `Edited by` (`p0300_greeley.jpg`).
  - `p0302` (ad p. 4): `[[corr Home|Home.]]` — scan prints `Home` without a period (`p0302_home.jpg`; earlier pass had silently inserted the stop).
- Other Stage 4 cleanup: `p0299` `F<sc>rom</sc>` → `<sc>from</sc>` (all small caps in `FROM PUSSY-WILLOW TO THISTLE-DOWN.`).
- Page-break hyphens (`keep_hyphens`): none (`[]`, omitted from `book.json`). All 14 page-break hyphen joins (`p0029` `information`, `p0030` `evening’s`, `p0044` `orphan`, `p0055` `Judgment`, `p0058` `insolent`, `p0072` `wintry`, `p0091` `Dorothy`, `p0163` `tremulous`, `p0234` `messages`, `p0236` `civilization`, `p0237` `subsisted`, `p0241` `failing`, `p0258` `arduous`, `p0262` `underbrush` — confirmed solid on `p0173`) are ordinary single words. Mid-line compounds `gate-way` (`p0284`) and `child-like` (`p0155`) verified hyphenated on 3× crops and kept as printed.
- Preflight `observe` items checked on crops:
  - `accents` (2): `à` on `p0161` (“Festins à manger tout.”) and `lovéd` on `p0296` (hymn of St. François Xavier) confirmed as printed.
  - `missing-stop` (3): `p0133` (`be His`), `p0179` (`be His`), and `p0204` (`sustain His`) all confirmed reverential capitalized `His` for God on 3× crops.
  - `serial-commas` (2): both false alarms in `book.json` `summary` (2-item coordinate phrases; the 4-item list already has its serial comma).
- `worddiff.py` & deep diff against `31383023763520_djvu.txt`: `djvu=67755`, `ours=65351`, `flagged=151` (all 151 are front/rear matter noise, blackletter running heads, or IA column-reordering of `said Dorothy` on `p0261`/`p0262`). Additional full-book vocab-based diff (63,807 words across `p0013`–`p0298`) found 0 real dropped words/lines and 0 real word misreads.
- Full-page visual spot-reads (24 leaves verified word-for-word against scans in Stage 4): front matter `p0007`, `p0009`–`p0011`, `p0013`–`p0016`; footnotes `p0106`, `p0158`, `p0171`; hymn `p0296`; ending `p0298`; ads `p0299`–`p0302`; plus body pages `p0035`, `p0085`, `p0140`, `p0195`, `p0245`, `p0261`, `p0262`, `p0285` (0 errors found on sampled body pages).
- Notable typography/structure features:
  - Blackletter display type for half-title, title page, copyright, dedication, Preface/Contents headings, running heads, and chapter titles (transcribed in ordinary roman/title case per `style.md`; repeated book title drop-head above Ch. I on `p0017` omitted).
  - Three historical footnotes marked `*` on `p0106` (p. 100), `p0158` (p. 152), and `p0171` (p. 165).
  - Accented French names (`Léon`, `Brébeuf`, `René`, `Taché`, `François`, `sœur`, `naïve`) and accented verse (`blesséd`, `lovéd` on `p0296`, p. 290).
  - Mixed Canadian/American spellings (`defence`, `counselled`, `insure`, `honor`, `favorite`, `laborers`, `woful`, `clew`) preserved as printed.
  - Library stamps/perforations/accession numbers (`79581` on `p0011`, `p0031`; VPL blind stamp on `p0009`, `p0010`, `p0017`; pencil call number on `p0010`, `p0011`) omitted.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (prep & check) | 2026-12-07 | jesuit | p0000–p0309 (310 leaves) | IA fetch, prep, 8 contact sheets, 18 full-size leaves, pixel scan, Drive cache (9 parts), crops, `book.json`, `log.md`, draft batches prepared (`p0007`–`p0302`, 296 leaves) |
| Stage 2 (draft) | 2026-12-07 | gemini-pro + `ocr_fallback.py` | p0007–p0302 (296 leaves) | 5 leaves drafted direct (`p0007`–`p0011`); 291 leaves (`p0012`–`p0302`) via local Tesseract + Pro JSONL scan corrections (0 skipped patches); normalized |
| Stage 3 (verify & judge) | 2026-12-07 | gemini-flash / gemini-pro | p0007–p0302 (296 leaves) | Flash verify: 2 changes (`p0018` `;`, `p0181` blank line, 0 skipped); blind Pro judge: 1 spot on 1 page (`p0018` -> `verified`, high); normalized & copied to `pages/` |
| Stage 4 (structure, audit & preflight) | 2026-12-07 | jesuit2 + coordinator | p0007–p0302 (296 leaves) | Confirmed `p0018` judge spot (0 overturns); `worddiff.py` (`djvu=67755`, `ours=65351`, `flagged=151`, 0 real drops) + deep vocab diff (0 drops/misreads); verified all 33 headings (fixed `# VI`, `# VIII`), 3 `[[corr]]` marks (`p0278`, `p0300`, `p0302`), 14 hyphen joins (`keep_hyphens: []`), 24 full-page spot-reads, `book.json` (`39` divisions, `notes_on_text` listing all 291 fallback pages); full `preflight.py`: `PASS` (`0 to fix, 0 waived`, W3C `epubcheck` 0/0/0, LibreOffice ODT ok); rendered HTML (`index.html`, `01.html`, `04.html`, `15.html`, `36.html`) visually checked |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-07 | `preflight PASS: romance-of-a-jesuit-mission-sanford v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, accents 2, serial-commas 2, missing-stop 3 — tools@c9c1c313 2026-12-07` | Corpus sampled audits (`data/audits.json`) | First publication (90th novel) |
