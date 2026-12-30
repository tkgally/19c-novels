# Coxheath-Camp: A Novel, in a Series of Letters — Anonymous (1779)

IA: `bim_eighteenth-century_coxheath-camp-a-novel-_lady_1779_1` (Vol. I, 276 leaves) and `bim_eighteenth-century_coxheath-camp-a-novel-_lady_1779_2` (Vol. II, 278 leaves) (Internet Archive / Books in Microform, Eighteenth Century, 800 ppi; 554 leaves total).
Eligibility: checked 2026-12-24 (`data/queue.json`): original English epistolary novel published anonymously (“By a Lady”) in 1779 (London: Printed for Fielding and Walker, No. 20, Pater-noster-Row, 2 vols., first ed.); no free digital reading edition elsewhere; no post-1914 print edition; pre-1914 (Rule 5 met).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, 0 to fix, 0 waived; ready for publication) | Next step: Stage 5 publish (`tools/publish.py coxheath-camp-anonymous` and `tools/carousel.py add coxheath-camp-anonymous --kind title`).

## Page map
Volume I (`p0000`–`p0275`, 276 leaves; verified `VOL. I.` on `p0000`):
- `p0000` Vol. I title page (signed “Jane Duff” in manuscript at top; generic printer’s fleuron omitted)
- `p0001` blank verso (`[[blank]]`)
- `p0002` Dedication (`TO THE LADIES, … THE AUTHOR.`)
- `p0003` blank verso (`[[blank]]`)
- `p0004`–`p0273` Novel text, pp. [1]–270 (270 pp., Letters I–XXIV; ends `END OF THE FIRST VOLUME.`)
- `p0274`–`p0275` Fielding & Walker publisher’s advertisements (2 unnumbered pp., omitted)

Volume II (`p1000`–`p1277`, 278 leaves; verified `VOL. II.` on `p1000`):
- `p1000` Vol. II title page (signed “Jane Duff” in manuscript at top; printed misprint `By ŁAN L A D Yc`; JSON only, `reading: false`)
- `p1001` blank verso (`[[blank]]`)
- `p1002`–`p1275` Novel text, pp. [1]–274 (274 pp., Letters I–IV, XXIX–LI; ends `FINIS.`)
- `p1276`–`p1277` Fielding & Walker publisher’s advertisements (2 unnumbered pp., omitted)

Transcription range (`--pages`): `p0000,p0002,p0004-p0273,p1000,p1002-p1275` (547 printed pages + 3 internal blank versos `p0001`, `p0003`, `p1001` = 550 page files; skips 4 rear Fielding & Walker advertisement pages).

Scan check: all 14 contact sheets (`sheet-01.jpg`–`sheet-14.jpg`), 12 full-size leaves (`p0000`, `p0002`, `p0004`, `p0067`, `p0107`, `p0273`, `p1000`, `p1002`, `p1060`, `p1152`, `p1268`, `p1275`), and a PIL dimension/duplicate/ink-extent scan across all 554 leaves checked 2026-12-25; problems: none. Printed page numbers run continuously [1]–270 in Vol. I and [1]–274 in Vol. II with zero missing, duplicated, torn, or clipped leaves. (A footnote on Vol. II p. 267 / `p1268` refers to a prefixed folding plan of Coxheath Camp from the *Westminster Magazine*, not present in this microfilm copy.)

