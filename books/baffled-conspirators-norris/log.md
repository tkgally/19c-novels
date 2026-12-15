# The Baffled Conspirators: A Novel — W. E. Norris (1890)

IA: `baffledconspirat00norr` (The Library of Congress; 302 leaves, 300 ppi).
Eligibility: re-checked 2026-12-15: original English novel published 1890 by W. E. Norris (William Edward Norris, 1847–1925); no digital reading edition on Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, or Online Books Page; no post-1914 non-POD print edition (only 1890 editions and POD scan reprints such as British Library Historical Print Editions and Forgotten Books/CreateSpace). Complete 300 ppi scan with `_jp2.zip` on IA.

## Status
Published v1 (2026-12-15; `preflight PASS: baffled-conspirators-norris v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, serial-commas 1 — tools@59a0f2314 2026-12-15`).

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: plain dark buckram library front board (untitled)
- `p0002`: Library of Congress bookplate (`PZ3 / N798Ba / Copyright Deposit`)
- `p0003`–`p0004`: blank endpapers
- `p0005`: half-title (`THE BAFFLED CONSPIRATORS`)
- `p0006`: verso publisher’s advertisement (`LOVELL'S INTERNATIONAL SERIES OF MODERN NOVELS.`)
- `p0007`: title page (`THE BAFFLED CONSPIRATORS / A NOVEL / BY / W. E. NORRIS / AUTHOR OF "MISADVENTURE," "MY FRIEND JIM," ETC. / NEW YORK / JOHN W. LOVELL COMPANY / 150 WORTH ST., COR. MISSION PLACE.`) with LC copyright stamp (`JUN 6 1890`)
- `p0008`: copyright verso (`COPYRIGHT, 1890, BY J. W. LOVELL CO.`) plus 1911 LC copyright-files rubber stamp and pencil call number
- `p0009`–`p0286`: novel text, printed pp. 1–278 (12 chapters, continuous pagination, zero gaps):
  - Ch. I (`THE SPIDER AND THE FLIES`): `p0009`–`p0034` (pp. 1–26)
  - Ch. II (`MISS LESLIE`): `p0035`–`p0051` (pp. 27–43)
  - Ch. III (`FORTUNATE MR. SCHNEIDER`): `p0052`–`p0074` (pp. 44–66)
  - Ch. IV (`THE ACCOMPLISHMENTS OF PERCY THOROLD`): `p0075`–`p0097` (pp. 67–89)
  - Ch. V (`USELESS EUSTACE`): `p0098`–`p0115` (pp. 90–107)
  - Ch. VI (`THREE UNFORTUNATES`): `p0116`–`p0137` (pp. 108–129)
  - Ch. VII (`THE SOCIETY PROTECTS ITS MEMBERS`): `p0138`–`p0164` (pp. 130–156)
  - Ch. VIII (`A PAINFUL PREDICAMENT`): `p0165`–`p0187` (pp. 157–179)
  - Ch. IX (`LADY BELVOIR SMELLS A RAT`): `p0188`–`p0209` (pp. 180–201)
  - Ch. X (`THE CHIEF CONSPIRATOR IN DANGER`): `p0210`–`p0233` (pp. 202–225)
  - Ch. XI (`ONE OF THE EXILES RETURNS`): `p0234`–`p0253` (pp. 226–245)
  - Ch. XII (`LADY BELVOIR TAKES HER REVENGE`): `p0254`–`p0286` (pp. 246–278, concludes with `THE END`)
- `p0287`–`p0292`: separate trailing John W. Lovell Co. catalogue of recent publications (excluded from transcription)
- `p0293`: original illustrated front paper wrapper bound in at rear (`No. 93. 50 Cts. / LOVELL'S INTERNATIONAL SERIES. / THE BAFFLED CONSPIRATORS / BY W. E. NORRIS / MAY 9, 1890`) — cropped in full colour as `images/cover.jpg`
- `p0294`–`p0296`: inside front, inside back, and back paper wrapper advertisements (Lovell’s International Series; Colgate’s Cashmere Bouquet)
- `p0297`–`p0299`: blank rear endpapers
- `p0300`: back paste-down / LC barcode
- `p0301`: rear colour card (`hidden_leaves`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), 18 full-size leaves (`p0005`, `p0006`, `p0007`, `p0008`, `p0009`, `p0035`, `p0052`, `p0075`, `p0116`, `p0123`, `p0169`, `p0188`, `p0201`, `p0202`, `p0234`, `p0254`, `p0286`, `p0293`), and a Python pixel-extent height/width/file-size scan across all 278 text leaves checked 2026-12-15. All 278 text leaves are uniform `1096×1800`; every short-height/small-size outlier is a chapter opening or chapter ending; `_scandata.xml` pagination `1`–`278` has zero gaps or mismatches. Problems: none (only minor light inking on the top lines of `p0169`, `p0201`, and `p0202`, all clearly legible at full resolution).

