# The Wonderful Wheel — Mary Tracy Earle (1896)

IA: wonderfulwheelan00earl (University of Illinois Urbana-Champaign; 176 leaves).
Eligibility: re-checked 2026-12-25 via `ia.py meta wonderfulwheelan00earl` and `data/queue.json` record: original English novel by Mary Tracy Earle (1864–1955), published 1896 (New York: The Century Co., 1 vol.), complete 300 ppi UIUC scan (176 leaves, `_jp2.zip`, `_scandata.xml`, `_djvu.txt`). No free digital reading edition or post-1914 print edition found. Rule 5 met (pre-1914).

## Status
Stage reached: preflight PASS (0 to fix, 0 waived), worddiff clean (0 dropped lines), HTML checked | Next step: publish (`@publisher`)

## Page map
- `p0000`: colour card
- `p0001`: front cover (decorative cloth cover)
- `p0002`: inside front cover with University of Illinois Library bookplate
- `p0003`: library checkout slip
- `p0004`–`p0006`: blank / patterned endpapers and flyleaves
- `p0007`: inscribed flyleaf (handwritten inscription: “Gratefully inscribed to the University of Illinois by Mary Tracy Earle, Class of 1885.”)
- `p0008`: blank
- `p0009`: half-title (“THE WONDERFUL WHEEL”)
- `p0010`: blank
- `p0011`: title page (“THE WONDERFUL WHEEL / BY / MARY TRACY EARLE / NEW YORK / THE CENTURY CO. / 1896”) with Century Co. publisher’s device
- `p0012`: copyright page (“Copyright, 1896, by The Century Co.” / “THE DE VINNE PRESS.”)
- `p0013`: dedication (“TO / FOUR LITTLE FIDDLERS”)
- `p0014`: blank
- `p0015`: second half-title (“THE WONDERFUL WHEEL”)
- `p0016`: blank
- `p0017`–`p0168`: body text, printed pp. 1–152, continuous, ending `THE END.` on `p0168` (p. 152). Note: IA `_scandata.xml` misnumbers trailing blank leaves up to “157”, but printed text ends cleanly at p. 152.
- `p0169`–`p0173`: blank / patterned back flyleaves and endpaper
- `p0174`: inside back cover with library barcode
- `p0175`: colour card

Chapters (11 total):
- Chapter I (`p0017`, p. 1): A Hoodoo Potter
- Chapter II (`p0033`, p. 17): The Santa Claus Girl
- Chapter III (`p0045`, p. 29): “Tournez Toujours”
- Chapter IV (`p0055`, p. 39): Clay in the Hands of the Potter
- Chapter V (`p0069`, p. 53): A White Glow in the Dark
- Chapter VI (`p0077`, p. 61): The Fiddler’s Little Angels
- Chapter VII (`p0089`, p. 73): The Rebuilding of Trascan
- Chapter VIII (`p0107`, p. 91): The Flower-Pots Take Part
- Chapter IX (`p0127`, p. 111): The Wings of the Black Fear
- Chapter X (`p0139`, p. 123): The Loneliness of Troululu
- Chapter XI (`p0159`, p. 143): The Wheel of the Bon Dieu

Scan check: all 5 contact sheets (`sheet-01.jpg`–`sheet-05.jpg`) and full-size sample (`p0001`, `p0011`, `p0012`, `p0013`, `p0017`, `p0035`, `p0055`, `p0075`, `p0100`, `p0125`, `p0145`, `p0168`, `p0169`, `p0173`) checked 2026-12-25; pixel-extent check across all 176 leaves found 0 size anomalies and 0 short/torn pages. Problems: none.

## Decisions
- Text leaves drafted: `p0009`–`p0168` (160 leaves; leaves `p0000`–`p0008` and `p0169`–`p0175` are colour cards, covers, library slips, blank endpapers, and a handwritten inscription flyleaf).
- Chapter openings have decorative initial boxes followed by remaining letters of the first word in full capitals (e.g., `THE` on `p0017`, `IN` on `p0055`); transcribed in full capitals per `notes/lessons.md`.
- Cover image: `images/cover.jpg` (597×1000) cropped from the full-colour front cover (`p0001`), which shows a clearly readable title (“THE WONDERFUL WHEEL”). Carousel kind: `cover`.
- Ornament: `images/p0011-1.jpg` (299×360) cropped from the Century Co. publisher’s device on the title page (`p0011`) and listed in `book.json` `ornaments`.
- Removed repeated drop-head book title `[[center]] THE WONDERFUL WHEEL` above `# Chapter I` on `p0017`.
- Added `"keep_hyphens": ["p0051"]` for `sewing-machine`.
- Zoomed crop checks confirmed:
  - `p0070`: faint diagonal fiber/speck after `Giacomo` is not a comma -> removed comma (`Giacomo sang her to sleep`).
  - `p0110`: `any-’ow` across line break closed to `any’ow`.
  - `p0056`: `“’Ow is yo’ uncle?”` verified (skipped fallback patch already resolved by Flash).
  - `p0143`: `“’cause papa said so.` verified (skipped fallback patch already resolved by Flash).
  - `p0086`: `I did ’n know` and `jus’ cause` printed literally as shown; kept verbatim.
  - `p0058`: `troubl’.` dialect; `p0100`: `’boud dat cat` dialect; `p0110`: `treadin’` dialect.
  - `p0140`, `p0151` (`window.’`), `p0160`→`p0161`: printed quote irregularities kept verbatim.
  - `p0051`→`p0052`: song/verse continues across page break; `[[cont]]` kept.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-25 | Gemini Pro | 23 (`p0009`–`p0016`, `p0034`–`p0038`, `p0109`, `p0159`–`p0160`, `p0162`–`p0168`) | Heavy recitation blocks across batches 1–6 |
| Draft (fallback) | 2026-12-25 | Tesseract + Gemini Pro JSONL | 137 (`p0017`–`p0033`, `p0039`–`p0108`, `p0110`–`p0158`, `p0161`) | 0 recitation blocks; 2 skipped patches (`p0056`, `p0143`) verified on scan |
| Verify | 2026-12-25 | Gemini Flash | 160 | 11 corrections applied (`4` markup, `7` punctuation), 0 skipped, 0 length outliers |
| Judge | 2026-12-25 | Gemini Pro (blind A/B) | 7 spots on 7 pp | `6` verified, `1` draft; 2 items in `report.txt` (`p0070` low, `p0110` medium) checked on scan crops |
| Worddiff | 2026-12-25 | `tools/worddiff.py` | 160 (`p0`) | `djvu=32256 ours=31283 flagged=23` — 0 dropped lines/sentences (all flagged items are front-matter library slip OCR noise or running headers) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-25 | `preflight PASS: wonderful-wheel-earle v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, quote-balance 3, verse-joins 1, rare-forms 3, serial-commas 2 — tools@5f2032a5b 2026-12-25` | — | Ready to publish; 30,159 words; 0 `[[corr]]`; 0 `〓`; W3C epubcheck 0/0/0; LibreOffice ODT OK |
