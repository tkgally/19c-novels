# The Scandinavian Ring — John Pomeroy [Anne Denn Pollard] (1871)

IA: `scandinavianring01pome`, `scandinavianring02pome`, `scandinavianring03pome` (University of Illinois Urbana-Champaign; 300 + 300 + 312 = 912 leaves total; 868 transcribed leaves).
Eligibility: re-checked 2026-12-14 — passes all 5 rules. No free digital reading edition on Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, A Celebration of Women Writers, The Online Books Page, or quoted-phrase web search (“The parting from the old house took place so early”: 0 hits). Only the 1871 Tinsley Brothers first edition and modern POD scan reprints (Hansebooks, Anatiposi) exist; no post-1914 non-POD print edition. Author Anne Denn Pollard (1831–1893, writing as “John Pomeroy” per *At the Circulating Library*) died more than 70 years ago.

## Status
Published v1 (2026-12-14) — full `preflight.py` PASS (`0 to fix, 0 waived`; W3C `epubcheck` 0/0/0, LibreOffice ODT->PDF OK) and rendered HTML visual inspection complete (`index.html`, `01.html` title page, `02.html`/`24.html`/`42.html` Volume I–III part covers, `03.html`/`25.html`/`43.html` opening chapters, `10.html` French blockquote, `55.html` final chapter, `cover.jpg`).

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
- **Chapter openings:** pixel-height measurements (`p0011` `AM` = 32 px vs `M`/`L` = 32 px; `p1011` `OMFORTED` = 31–33 px vs x-height 20 px) and zoomed crops across all 3 volumes confirm 2-line drop initials followed by FULL CAPITALS (`I AM`, `COMFORTED`, `LEAVING`, `McLAUGHLAN` consistently on `p2094`, `p2108`, `p2259`), NOT `<sc>`. Blind Pro judge agreed 13/13; reverted judge's `<sc>` picks on `p1007` (`AUTHOR OF…`) and `p2302` (`JOHN CHILDS AND SON, PRINTERS.`) to uniform all-caps matching all other title pages and imprints.
- **Printed house style:** John Childs and Son prints `Mr`, `Mrs`, `St` without periods, single quotation marks for speech (`‘…’`, double `“…”` nested), and numbered signatures (`VOL. I.   1`, `2`, …) at the foot of signature-opening pages (omitted; p. 1 of each volume is `[[page ?]]`). Dropped redundant drop-head `THE SCANDINAVIAN RING.` on `p0011`.
- **Transcribed `--pages` ranges (868 leaves, 35 batches of 25):** `p0005-p0290,p1005-p1277,p1280-p1290,p2005-p2302`.
- **OCR fallback:** Direct Pro drafting hit frequent recitation blocks (5 of 8 probe batches), so 786 remaining non-blank pages were routed through `tools/ocr_fallback.py` (`tesseract` + Gemini Pro JSONL corrections, 15 batches `fb-01`–`fb-15`, 0 blocks, 0 skipped patches after fixing 2 find-string formatting typos on `p1150` and `p2078` verified against scans); recorded in `draft/fallback.json` and `book.json` `notes_on_text`.
- **Stage 4 QA & corrections (15 total `[[corr]]`):** Every `[[corr]]` verified on zoomed scan crops: `p0020` (`remember-|remembering.`), `p0236` (`hair.”|hair.”’`), `p0256` (`nim|him`), `p1150` (`en’|on`), `p1151` (`sa whim|saw him`), `p1158` (`life’|life.’`), `p1173` (`‘It|It`), `p1216` (`do,|do.`), `p1268` (`seldom.|seldom,`), `p1276` (`Robert?|Robert?’`), `p2022` (`I|‘I`), `p2046` (`daugther|daughter`), `p2065` (`.|.’`), `p2179` (`not not|not`), `p2261` (`withouther|without her`). Preserved `p1160` `None of` (faint ink speck, not period), `p2246` `a that little further still`, French travel-extract orthography (`p0024`–`p0026`, `p0108`–`p0115`), `p1113` `sorel`, `p2160` `winge`, `p2267` `fays`, and `keep_hyphens: ["p0042", "p0133", "p0216", "p1215"]`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-14 | — | 912 scanned / 868 to draft | All 23 contact sheets + pixel-extent check + 18 full leaves clean; Drive cache uploaded (19 parts); 35 draft batches ready |
| Stage 2 draft | 2026-12-14 | Gemini Pro + `ocr_fallback.py` | 868/868 | 79 direct Pro + 3 verified blank versos (`p1006`, `p2006`, `p2010`) + 786 Tesseract + Pro JSONL fallback (`fb-01`–`fb-15`, 0 skipped); `check-draft` 868/868 complete; `normalize.py` 25 files changed; 35 verify batches ready |
| Stage 3 verify & judge | 2026-12-14 | Gemini Flash + Gemini Pro (blind judge) | 868/868 | Flash: 52 applied, 0 skipped; 26 judged spots (`draft`: 15, `verified`: 11); all unjudged Flash edits & judge spots crop-checked |
| Stage 4 QA | 2026-12-14 | main + scan crops | 868/868 | `worddiff.py` + 1-to-1 `_djvu.txt` + corpus hapax sweeps (0 dropped lines); 23 verified page edits (15 total `[[corr]]`); `preflight --skip-epubcheck --skip-odt` 0 to fix, 0 waived |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-14 | `preflight PASS: scandinavian-ring-pomeroy v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, joins 1, folios 2, quote-balance 18, contents 1, verse-joins 5, accents 26, rare-forms 25, serial-commas 5, missing-stop 1, lowercase-after-stop 1, catchwords 1 — tools@3b5d226bd 2026-12-14` | — | First publication (3 volumes combined, 868 leaves, 123,355 reading words, 79 Pro direct + 3 blank versos + 786 `ocr_fallback.py`, 15 `[[corr]]`); rendered HTML visually checked |