## Decisions
- Cover image: `images/cover.jpg` cropped from `p0293` (full-colour two-tone original paper front wrapper bound at the back of the LC copyright-deposit copy), showing a crisp readable title, author, series, date, and portrait illustration of the four conspirators.
- No interior illustrations or tail-piece ornaments; all 12 chapter openings verified on composite scan crops (`sheet_openings.jpg`): decorative woodcut drop initials are followed by full capitals (`ON`, `IT`, `LITTLE`, `IN`, `LADY BELVOIR`, `TO`, `ON`, `WHEN`, `LADY BELVOIR’S`, `ONE`, `IF`, `PERCY THOROLD`) and transcribed in full capitals per `notes/lessons.md`. `CHAPTER XII` (`p0254`) has no printed period and is kept as printed (`# Chapter XII`); none of the 12 subtitles has a trailing period (`p0234` reverted from low-confidence judge `Returns.` to `Returns`).
- British-printed sheets/plates used for Lovell’s International Series retain British spellings (`realisation`, `behaviour`, `neighbour`, `favour`, `honour`) and bottom-right printer’s signatures (`B`, `F 2`, `I 2`, `M`, etc., omitted in transcription).
- Transcription scope: `p0005`–`p0286` (282 leaves), excluding colour cards, library boards/bookplate, blank endpapers, the separate trailing Lovell catalogue (`p0287`–`p0292`), and rear-bound wrappers (`p0293`–`p0296`).
- Fallback pages (`ocr_fallback.py`, 218 pages, 0 skipped): `p0009`–`p0054`, `p0112`–`p0154`, and `p0158`–`p0286` (recorded in `book.json` `notes_on_text`).
- `keep_hyphens`: `["p0045"]` (`Sunday dinner-|parties`, matching the book’s hyphenated `tea-party` / `tea-parties`); all other 11 page-break hyphen joins (`fre-|quently`, `detri-|ment`, `subse-|quently`, `de-|served`, plus 7 words printed whole elsewhere) close without a hyphen.
- Stage 4 magnified scan-crop verification (all 15 blind-judge spots, all 7 unjudged Flash diffs, all 12 chapter openings, all foreign phrases, all quoted letters, and all `preflight.py` / drafter-flagged spots):
  - Reverted worn stereo-plate / chipped-type judge/Flash readings on 3× zoomed crops: `p0041` (`‘There` → `“There`), `p0042` (`vawn` → `yawn`), `p0065` (`‘If` → `“If`), `p0096` (`1` → `I`), `p0107` (`‘Not` → `“Not`), `p0113` (`1or` → `for`, broken-top `f`), `p0196` (`worth,` → `worth`, no comma on scan), `p0234` (`Returns.` → `Returns`), `p0265` (`vou` → `you` twice; second `you` has intact descender).
  - Confirmed 12 unmistakable printer’s errors marked `[[corr printed|corrected]]`: `p0081` (`said.|said:`), `p0105` (`saving|saying`), `p0108` (`person|person.`, `astonishment,|astonishment.`), `p0114` (`préfer|prefer`), `p0122` (`upon.|upon,`), `p0125` (`us|us.`), `p0128` (`me?’|me?”`), `p0133` (`Schneider.”|Schneider,”`), `p0155` (`do|do.`), `p0185` (`turn.|turn,`), `p0218` (`know|know.`).
  - Confirmed 4 uninked stereotype-plate dropouts marked `[[supplied …]]`: `p0086` (`gir[[supplied l]]`), `p0103` (`[[supplied I]]`, resolving `〓`), `p0114` (`Percy[[supplied —]]oh`), `p0251` (`al[[supplied l]]`).
  - Structural/formatting fixes: split `p0007` title line `THE` / `BAFFLED CONSPIRATORS` line-by-line; restored dropped margin hyphen on `p0088` (`He was fre-` / `p0089` `[[cont]]quently`); spaced 4-dot ellipsis on `p0232` (`me. . . .`); merged false paragraph break on `p0250` (`After that,` flush left on scan, clearing both `quote-balance` flags); wrapped Lord Guise’s quoted letter (`p0282`–`p0284`) in `<blockquote>` with uniform `<sc>` tags matching Ch. VII’s letters (`p0138`–`p0142`); confirmed Flash’s unjudged merge on `p0271` (`He got rid` flush left).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 intake | 2026-12-15 | book-norris | p0000–p0301 | IA fetch, prep, 8 contact sheets + 18 full-size + pixel-extent scan clean; Drive cached (`1ZpwIIz37PZ1GIx4xMhbE3zvZKHO6vq8m`); cover cropped; 12 draft batches prepared (`p0005`–`p0286`) |
| Stage 2 draft | 2026-12-15 | Pro + `ocr_fallback.py` | p0005–p0286 (282) | 64 direct Pro + 218 `ocr_fallback.py` (`p0009`–`p0054`, `p0112`–`p0154`, `p0158`–`p0286`, 0 skipped); normalized |
| Stage 3 verify & judge | 2026-12-15 | Flash + Pro judge | p0005–p0286 (282) | 22 Flash edits (0 skipped), 15 blind Pro judge spots (13 verified, 2 draft); normalized & copied to `pages/` |
| Stage 4 verification | 2026-12-15 | book-norris | p0005–p0286 (282) | 34 crop-verified edits (12 `[[corr]]`, 4 `[[supplied]]`, 0 `〓`); `worddiff.py` + 1-to-1 `_djvu.txt` & doubled-word sweeps: 0 dropped lines/words; `preflight.py --skip-epubcheck --skip-odt`: `0 to fix, 0 waived`; HTML preview visually verified via headless Chrome screenshots |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-15 | `preflight PASS: baffled-conspirators-norris v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, serial-commas 1 — tools@59a0f2314 2026-12-15` | corpus `audit` | First publication (38,961 reading words; 13 reading divisions; 12 `[[corr]]`; 4 `[[supplied]]`; cover from `p0293`) |
