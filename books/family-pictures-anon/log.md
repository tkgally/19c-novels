# Family Pictures: A Novel — Anonymous (1764)

IA: `bim_eighteenth-century_family-pictures-a-novel_gunning-mrs-susannah_1764_1_0` (Vol. I; Internet Archive / British Museum microfilm copy; 192 leaves) and `bim_eighteenth-century_family-pictures-a-novel_gunning-mrs-susannah_1764_2_0` (Vol. II; Internet Archive / British Museum microfilm copy; 216 leaves) — 408 leaves total.
Eligibility: checked 2026-12-07 (re-confirmed 2026-12-08): original 1764 English novel (London: Printed for W. Nicoll and T. Durham, 2 vols., “By a Lady”; variously attributed to Susannah Gunning or Margaret Minifie). Complete 400 ppi `_jp2.zip` scans for both volumes; no free digital reading edition elsewhere; no post-1914 non-POD print edition; published before 1914.

## Status
Stage reached: Published v1 (2026-12-08) | Next step: none

## Page map
- **Volume I (`p0000`–`p0191`, 192 leaves):**
  - `p0000`: Title page (`FAMILY PICTURES, A NOVEL. ... By a LADY. In TWO VOLUMES. VOL. I. LONDON: Printed for W. NICOLL ... and T. DURHAM ... 1764.`)
  - `p0001`: Blank verso (British Museum stamp `30 MAR 72`)
  - `p0002`–`p0011`: *The Editor’s Preface to the Bookseller*, pp. `[iii]`–`xii` (`p0002` unnumbered with floral headpiece ornament `p0002-1` and signature `a 2`; `p0003`–`p0011` numbered `[ iv ]`–`[ xii ]`)
  - `p0012`–`p0190`: Volume I text, pp. `[1]`–`179` (`p0012`=`[ 1 ]` with floral headpiece ornament `p0012-1` and drop-head title `FAMILY PICTURES, A NOVEL.`; continuous to `p0190`=`179` ending `End of the First Volume.`)
  - `p0191`: Blank final verso (British Museum stamp; excluded from transcription)
- **Volume II (`p1000`–`p1215`, 216 leaves):**
  - `p1000`: Title page (`VOL. II. ... 1764.`)
  - `p1001`: Blank verso (British Museum stamp)
  - `p1002`–`p1215`: Volume II text, pp. `[1]`–`214` (`p1002`=`[ 1 ]` with floral headpiece ornament `p1002-1` and drop-head title `FAMILY PICTURES, A NOVEL.`; continuous to `p1215`=`214` ending `FINIS.` + decorative tailpiece ornament `p1215-1` + British Museum stamp)
- **Transcription range:** `p0000-p0190,p1000-p1215` (407 leaves; excludes only blank trailing verso `p0191`).

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), full-corpus pure-PIL pixel-extent height/width/ink-extent/corner scan across all 408 leaves, and 32 full-size leaves (`p0000`–`p0012`, `p0035`, `p0057`, `p0080`, `p0105`, `p0122`, `p0140`, `p0189`–`p0191`, `p1000`–`p1003`, `p1050`–`p1051`, `p1062`, `p1067`, `p1069`, `p1074`, `p1084`, `p1109`, `p1124`, `p1215`) checked 2026-12-08; problems: none. Volume order verified on both title pages; continuous pagination `[iii]`–`xii`, `[1]`–`179` (Vol. I) and `[1]`–`214` (Vol. II); zero missing, duplicated, clipped, torn, or illegible leaves (tight gutters in Vol. II verified fully legible at full resolution).

