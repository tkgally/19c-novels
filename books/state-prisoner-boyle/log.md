# The State Prisoner: A Tale of the French Regency — Mary Louisa Boyle (1837)

IA: `stateprisonertal01boyl` (Vol. I, 326 leaves) and `stateprisonertal02boyl` (Vol. II, 322 leaves), University of Illinois Urbana-Champaign (648 leaves total).
Drive cache folder: `1z3rAyWqKIcIPIjq9eudANSsB62vnIJ7t` (`19C Novels/state-prisoner-boyle`, 13 zip parts, 648 working pages).
Eligibility: re-checked 2026-12-14 — original English historical novel published in 1837 (`1700 <= 1837 <= 1913`), author Mary Louisa Boyle (1810–1890, died >70 years ago). Re-checked Project Gutenberg (author ID 52325 has only *Mary Boyle, Her Book* and 4 portrait catalogues; no *The State Prisoner*), Standard Ebooks, English Wikisource (0 hits), Faded Page, Penn Online Books Page, and Open Library (`OL6718805W`): only 1837/1838 editions and 2010–2016 POD scan reprints (Arkose Press / Creative Media Partners); no free digital reading edition and no post-1914 reset print edition.

## Status
Published v1 (2026-12-14) — full `preflight.py` PASS (`0 to fix, 0 waived`; W3C `epubcheck` 0/0/0, LibreOffice ODT->PDF OK) and rendered HTML visual inspection complete (`index.html`, `01.html` title page, `02.html` dedication, `04.html`/`22.html` Volume I & II part covers, `05.html`/`23.html` opening chapters, `10.html` verse stanzas, `41.html` Conclusion, `cover.jpg`).

## Page map

### Volume I (`stateprisonertal01boyl`, offset 0, 326 leaves `p0000`–`p0325`)
- `p0000` hidden (Delete)
- `p0001` front marbled board (no printed title) · `p0002` UIUC bookplate · `p0003` circulation slip · `p0004`–`p0006` blank flyleaves
- `p0007` Title page (Vol. I, Saunders and Otley, 1837) · `p0008` title verso (printer imprint: `WHITING, BEAUFORT HOUSE, STRAND.`)
- `p0009` Dedication (`TO MY BELOVED MOTHER, … MARY LOUISA BOYLE.`) · `p0010` blank verso (with IA digitization stamp)
- `p0011`–`p0012` Preface (pp. [v]–vi)
- `p0013`–`p0314` Volume I body text (pp. [1]–302, Chapters I–XVII; ends `p0314` p. 302 `END OF VOL. I.` + printer imprint)
- `p0315`–`p0319` blank verso/flyleaves · `p0320` back marbled board · `p0321`–`p0325` hidden (Delete, 2 Color Cards, 2 White Cards)
- `hidden_leaves`: `[0, 321, 322, 323, 324, 325]`

### Volume II (`stateprisonertal02boyl`, offset 1000, 322 leaves `p1000`–`p1321`)
- `p1000` hidden (Delete)
- `p1001` front marbled board · `p1002` UIUC bookplate · `p1003`–`p1004` blank flyleaves
- `p1005` Half-title (`THE STATE PRISONER.`) · `p1006` blank verso
- `p1007` Title page (Vol. II, Saunders and Otley, 1837) · `p1008` title verso (printer imprint: `WHITING, BEAUFORT HOUSE, STRAND.`)
- `p1009`–`p1312` Volume II body text (pp. [1]–304, Chapters I–XVIII + `CONCLUSION.` pp. 302–304 `p1310`–`p1312`; ends `p1312` p. 304 `FINIS.` + printer imprint)
- `p1313`–`p1315` blank verso/flyleaf + UIUC preservation slip · `p1316` back board · `p1317`–`p1321` hidden (Delete, 2 Color Cards, 2 White Cards)
- `hidden_leaves`: `[0, 317, 318, 319, 320, 321]`

### Transcription range
`--pages p0007-p0314,p1005-p1312` (308 + 308 = 616 leaves; 25 draft batches of ≤25 pages).