## Decisions
- `images/cover.jpg` (571×1000) cropped from full-resolution Vol. I title page (`p0000`, 5113×7904 greyscale microfilm scan, no front cover present); visually verified with `view_file`. No illustrations or plates in either volume; generic printer’s fleuron `[[image:]]` tags removed from `p0000` and `p1000`.
- 1779 typography: long `ſ` modernized to `s`; catchwords, running titles (`COXHEATH:` / `A NOVEL.`), drop-head titles, and printer’s signatures omitted; running opening quotes (`“`) collapsed per rules; drop-initial + full-cap letter openings (`THE`, `YOU`, `WE`, `I AM`, `OUR`, `POOR`, etc.) verified on magnified crops.
- Vol. II letter numbering jumps from `LETTER IV.` (`p1045`) to `LETTER XXIX.` (`p1056`), continuing Vol. I’s `LETTER XXIV.`; retained as printed.
- Added `keep_hyphens` in `book.json` for 6 compound page-break joins: `p0016` (`god-mother`), `p0043` (`elegant-appearing`), `p0215` (`good-humour`), `p0241` (`Mildmay-hall`), `p1094` (`winter-quarters`), `p1139` (`lay-in`).
- Removed 5 mid-page `[[cont]]` tags after `</verse>` (`p1129`, `p1131`, `p1137`, `p1138`, `p1210`).
- Stage 4 magnified scan-crop verification:
  - Judge report (6 items): `p0028` fixed single em-dash (`between you.—Yet`); confirmed `p0064` (`truncheon.—Now`), `p1054` (`I <sc>have</sc> got`), `p1121` (`‘perfect.”—He`), `p1175` (`Fletcher</sc>,`), `p1233` (`conditions. He`).
  - Unjudged inline markup (17 items on 15 pages): confirmed 16/17 as verified; restored `p1129` roman `(meaning my father) and to his heirs for ever;` and full italic `<i>join names together</i>, which <i>Fate, perhaps, will ever keep asunder</i>`.
  - Long-`ſ` `f↔s` sweep across all 547 pages: 7 suspects checked in context; 0 real `f↔s` errors (`fend` on `p0230` is page-break continuation of `de-|fend`).
  - `worddiff.py`: Vol. I (`djvu=41303 ours=34231 flagged=204`) and Vol. II (`djvu=41958 ours=33880 flagged=182`) — 0 dropped lines or sentences (all flagged spans are running headers, catchwords, rear ads, or long-`ſ` OCR noise; all 7 multi-word spans verified present in `pages/`).
  - 16 unmistakable printer’s errors confirmed on magnified scan crops and marked `[[corr]]`: `p0072` (`eyery`→`every`), `p0089` (`M`→`“M`), `p0107` (`wiiling`→`willing`), `p0136` (`piqued`→`piqued.`), `p0177` (`conduct.”`→`conduct.`), `p0191` (`“Would`→`Would`), `p0242` (`at`→`“at`), `p0271` (`supscribing`→`subscribing`), `p0272` (`Mrs..`→`Mrs.`), `p1004` (`epistle. His`→`His`, duplicated catchword at top of Vol. II p. 3), `p1006` (`æddressed`→`addressed`), `p1020` (`marqueé`→`marquée`), `p1107` (`suh`→`sun`), `p1150` (`‘Y`→`“Y`), `p1152` (`with.`→`with`), `p1194` (`bymy`→`by my`).
  - Rendered HTML (`index.html`, `01.html` title page, nested Volume I/II TOC, and Printer’s errors corrected table) inspected and verified clean.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (scan & Drive cache) | 2026-12-25 | — | 554 leaves | Both BIM 800 ppi vols fetched, prepped, 14 contact sheets + 12 full-size leaves + PIL scan PASS; 19 parts (145.0 MB) uploaded to Drive (`1pEtS_h-tnlvFD238hPGi0kJv1DW56e0V`); `cover.jpg` cropped from `p0000` |
| Stage 2 (draft) | 2026-12-25 | Gemini Pro | 547 | 547/547 direct Pro pages, 0 recitation blocks |
| Stage 3 (verify & judge) | 2026-12-25 | Gemini Flash / Pro | 547 | 42 Flash edits (18 words, 18 markup, 6 punctuation); 24 blind Pro judge spots (20 verified, 4 draft) |
| Stage 4 (spot-checks & preflight) | 2026-12-25 | — | 550 | +3 blank versos; 6 judge + 17 markup + `f↔s` sweep + `worddiff.py` + 16 crop-confirmed `[[corr]]`; 64,789 reading words (64,812 JSON words); `preflight PASS` (0 to fix, 0 waived) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-25 | `preflight PASS: coxheath-camp-anonymous v1 — 0 to fix, 0 waived; to look at: hyphen-joins 16, joins 1, folios 1, quote-balance 3, openings 8, accents 2, serial-commas 2, missing-stop 3 — tools@4daabfba4 2026-12-25` | — | Ready for first publication (56 divisions / 55 reading; 64,789 reading words; 16 `[[corr]]`) |
| 2 | 2026-12-30 | `preflight PASS: coxheath-camp-anonymous v2 — 0 to fix, 0 waived; to look at: hyphen-joins 16, joins 1, folios 1, quote-balance 3, openings 8, accents 2, serial-commas 2, missing-stop 3 — tools@03b611418 2026-12-30` | audit-029 | Changed 2-em dash to single em-dash in ‘lost my brother.—“My brother’ on Vol. II p. 166 (p1167). |
