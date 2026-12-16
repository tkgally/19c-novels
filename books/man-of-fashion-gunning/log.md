# The Man of Fashion; A Tale of Modern Times — Elizabeth Gunning (1815)

IA: `manoffashiontale01gunn` (Vol. I; University of Connecticut Libraries; 206 leaves) and `manoffashiontale02gunn` (Vol. II; University of Connecticut Libraries; 204 leaves including 2 `Delete` leaves = 202 normal leaves).
Eligibility: re-checked 2026-12-16: original English Regency novel (London: Printed for M. Jones, 5, Newgate Street, 1815; printed by W. Flint, Old Bailey, London; 2 vols.; by Elizabeth Gunning [Plunkett], 1769–1823). Complete 650 ppi scans on IA with `_jp2.zip`; no free digital reading edition; no post-1914 trade/scholarly print edition.

## Status
Stage reached: Stage 4 (ready to publish) | Next step: Publication (`tools/publish.py`).

## Page map

### Volume I (`manoffashiontale01gunn`, offset 0, 206 leaves: `p0000`–`p0205`)
- `p0000`: colour card (hidden)
- `p0001`: front cover (plain black library cloth rebinding, no title)
- `p0002`–`p0006`: library endpapers, IA digitization notice, blank
- `p0007`: half-title (`THE MAN OF FASHION ; &c.`)
- `p0008`: blank (`[[blank]]` placeholder)
- `p0009`: title page (`THE MAN OF FASHION ; A Tale OF MODERN TIMES. IN TWO VOLUMES. VOL. I. BY THE LATE MISS GUNNING. LONDON : PRINTED FOR M. JONES, 5, NEWGATE STREET. 1815.`)
- `p0010`: title verso printer’s imprint (`W. Flint, Printer, Old Bailey, London.`)
- `p0011`: dedication title (`TO BEAUTY, INNOCENCE, AND TRUTH : TO HER ROYAL HIGHNESS THE PRINCESS CHARLOTTE OF WALES.`)
- `p0012`: blank (`[[blank]]` placeholder)
- `p0013`–`p0017`: dedication poem (`THE FABLE OF THE TREES`, pp. [vii]–xi)
- `p0018`: blank (`[[blank]]` placeholder)
- `p0019`–`p0197`: Volume I body, pp. [1]–179 (`END OF THE FIRST VOLUME.`)
- `p0198`: printer’s imprint (`W. Flint, Printer, Old Bailey, London.`)
- `p0199`–`p0204`: blanks, library barcode endpaper, back cover
- `p0205`: colour/target card (hidden)

### Volume II (`manoffashiontale02gunn`, offset 1000, 204 leaves: `p1000`–`p1203`)
- `p1000`: colour card (hidden)
- `p1001`: front cover (plain black library cloth rebinding)
- `p1002`–`p1006`: library endpapers, IA digitization notice, blank
- `p1007`: half-title (`THE MAN OF FASHION ; &c.`)
- `p1008`: blank (`[[blank]]` placeholder)
- `p1009`: title page (`VOL. II.`)
- `p1010`: title verso printer’s imprint (`W. Flint, Printer, Old Bailey, London.`)
- `p1011`–`p1017`: Volume II body, pp. [1]–7
- `p1018`–`p1019`: `Delete` in `_scandata.xml` — uncropped duplicate scans of printed pp. 6–7 (excluded from transcription; hidden)
- `p1020`–`p1194`: Volume II body, pp. 8–182 (`THE END.` + `W. Flint, Printer, Old Bailey, London.`). Note: `_scandata.xml` misread printed p. 172 (`p1184`) as 174 and left p. 173 (`p1185`) blank, but full-size visual inspection confirms continuous printed pp. 171 (`p1183`), 172 (`p1184`), 173 (`p1185`), 174 (`p1186`).
- `p1195`–`p1196`: publisher’s catalogue (`BOOKS PUBLISHED BY M. JONES, 5, NEWGATE STREET.`, items I–VII; excluded from transcription)
- `p1197`–`p1202`: blanks, library barcode endpaper, back cover
- `p1203`: colour/target card (hidden)

Scan check: all 11 contact sheets and 21 full-size leaves (`p0001`, `p0009`, `p0011`, `p0013`, `p0019`, `p0120`, `p0197`, `p1009`, `p1011`, `p1016`, `p1017`, `p1018`, `p1019`, `p1020`, `p1183`–`p1187`, `p1194`, `p1195`) checked 2026-12-16; ink bounding-box check across all 361 body leaves found 0 outliers (median height 0.901, min 0.739 on `p1187`); problems: none.

## Decisions
- Cover image: Volume I title page (`p0009`, `--full` colour) used for `images/cover.jpg` (574×1000) because the volume is in a plain black library rebinding with no cover title.
- Excluded from transcription: endpapers/boards/colour cards, Vol. I trailing imprint leaf `p0198`, Vol. II `Delete` duplicate pair `p1018`–`p1019`, and Vol. II trailing 2-page M. Jones publisher’s catalogue `p1195`–`p1196`. Blank internal versos `p0008`, `p0012`, `p0018`, `p1008` stored as `[[blank]]` placeholders.
- Exact transcription range: `p0007,p0009-p0011,p0013-p0017,p0019-p0197,p1007,p1009-p1017,p1020-p1194` (373 text leaves + 4 blank verso placeholders = 377 page files).
- Stage 4 scan audit: reverted bogus Flash italic-punctuation splits on `p0185`, `p0186`, `p0194`; restored missed italics on `p1030` (`<i>self seeking</i> the <i>poorest means of indulgence</i>`); removed erroneous `[[cont]]` on `p1085`; verified small-caps `<sc>to</sc>` on `p1081`; normalized uniform all-caps imprint line on `p0009` and `p1009`; moved parentheses outside `<i>…</i>` on `p1108`; restored missing word space in `I par-` on `p1091`; added `keep_hyphens: ["p0049", "p1130"]` (`drawing-room`, `pre-engaged`); marked 4 unmistakable printer’s errors (`p0016` `Scdition`→`Sedition`, `p0125` `another!`→`another!”`, `p1091` `surprise.”`→`surprise.`, `p1164` `mulberry.`→`mulberry.”`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-16 | Gemini Pro | 373 | 373/373 direct (0 recitation blocks) |
| Verify | 2026-12-16 | Gemini Flash | 373 | 9 edits across 373 leaves |
| Judge | 2026-12-16 | Gemini Pro | 4 | 4 blind spots on 4 pages (`draft`: 1, `verified`: 2, `hand`: 1) |
| Stage 4 | 2026-12-16 | Gemini | 377 | `worddiff.py` PASS (0 dropped lines in Vol. I & II); 4 `[[corr]]` marks; HTML verified; `preflight.py` PASS (0 waivers) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: man-of-fashion-gunning v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, folios 1, verse-joins 4, serial-commas 1 — tools@c99cc37b6 2026-12-16` | — | 49,001 reading words; 7 reading divisions (10 total); 4 `[[corr]]` |