### Scan check
All 17 contact sheets (`sheet-01.jpg`–`sheet-17.jpg`) and 21 full-size leaves (`p0007`, `p0008`, `p0009`, `p0011`, `p0012`, `p0013`, `p0051`, `p0115`, `p0184`, `p0314`, `p1005`, `p1007`, `p1008`, `p1009`, `p1028`, `p1125`, `p1126`, `p1137`, `p1237`, `p1310`, `p1312`) inspected 2026-12-14, plus automated pure-PIL pixel-extent and dark-block tear scan across all 606 text leaves. Printed page numbers run continuously (`2`–`302` in Vol. I, `2`–`304` in Vol. II; zero scandata gaps, zero internal Delete leaves, zero torn corners, zero clipped lines, zero odd-width pages). Problems: none.

## Decisions
- `images/cover.jpg` cropped from full-size colour Vol. I title page (`p0007`, 549×1000 px, JPEG quality 75; front marbled board has no printed title). Visually verified via `view_file`; passes `crop_image.within_limits`.
- No illustrations or decorative woodcut ornaments in either volume (plain typographic rules only).
- Drop-head `THE STATE PRISONER.` above `CHAPTER I.` on `p0013` and `p1009` omitted as running title (`preflight.py` `drop-head-title: ok`).
- Uniform-height printer imprints on `p0008`, `p0314`, `p1008`, `p1312` set in plain capitals `WHITING, BEAUFORT HOUSE, STRAND.` (not `<sc>`).
- Judge/crop resolution: reverted `p0106` `présentiment` → `presentiment` (2x crop confirmed verso show-through); confirmed `p0116` 1-em `C—’s` and removed `[[cont]]` on stanza 3 of *The Exile’s Home* (`p0116`); fixed Pro/Flash slip `p0194` `countenence` → `countenance` (caught by 1-to-1 `_djvu.txt` sweep + 2x crop); marked 30 scan-verified printer’s errors `[[corr]]` across 29 pages (16 word/letter/dittography errors: `p0043`, `p0052`, `p0065`, `p0133`, `p0138`, `p0152`, `p0218`, `p0243`, `p1035`, `p1067`, `p1137`, `p1138`, `p1189` ×2, `p1214`, `p1282`; 14 quotation-mark errors: `p0063`, `p0093`, `p0102`, `p0159`, `p0160`, `p0246`, `p0276`, `p0288`, `p1024`, `p1072`, `p1080`, `p1151`, `p1167`, `p1187`). Kept period spellings and printed French accents (`Fort du Hà`, `Le bêl Inconnu`, `“sweete seasonne”`, `procenium`, `courtseyed`) unmarked.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-14 | — | 648 scanned / 616 to transcribe | Clean UIUC scans; cached in Drive `1z3rAyWqKIcIPIjq9eudANSsB62vnIJ7t` (13 parts); 25 Pro draft batches ready |
| Stage 2 draft | 2026-12-14 | Gemini Pro | 616/616 | 25/25 batches complete (`missing=[]`, `refused=[]`, 0 recitation blocks); `normalize.py` updated 77 files; 25 Flash verify batches prepared |
| Stage 3 verify + judge | 2026-12-14 | Gemini Flash + blind Pro judge | 616/616 | `apply-verify`: 4 applied, 1 skipped (already in draft on `p0144`), 0 unjudged markup/`[[cont]]` edits; blind Pro judge adjudicated 5 spots on 5 pages (`{'verified': 5}`); copied `judge/p*.txt` → `pages/` |
| Stage 4 QA | 2026-12-14 | — | 616/616 | `worddiff.py` (58,453 + 54,924 = 113,377 words) confirmed 0 dropped lines/sentences; 1-to-1 `_djvu.txt` + corpus-dict sweep + 2x crop checks caught `p0194` `countenance`, reverted `p0106` show-through `présentiment`, verified all 30 `[[corr]]` markings; `compile_book.py` built 42 divisions; Python `preflight.py --skip-epubcheck --skip-odt -v` passed with 0 to fix, 0 waived |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-14 | `preflight PASS: state-prisoner-boyle v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, folios 1, accents 5, rare-forms 1, serial-commas 4 — tools@17b3fe5dd 2026-12-14` | — | First publication (2 volumes combined, 616 leaves, 113,626 reading words, 30 `[[corr]]`); rendered HTML visually checked |
