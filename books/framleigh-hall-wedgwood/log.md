# Framleigh Hall: A Novel — Julia Wedgwood (1858)

IA: `framleighhallnov01wedguoft`, `framleighhallnov02wedguoft`, `framleighhallnov03wedguoft` (Robarts - University of Toronto; 328 + 328 + 322 = 978 leaves; 500/500/400 ppi).
Eligibility: re-checked 2027-01-01: English three-volume novel (London: Hurst and Blackett, 1858), published anonymously and attributed to Julia Wedgwood (1833–1913). `check_duplicate.py` on all three `_djvu.txt` files: PASS, max 0.38% (318/83887 shared 8-word sequences vs `browns-and-the-smiths-davies`) across 441 published novels.

## Status
Stage reached: Ready to publish (`preflight.py` `PASS`) | Next step: `@publisher` runs `publish.py framleigh-hall-wedgwood`.

## Page map
- **Volume I** (`framleighhallnov01wedguoft`, 328 leaves, `p0001`–`p0329`, zip skips 0325; no `_scandata.xml`, `hidden_leaves: []`):
  - `p0001` U of T barcode · `p0002` bookplate · `p0003` title page (`VOL. I.`) · `p0004` stamp verso (`[[blank]]`) · `p0005` Ch. I (p. [1]) … `p0319` p. 315 (`END OF VOL. I.`) · `p0320` publisher’s ad (Burke) · `p0321` blank · `p0322`–`p0324` pocket/card · `p0326`–`p0329` endpapers/blanks.
  - Printed duplicate chapter number preserved: `p0175` `CHAPTER XII.` and `p0188` `CHAPTER XII.`.
  - Transcribed: `p0003,p0005-p0319` (316 leaves) + `p0004` `[[blank]]`.
- **Volume II** (`framleighhallnov02wedguoft`, 328 leaves, `p1001`–`p1329`, zip skips 1325; no `_scandata.xml`, `hidden_leaves: []`):
  - `p1001` U of T barcode · `p1002` bookplate · `p1003`–`p1004` blanks · `p1005` title page (`VOL. II.`) · `p1006` stamp verso (`[[blank]]`) · `p1007` Ch. I (p. [1]) … `p1316` p. 310 (`END OF VOL. II.`) · `p1317`–`p1320` publisher’s ads (Hurst & Blackett) · `p1321`–`p1329` blanks/card/endpapers.
  - Printed duplicate chapter number preserved: `p1122` `CHAPTER VII.` and `p1148` `CHAPTER VII.`.
  - Transcribed: `p1005,p1007-p1316` (311 leaves) + `p1006` `[[blank]]`.
- **Volume III** (`framleighhallnov03wedguoft`, 322 leaves, `p2001`–`p2323`, zip skips 2319; no `_scandata.xml`, `hidden_leaves: []`):
  - `p2001` U of T barcode · `p2002` bookplate · `p2003` blank · `p2004` IA notice · `p2005` title page (`VOL. III.`) · `p2006` stamp verso (`[[blank]]`) · `p2007` Ch. I (p. [1]) … `p2314` p. 308 (`THE END.`) · `p2315` printer’s colophon · `p2316` blank · `p2317`–`p2323` library pocket/colour cards/endpapers.
  - Transcribed: `p2005,p2007-p2314` (309 leaves) + `p2006` `[[blank]]`.
- **Total page files:** 939 (`936` transcribed + `3` `[[blank]]` title-page versos).
- **Drive cache:** subfolder `1tz7P0poIkLWzxuGx9LTm9onnrbakXpwa` (27 zip parts, 205.8 MB).
- Scan check: all 25 contact sheets, pure-Python pixel-extent height scan (median 1480 px, 0 missing/damaged body leaves), and full-size title pages / openings / endings checked 2027-01-01; problems: none.

## Decisions
- Use Volume I title page (`p0003`) as `images/cover.jpg` (554×1000 px, 78 KB; volumes have no printed cover). No illustrations.
- Keep printed duplicate chapter numbers (`VOL. I` Ch. XII × 2; `VOL. II` Ch. VII × 2) and misprinted folios (`p2222` `246`, `p2223` `247`) as printed; noted in `notes_on_text`.
- Removed Volume I/II/III drop-head titles (`FRAMLEIGH HALL.`) above `# Chapter I.` on `p0005`, `p1007`, `p2007`.
- Fixed 3 unjudged inline markup spots against scans: `p0209` roman `doubt`, `p1165` italic `<i>adieu</i>!`, `p2310` roman Italian quotation.
- Marked 24 genuine 1858 printer’s errors with `[[corr]]` after scan verification: `p0006` (`p th`→`path`), `p0130` (`mueh`→`much`), `p0188` (`th at`→`that`), `p0205` (`he`→`The`), `p0207` (`chcerfulness`→`cheerfulness`), `p0219` (`thc`→`the`), `p0234` (`himsclf`→`himself`), `p0254` (`acccustomed`→`accustomed`), `p0260` (`èqual`→`equal`), `p0279` (`Isabeila`→`Isabella`), `p0293` (`much.`→`much`), `p0294` (`anwser`→`answer`), `p0307` (`He.`→`He`), `p1041` (`differenee`→`difference`), `p1052` (`awkardness`→`awkwardness`), `p1189` (`reeeived`→`received`), `p1219` (`beat`→`bent`), `p1240` (`onee`→`once`), `p1254` (`ender`→`tender`), `p2053` (`protrait`→`portrait`), `p2119` (`opportunties`→`opportunities`), `p2224` (`fathr’s`→`father’s`), `p2239` (`rasing`→`raising`), `p2313` (`wo tmost`→`two most`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2027-01-01 | Gemini Pro | 936 | 38 batches, **0 recitation blocks**, 513 normalized |
| Verify | 2027-01-01 | Gemini Flash | 936 | 38 batches, 29 corrections applied, 0 skipped, 0 length outliers |
| Judge | 2027-01-01 | Gemini Pro | 24 (25 spots) | 13 draft, 12 verified; all `report.txt` items + 3 unjudged markup checked on scans |
| `worddiff.py` | 2027-01-01 | — | 936 | Vol. I `djvu=67507 ours=65656 flagged=5`, Vol. II `djvu=68569 ours=65841 flagged=7`, Vol. III `djvu=67489 ours=66163 flagged=5`; 0 dropped lines |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-02 | `preflight PASS: framleigh-hall-wedgwood v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, folios 4, quote-balance 10, verse-joins 2, accents 5, misprints 3, rare-forms 2, serial-commas 3, missing-stop 4, lowercase-after-stop 3, catchwords 4 — tools@f5f5cae7b 2027-01-02` | — | Initial publication |
