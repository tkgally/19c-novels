# The Scandinavian Ring — John Pomeroy [Anne Denn Pollard] (1871)

IA: `scandinavianring01pome`, `scandinavianring02pome`, `scandinavianring03pome` (University of Illinois Urbana-Champaign; 300 + 300 + 312 = 912 leaves total; 868 transcribed leaves).
Eligibility: re-checked 2026-12-14 — passes all 5 rules. No free digital reading edition on Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, A Celebration of Women Writers, The Online Books Page, or quoted-phrase web search (“The parting from the old house took place so early”: 0 hits). Only the 1871 Tinsley Brothers first edition and modern POD scan reprints (Hansebooks, Anatiposi) exist; no post-1914 non-POD print edition. Author Anne Denn Pollard (1831–1893, writing as “John Pomeroy” per *At the Circulating Library*) died more than 70 years ago.

## Status
Stage reached: Stage 2 complete (`868/868` drafted & normalized: 79 direct Pro + 3 verified blank versos + 786 OCR fallback via Pro JSONL, 0 skipped) and Stage 3 Flash verification prepared (`35` batches) | Next step: Stage 3 Gemini Flash second-pass verification (`verify/batches/batch-01.md`–`batch-35.md`).

## Page map
- **Volume I (`scandinavianring01pome`, `p0000`–`p0299`, 300 leaves; `hidden_leaves`: `[0, 295, 296, 297, 298, 299]`):**
  - `p0000` Delete (black scanner frame) · `p0001` plain blind-stamped cloth cover (untitled) · `p0002` UIUC bookplate (`823 P77s v.1`) · `p0003`–`p0004` blank endpapers
  - `p0005` half-title (`THE SCANDINAVIAN RING. / VOL. I.`) · `p0006` verso (IA digitization stamp, blank in print)
  - `p0007` title page (`THE SCANDINAVIAN RING. / A Novel. / BY JOHN POMEROY … LONDON: TINSLEY BROTHERS … 1871.`) · `p0008` verso (`JOHN CHILDS AND SON, PRINTERS.`)
  - `p0009`–`p0010` `CONTENTS OF VOL. I.` (Chapters I–XXI)
  - `p0011`–`p0290` body text pp. [1]–280 (`CHAPTER I.` through `CHAPTER XXI.`, ending `END OF VOL. I.` + `JOHN CHILDS AND SON, PRINTERS.`)
  - `p0291`–`p0293` blank endpapers · `p0294` back cover (UIUC barcode) · `p0295` Delete · `p0296`–`p0299` colour/white cards
- **Volume II (`scandinavianring02pome`, `p1000`–`p1299`, 300 leaves; `hidden_leaves`: `[0, 278, 279, 295, 296, 297, 298, 299]`):**
  - `p1000` Delete · `p1001` plain cover · `p1002` UIUC bookplate (`v.2`) · `p1003`–`p1004` blank endpapers
  - `p1005` half-title (`VOL. II.`) · `p1006` verso (IA stamp) · `p1007` title page (`VOL. II.`) · `p1008` verso (`JOHN CHILDS AND SON, PRINTERS.`)
  - `p1009`–`p1010` `CONTENTS OF VOL. II.` (Chapters I–XVII)
  - `p1011`–`p1277` body text pp. [1]–267 (`CHAPTER I.` through part of `CHAPTER XVI.`)
  - `p1278`–`p1279` Delete (uncropped duplicate scans of pp. 266–267; excluded from transcription; verified exact continuity from `p1277` “Robert’s forehead was paler; but he” → `p1280` “made no demonstration, and let his friend”)
  - `p1280`–`p1290` body text pp. 268–278 (`CHAPTER XVI.`–`CHAPTER XVII.`, ending `END OF VOL. II.` + `JOHN CHILDS AND SON, PRINTERS.`)
  - `p1291`–`p1293` blank endpapers · `p1294` back cover · `p1295` Delete · `p1296`–`p1299` colour/white cards
- **Volume III (`scandinavianring03pome`, `p2000`–`p2311`, 312 leaves; `hidden_leaves`: `[0, 307, 308, 309, 310, 311]`):**
  - `p2000` Delete · `p2001` plain cover · `p2002` UIUC bookplate (`v.3`) · `p2003`–`p2004` blank endpapers
  - `p2005` half-title (`VOL. III.`, with handwritten owner inscription at top-right to omit) · `p2006` verso (IA stamp) · `p2007` title page (`VOL. III.`) · `p2008` verso (`JOHN CHILDS AND SON, PRINTERS.`)
  - `p2009` `CONTENTS OF VOL. III.` (Chapters I–XIII) · `p2010` blank verso
  - `p2011`–`p2302` body text pp. [1]–292 (`CHAPTER I.` through `CHAPTER XIII.`, ending `THE END.` + `JOHN CHILDS AND SON, PRINTERS.`)
  - `p2303`–`p2305` blank endpapers · `p2306` back cover · `p2307` Delete · `p2308`–`p2311` colour/white cards

Scan check: all 23 contact sheets (`sheet-01.jpg`–`sheet-23.jpg`), automated pixel-extent/ink-height/darkness scan across all 850 body leaves (0 dark blots, 0 odd widths, every short leaf verified as a normal chapter ending), and 18 full-size leaves across all 3 volumes (`p0007`, `p0009`, `p0011`, `p0024`, `p0027`, `p0290`, `p1007`, `p1011`, `p1071`, `p1277`, `p1278`, `p1280`, `p1290`, `p2007`, `p2011`, `p2140`, `p2265`, `p2302`) visually checked 2026-12-14; problems: none.

## Decisions
- **Cover image:** outer cloth cover (`p0001`) has no readable title text, so `images/cover.jpg` is cropped from the full-size colour Volume I title page (`p0007`). No woodcut ornaments or illustrations appear in any volume (only plain typographic rules).
- **Chapter openings:** each chapter opens with a 2-line drop initial followed by FULL CAPITALS (`I AM`, `COMFORTED`, `LEAVING`), which are transcribed in full capitals (not `<sc>`) per `notes/lessons.md`.
- **Printed house style:** John Childs and Son prints `Mr`, `Mrs`, `St` without periods, single quotation marks for speech, and numbered signatures (`VOL. I.   1`, `2`, …) at the foot of signature-opening pages (omitted from text; page 1 of each volume is unnumbered in the header → `[[page ?]]`).
- **Transcribed `--pages` ranges (868 leaves, 35 batches of 25):** `p0005-p0290,p1005-p1277,p1280-p1290,p2005-p2302`.
- **OCR fallback:** Direct Pro drafting hit frequent recitation blocks (5 of 8 probe batches), so 786 remaining non-blank pages were routed through `tools/ocr_fallback.py` (`tesseract` + Gemini Pro JSONL corrections, 15 batches `fb-01`–`fb-15`, 0 blocks, 0 skipped patches after fixing 2 find-string formatting typos on `p1150` and `p2078` verified against scans); recorded in `draft/fallback.json` and to be noted in `book.json` `notes_on_text`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-14 | — | 912 scanned / 868 to draft | All 23 contact sheets + pixel-extent check + 18 full leaves clean; Drive cache uploaded (19 parts); 35 draft batches ready |
| Stage 2 draft | 2026-12-14 | Gemini Pro + `ocr_fallback.py` | 868/868 | 79 direct Pro + 3 verified blank versos (`p1006`, `p2006`, `p2010`) + 786 Tesseract + Pro JSONL fallback (`fb-01`–`fb-15`, 0 skipped); `check-draft` 868/868 complete; `normalize.py` 25 files changed; 35 verify batches ready |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
