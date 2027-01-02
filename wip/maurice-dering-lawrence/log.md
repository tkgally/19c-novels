# Maurice Dering; or, The Quadrilateral: A Novel — George Alfred Lawrence (1864)

IA: `mauricederingorq01lawr` (Vol. I, 278 leaves) and `mauricederingorq02lawr` (Vol. II, 268 leaves), University of California Libraries, 400 ppi.
Eligibility: re-checked 2027-01-01: `check_duplicate.py` PASS — 0 matches ≥ 10.0% across 441 published novels (highest: `beauforts-berkley`, 0.01% = 2/29696 shared 8-word sequences).

## Status
Stage reached: Preflight PASS (ready to publish) | Next step: `@publisher` runs `publish.py` and `carousel.py add`

## Page map
### Volume I (`mauricederingorq01lawr`, offset 0, `p0000`–`p0277`, 278 leaves)
IA `_scandata.xml` `hidden_leaves` (`addToAccessFormats="false"`): `[0, 273, 274, 275, 276, 277]`.
- `p0000` colour card (hidden)
- `p0001` pastedown / barcode
- `p0002` UCLA library bookplate (Sir W. G. Gordon Cumming Bart.)
- `p0003` Vol. I title page (`kind: "titlepage"`)
- `p0004` printer’s imprint (`LONDON / BRADBURY AND EVANS, PRINTERS, WHITEFRIARS.`)
- `p0005`–`p0006` CONTENTS. (Chapters I–XIV)
- `p0007`–`p0265` body text (printed pp. [9]–267; `p0265` ends `END OF VOL. I.` + Bradbury and Evans colophon)
- `p0266`–`p0269` blank endpapers
- `p0270` library stamp / rear
- `p0271` rear pastedown / call number slip
- `p0272` rear board
- `p0273`–`p0277` hidden leaves

### Volume II (`mauricederingorq02lawr`, offset 1000, `p1000`–`p1267`, 268 leaves)
IA `_scandata.xml` `hidden_leaves` (`addToAccessFormats="false"`): `[0, 263, 264, 265, 266, 267]`.
- `p1000` colour card (hidden)
- `p1001` pastedown / barcode
- `p1002` UCLA library bookplate (Sir W. G. Gordon Cumming Bart.)
- `p1003`–`p1006` blank leaves
- `p1007` half-title (`kind: "front", "reading": false`)
- `p1008` blank verso
- `p1009` Vol. II title page
- `p1010` printer’s imprint (`LONDON; / BRADBURY AND EVANS, PRINTERS, WHITEFRIARS.`)
- `p1011`–`p1012` CONTENTS. (Chapters I–XV; `kind: "contents", "reading": false`)
- `p1013`–`p1256` body text (printed pp. [7]–250; `p1256` ends `THE END.` + Bradbury and Evans colophon)
- `p1257`–`p1259` blank endpapers
- `p1260` date due slip
- `p1261` rear pastedown / call number
- `p1262` rear board
- `p1263`–`p1267` hidden leaves

Transcribed range: `p0003-p0265,p1007-p1256` (513 leaves: 263 in Vol. I + 250 in Vol. II; `p1008` is blank verso).
Drive cache: folder `1JUbx0L3Y18qJygEnqrDIT8xW4tJ5NHkJ` (`maurice-dering-lawrence`), 13 zip parts (97.0 MB).
Scan check: all 14 contact sheets (`sheet-01.jpg`–`sheet-14.jpg`), full-leaf pixel-extent height scan across all 546 leaves, and full-size samples (`p0003`, `p0005`, `p0007`, `p0134`, `p0265`, `p1007`, `p1009`, `p1013`, `p1135`, `p1256`) checked 2027-01-01; problems: none.

## Decisions
- Two-volume novel published as a single digital volume with `parts` for Volume I (`before: p0007`) and Volume II (`before: p1013`); Vol. II front matter (`p1007`–`p1010`) and contents (`p1011`–`p1012`) marked `reading: false`.
- `images/cover.jpg` extracted from colour full-resolution Vol. I title page (`p0003`, 629×999 px, q=75).
- `source.hidden_leaves` and `source.items[*].hidden_leaves` set strictly to `_scandata.xml` `addToAccessFormats="false"` leaves only.
- Drop-head titles above `# Chapter I.` on `p0007` and `p1013` removed.
- `keep_hyphens`: `p0010` (`title-page`), `p0116` (`self-exaltation`), `p1083` (`self-possession`), `p1164` (`side-gate`).
- Verified scan fixes / printed typos marked `[[corr]]`:
  - `p0015`: restored `<i>…</i>` on 2-line verse (Flash erroneously removed).
  - `p0018`: `[[corr ture|true]]`.
  - `p0031`: kept `béte` (acute accent verified on magnified crop).
  - `p0054`: `[[corr Price|Paice]]`.
  - `p0093`: removed ink blot misread as period in `took. any` → `took any`.
  - `p0155`: fixed `téte-à-tête` → `tête-à-tête` (circumflex verified on magnified crop).
  - `p0191`: `[[corr Everbody|Everybody]]`.
  - `p0214`: `[[corr that that|that]]`.
  - `p0223`: `[[corr such such|such]]`.
  - `p1027`: `[[corr ioy|joy]]`.
  - `p1045`: `[[corr shive|shiver]]`.
  - `p1072`: `[[corr ong|long]]`.
  - `p1078`: restored `(<i>why—he himself, perhaps, could not have told</i>)` and marked `[[corr tha tparticular|that particular]]`.
  - `p1080`: removed `[[cont]]` after `<verse>` and marked `[[corr of more|more]]`.
  - `p1132`: `[[corr ast|last]]`.
  - `p1188`: `[[corr Frofundis|Profundis]]`.
- Verified genuine / kept as printed: `p0064` (`gentleman-coper`), `p0145` (`keeling over`), `p1038` (`pair of braches`), `p1073`/`p1103` (`Hélène`/`Helène`), `p1092` (`CHAPTER II.` heading kept as printed, noted in `notes_on_text`), `p1252` (`Lass sie ruh’n, die Todten.`).
- `worddiff.py` against IA `*_djvu.txt`: Vol. I `djvu=48469 ours=47269 flagged=4` (all library stamps/running heads); Vol. II `djvu=44866 ours=44006 flagged=2` (all library bookplates/date-due slips). Zero dropped lines or sentences.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2027-01-01 | Pro | 513 | 513/513 complete, 0 recitation blocks; 253 normalized |
| Verify | 2027-01-01 | Flash | 513 | 10 corrections applied, 0 skipped; 503 `NONE` |
| Judge | 2027-01-01 | Pro | 6 spots | 5 verified, 1 draft; 2 report items checked on magnified crops (`p0031` béte, `p0155` tête-à-tête) |
| Preflight | 2027-01-02 | — | 513 | `PASS` — 0 to fix, 0 waived; epubcheck 0/0/0; ODT ok |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: maurice-dering-lawrence v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, joins 1, folios 1, quote-balance 2, accents 3, misprints 1, rare-forms 4, serial-commas 1, missing-stop 5, lowercase-after-stop 2, catchwords 1 — tools@ec64399c0 2027-01-02` | — | First publication. |