## Decisions
- Cover image (`images/cover.jpg`) cropped from full-size Volume I title page (`p0000`), as BIM microfilm scans have no outer binding covers.
- Four woodcut decorative ornaments cropped as greyscale JPEGs (`--max 600 --gray`): headpieces `p0002-1`, `p0012-1`, `p1002-1`, and tailpiece `p1215-1`. Printed fleuron rules between mid-division sections (`p0072`, `p0079`, `p0105`, `p0121`, `p0126`) are transcribed as `[[break]]`; full-width fleuron rules directly above `# ` letter headings (`p0057`, `p0078`, `p0095`, `p0111`, `p0122`) are omitted so previous divisions do not end with an orphaned rule.
- 18th-century printing features noted for transcription/verification: long `ſ` → `s`, bottom-right catchwords and printer’s signatures (`a 2`, `B`–`I`, `VOL. II. B`–`K`) omitted, running left-margin quotation marks on extended speeches and inset letters normalized (`tools/running_quotes.py`). All inset letters in Vol. II (`p1110`–`p1113`, `p1115`–`p1117`, `p1119`–`p1120`, `p1125`–`p1127`, `p1134`–`p1139`, `p1189`–`p1190`) are wrapped consistently in `<blockquote>`.
- Recitation fallback: 19 leaves in Vol. I (`p0131`–`p0149`, printed pp. 120–138) were drafted via `tools/ocr_fallback.py` (local Tesseract OCR + Gemini Pro JSONL corrections against scans) and received full independent Flash verification plus continuity and `worddiff.py` completeness checks.
- Multi-volume combined structure (`book.json`): `p0000` `titlepage`, `p0002` `preface`, `p1000` `front` (`reading: false`, Vol. II title page in JSON only), `parts` `Volume I` (`before: p0012`) and `Volume II` (`before: p1002`), `keep_hyphens: ["p1145"]` (`parish-clerk`).
- Crop verification (`tools/crop_spot.py` + full-page scans): resolved both `〓` marks on `p0007` as under-inked sorts (`equali[[supplied t]]y`, `cir[[supplied c]]ulating-library`); overturned judge/verify misreadings on `p0064` (`‘<i>There`), `p0069` (`oppose` with ink smudge, not `qppose`), `p0142` (`<i>Daniel</i>’s` roman possessive), `p1153` (`Blackiston` under-inked italic `o`, not `Blackisten`), `p1197` (`bestowing` normal long-`ſ`, not `beftowing`), and `p0023` (roman verse); confirmed 39 unmistakable 1764 printer’s errors marked `[[corr printed|corrected]]` (including `p0039` `fi` ligature `filence`→`silence` and `repyled`→`replyed`, `p0032` `conduit`→`conduct`, `p0050` `introtroduce`→`introduce`, `p0061` `aecordingly`→`accordingly`, `p0064` `no,`→`no`, `p0069` `Your`→`You`, `p0095` `friend`→`friend.`, `p0105` `aud`→`and`, `p0117` `nourable`→`honourable`, `p0141` `themselevs`→`themselves`, `p0142` `help-male`→`help-mate`, `p0143` `pilboring`→`pilloring`, `p0184` `diorder`→`disorder`, `p1037` `Miss.`→`Miss`, `p1044` `You.`→`You`, `p1085` `toyour heart s`→`to your heart’s`, `p1098` `add-/ded,`→`added,`, `p1109` `the`→`she`, `p1110` `to,`→`to`, `p1111` `submisston`→`submission`, `p1120` `regard.`→`regard,`, `p1121` `Mr,`→`Mr.`, `p1130` `et`→`at`, `p1168` `mé`→`me`, `p1188` `accommodation`→`accommodation.`, run-together words on `p0119`/`p1119`/`p1129`/`p1198`, and 8 dropped/stray quotation marks on `p0073`/`p0102`/`p0110`/`p0172`/`p1098`/`p1125`/`p1136`/`p1160`). Preserved all genuine 1764 spellings (`authour`, `domestick`, `truely`, `replyed`, `untill`, `sollicitude`, `chearful`, `dieing`, `nusance`, `rendevous`, `thoughtfull`, `wholley`, `shuning`, `trepaning`, `irreprochableness`, `Lelcroft`, etc.).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1. Setup & scan check | 2026-12-08 | — | 408 leaves (407 transcribed) | Fetched Vol. I & II from IA, verified all 11 contact sheets + 32 full-size leaves, cached in Google Drive, cropped cover + 4 ornaments |
| 2. Draft | 2026-12-08 | Gemini Pro | 407 (388 direct + 19 `ocr_fallback.py` `p0131`–`p0149`) | 0 skipped; normalized |
| 3. Verify & blind judge | 2026-12-08 | Gemini Flash + Gemini Pro | 407 verified; 12 judged spots on 12 pp. | 31 verify edits applied, 0 skipped; judge: 9 verified / 3 draft |
| 4. Structure, crops & worddiff | 2026-12-08 | `family-s4` + Coordinator | 407 | Resolved 2 `〓` (`[[supplied]]`), 39 `[[corr]]` confirmed on crops, long-`ſ` + OOV + missing-stop sweeps, `worddiff.py` Vol. I & II (0 dropped lines across 48,433 reading words), HTML preview verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-08 | `preflight PASS: family-pictures-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 14, folios 1, openings 1, accents 1, rare-forms 3, serial-commas 1 — tools@26ba3564 2026-12-08` | Corpus sampled audits (`data/audits.json`) | First publication (99th published novel). |
