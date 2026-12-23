# Léonie Vermont: A Story of the Present Time — Hamilton Murray [Marie Pauline Rose Blaze de Bury] (1849)

IA: `lonievermontst01murr` (Vol. I, 360 leaves), `lonievermontst02murr` (Vol. II, 356 leaves), `lonievermontst03murr` (Vol. III, 298 leaves) — University of Illinois Urbana-Champaign (1,014 leaves total).
Drive cache: folder `1fVHCk81tLcqgc4IJu59Cuq9C8hhpHf7F` (23 zip parts, 1,014 images).
Eligibility: re-checked 2026-12-23 under both pseudonym “Hamilton Murray” and real name “Baroness Marie Pauline Rose Blaze de Bury” (1813–1894): original English three-volume novel published by Richard Bentley (London, 1849; printed by Harrison and Son, St. Martin’s Lane); complete 500 ppi UIUC scans with `_jp2.zip` for all three volumes; no free digital reading edition elsewhere; no post-1914 trade/scholarly print edition (only modern POD scan replicas); public domain (1849 < 1914).

## Status
Stage reached: preflight PASS, HTML visually verified, ready to publish | Next step: `@publisher` runs `tools/publish.py leonie-vermont-murray` and `tools/carousel.py add leonie-vermont-murray --kind title`

## Page map
- **Volume I (`p0000`–`p0359`, 360 leaves; transcribed `p0007`–`p0348`, 342 leaves):**
  - `p0000`–`p0006`: delete, library cover, marbled endpapers, UIUC bookplate, blank flyleaves (skipped)
  - `p0007`: Vol. I title page (`kind: "titlepage"`)
  - `p0008`: printer imprint (`LONDON: PRINTED BY HARRISON AND SON, ST. MARTIN’S LANE.`)
  - `p0009`: Dedication (`TO THE ENGLISH NATION, This Book is Dedicated:...`)
  - `p0010`: blank
  - `p0011`–`p0016`: Preface (pp. [vii]–xii, dated “Paris, July, 1849.”)
  - `p0017`: Book the First. CORRUPTION. (half-title + Berryer epigraph)
  - `p0018`: blank
  - `p0019`–`p0348`: Chapters I–XV (pp. [3]–332, ending “END OF VOL. I.”; exact `leaf - 16` offset throughout)
  - `p0349`–`p0359`: blank endpapers, back cover, color/white cards (skipped; `hidden_leaves`: `[0, 355, 356, 357, 358, 359]`)
- **Volume II (`p1000`–`p1355`, 356 leaves; transcribed `p1007`–`p1344`, 338 leaves):**
  - `p1000`–`p1006`: delete, cover, endpapers, UIUC bookplate, blank (skipped)
  - `p1007`: Vol. II title page (`front`, `reading: false`)
  - `p1008`: blank
  - `p1009`: Book the Second. HELOT-HEROES. (half-title + Times/Girardin epigraphs)
  - `p1010`: blank (UIUC digitizing stamp)
  - `p1011`–`p1343`: Chapters I–XV (pp. [3]–335, ending “END OF VOL. II.”; exact `leaf - 1008` offset throughout; printed folio on `p1047` is misprinted `37` for `39`)
  - `p1344`: printer colophon (`back`, `reading: false`)
  - `p1345`–`p1355`: blank endpapers, back cover, color/white cards (skipped; `hidden_leaves`: `[0, 351, 352, 353, 354, 355]`)
- **Volume III (`p2000`–`p2297`, 298 leaves; transcribed `p2005`–`p2286`, 282 leaves):**
  - `p2000`–`p2004`: delete, cover, endpapers, UIUC bookplate, blank (skipped)
  - `p2005`: Vol. III title page (`front`, `reading: false`)
  - `p2006`: printer imprint
  - `p2007`: Book the Third. THE REFUGE. (half-title + Byron/St. Augustine epigraphs)
  - `p2008`: blank (UIUC digitizing stamp)
  - `p2009`–`p2286`: Chapters I–XV (pp. [3]–280, ending “FINIS.” + printer imprint; exact `leaf - 2006` offset throughout)
  - `p2287`–`p2297`: blank endpapers, back cover, color/white cards (skipped; `hidden_leaves`: `[0, 293, 294, 295, 296, 297]`)

Scan check: all 26 contact sheets and 12 full-size leaves across all 3 volumes checked 2026-12-23; problems: none (0 missing pages, 0 duplicate scans, 0 size outliers, crisp 500 ppi print throughout).

## Decisions
- Cover image (`images/cover.jpg`) taken from full-colour Vol. I title page (`p0007`), since the UIUC library binding has no readable front-cover title.
- Combined 3 volumes into a single digital volume per `notes/style.md`: Vol. I title page opens the reading editions; Vol. II & III title pages/imprints and Vol. II colophon are JSON-only (`reading: false`); Books I–III (`p0017`, `p1009`, `p2007`) form the three `part` divisions keeping each volume’s chapter numbering (Chapters I–XV in each Book). Total 54 divisions (51 reading: Title Page, Dedication, Preface, 3 Book parts, 45 chapters).
- Author published as “Hamilton Murray” (“By the Author of ‘Mildred Vernon’”); real name Baroness Marie Pauline Rose Blaze de Bury (1813–1894) recorded in `authors` and `summary`.
- Unjudged Flash edits: both scan-checked and reverted (`p0101`: restored `[[cont]]` because “And thus it was with Fernand.” is flush left; `p0191`: reverted false italicization of roman “grisette’s”).
- `[[corr]]`: 26 scan-verified printer’s errors marked (`p0044` `mpulse`→`impulse`, `p0047` `whieh`→`which`, `p0054` `pupils.`→`pupils`, `p0121` `thems elves`→`themselves`, `p0131` `provincia`→`provincial`, `p0154` repeated `as ` across page break, `p0246` `embarassed`→`embarrassed`, `p0337` `had.`→`had`, `p1050` `biind`→`blind`, `p1058` `champage`→`champagne`, `p1102` `sanginary`→`sanguinary`, `p1149` `humilation`→`humiliation`, `p1188` `‘`→`“`, `p1190` `thrist`→`thirst`, `p1246` `inuadible`→`inaudible`, `p1312` `continued.`→`continued,`, `p1325` `aud`→`and`, `p2092` `wruug`→`wrung`, `p2099` `The`→`“The`, `p2120` `dreams`→`Dreams`, `p2156` `hopelesness`→`hopelessness`, `p2181` `milsed`→`misled`, `p2200` `forgeting`→`forgetting`, `p2205` `These`→`“These`, `p2207` `,recounted`→`recounted,`, `p2249` stray `”`).
- Scan-verified transcription fixes: 7 stray/missing accent typos fixed (`p0086` `Léoniè`→`Léonie`, `p0344` `Pièrre`→`Pierre`, `p1116` `qùi`→`qui`, `p1144` `dríed`→`dried`, `p1255` `Leonie`→`Léonie`, `p2185` `hàd`→`had`, `p2194` `sincé`→`since`) + 1 mid-page `[[cont]]` after centered shout removed (`p1267`).
- `keep_hyphens`: 6 compound page-break joins (`p0200` `much-worn`, `p1032` `to-morrow`, `p1086` `melo-dramatic`, `p1089` `ex-schoolmaster`, `p1217` `ex-minister`, `p2136` `clock-winder`).
- Full-volume `worddiff.py` completeness check against IA `_djvu.txt`:
  - Vol. I (`p0`): `djvu=64669 ours=63135 flagged=4` (bookplate/running head/endpaper OCR noise; 0 dropped lines)
  - Vol. II (`p1`): `djvu=60954 ours=59407 flagged=6` (bookplate/UIUC stamp/running head/signature OCR noise; 0 dropped lines)
  - Vol. III (`p2`): `djvu=42194 ours=41009 flagged=6` (bookplate/UIUC stamp/running head/OCR noise; `p2138` verified complete; 0 dropped lines)
  - Total: ~163,551 words, 0 dropped lines.
- Rendered HTML pages visually inspected via headless Chrome screenshots (`index.html`, `01.html` Title Page, `04.html` Book the First, `05.html` Chapter I): layout, cover, TOC hierarchy, epigraphs, small caps, and typography verified clean.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-23 | Gemini Pro (direct, 4 waves, 33 batches) | 962/962 | 0 recitation blocks, 0 fallback pages; normalized (582 files updated) |
| Verify | 2026-12-23 | Gemini Flash (3 waves, 33 batches) | 962/962 | 19 corrections applied (11 words, 5 punct, 3 markup), 0 skipped; 2 unjudged edits scan-checked and reverted (`p0101`, `p0191`) |
| Judge | 2026-12-23 | Gemini Pro (blind A/B) | 16 spots / 16 pages | 10 verified, 6 draft; all 8 `judge/report.txt` items scan-checked on crops (2 marked `[[corr]]`: `p0246`, `p2207`) |
| Crops & Preflight | 2026-12-23 | Main session | 55+ crops | 26 `[[corr]]`, 7 accent typos, 1 mid-page `[[cont]]`, 6 `keep_hyphens`; `worddiff.py` 0 dropped lines; `preflight.py` PASS (epubcheck 0/0/0, ODT OK) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | `preflight PASS: leonie-vermont-murray v1 — 0 to fix, 0 waived; to look at: hyphen-joins 13, folios 3, quote-balance 7, accents 40, rare-forms 10, missing-stop 8, catchwords 2 — tools@f512f042c 2026-12-23` | — | First publication (3 vols. combined into 1) |
