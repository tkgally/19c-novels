# The German Atalantis — Anonymous (1715)

IA: `bim_eighteenth-century_the-german-atalantis-be_lady_1715` (Internet Archive Eighteenth Century microfilm, 800 ppi; Harvard College Library copy, stamped `AUG 7. 1918`, manuscript `Gift of J. Pierpont Morgan`; 147 leaves).
Eligibility: re-checked 2026-12-09 under both *The German Atalantis* (1715) and its alternate reissue title *Hanover Tales* (July 1715; 2nd ed. 1721, E. Curll & A. Bettesworth):
- Rule 1: Complete, crisp 1-volume 800 ppi `_jp2.zip` scan on IA (147 leaves, continuous pagination `( 1 )`–`( 143 )`, zero missing, duplicated, clipped, or illegible leaves).
- Rule 2: Original English prose novel (*The History of Fradonia and Baritia*, ~23,200 words), London, 1715 (“Written by a Lady”; 1700–1913).
- Rule 3: No free digital reading edition elsewhere — checked Project Gutenberg (`site:gutenberg.org` + queue `pg_catalog.csv`), Standard Ebooks, English Wikisource API, Faded Page, A Celebration of Women Writers, Online Books Page, and quoted-phrase Google searches (`"Invited by the heat of the Season, and the sweetness of the Weather"`, `"fair Calista with her Friend Baritia"`, `"History of Fradonia and Baritia"`: 0 hits; only subscription ECCO/Gale records).
- Rule 4: Open Library and Google searches under both *The German Atalantis* and *Hanover Tales* (including Garland *Foundations of the Novel*, Routledge, Broadview, Chawton, Cambridge, Oxford, Valancourt) show no post-1914 trade or scholarly print edition (only 1715/1721 originals and modern scholarly citations such as Pat Rogers, *Edmund Curll at Work*).
- Rule 5: Published 1715 (< 1914).

## Status
Stage reached: Stage 4 QA complete (magnified crop verification, 1715 `f↔s` + proper-name + OOV sweep, `worddiff.py`, `book.json`, HTML preview, pure-Python preflight `0 to fix`) | Next step: Stage 5 full preflight (`epubcheck` + LibreOffice ODT) and publication by `@coordinator`.

## Page map
- `p0000`: Title page (`THE / German ATALANTIS: / BEING, A / Secret HISTORY / OF / Many Surprizing INTRIGUES, / and ADVENTURES transacted / in several Foreign COURTS. / Written by a LADY / [Waller & Addison epigraphs] / LONDON: / Printed in the YEAR 1715. / (Price 1 s. 6 d. stich’d, 2 s. bound.)`)
- `p0001`: Blank verso of title page (Harvard College Library oval stamp `AUG 7. 1918`, manuscript `Gift of J. Pierpont Morgan`, call numbers `15496.47` and `299-17`; transcribed as `[[blank]]`)
- `p0002`–`p0003`: `Advertisement.` (2 unnumbered pages; `p0002` opens with 3-row decorative printer’s-flower headpiece `images/p0002-1.jpg` and factotum drop initial `T`; `p0003` closes with `Evil be to him that Evil thinks.`, horizontal rule, and catchword `THE`)
- `p0004`–`p0146`: Continuous body prose novel, printed pp. `( 1 )`–`( 143 )` (exact formula `printed_page = leaf_num - 3` for every leaf `p0004`–`p0146`, with printed p. 94 on `p0097` misnumbered `( 64 )`; zero gaps, zero duplicates, zero hidden leaves):
  - `p0004` (p. 1): Opens with double rule, `THE / HISTORY / OF / Fradonia and Baritia.`, and 3-line drop initial `I` (`INvited by the heat of the Season…`)
  - `p0008` (p. 5): Mid-page subheading `The Story of BARITIA.` with 2-line drop initial `I`
  - `p0079` (p. 76): Top-of-page subheading `The History of FRADONIA.` with 2-line drop initial `T` (`THO’`)
  - Embedded verse on `p0010` (p. 7), `p0012` (p. 9), `p0066` (p. 63); embedded letters (`Baritia, to Fradonia.` on `p0050`, `p0059`, `p0105`, `p0142`; `Fradonia, to Baritia.` on `p0051`, `p0105`; `For the most Charming of his Sex.` / `Morinania.` on `p0088`–`p0089`)
  - `p0146` (p. 143): Closes cleanly with horizontal rule and `FINIS.`

Scan check: all 4 contact sheets (`sheet-01.jpg`–`sheet-04.jpg`, 147 leaves) and 19 full-size leaves (`p0000`, `p0001`, `p0002`, `p0003`, `p0004`, `p0008`, `p0010`, `p0011`, `p0016`, `p0025`, `p0026`, `p0050`, `p0066`, `p0079`, `p0101`, `p0104`, `p0128`, `p0145`, `p0146`) visually inspected 2026-12-09, plus a pure-Pillow paper-interior pixel-extent / text-height scan across all 147 leaves (body `text_h` range 0.757–0.997, `text_w` 0.745–0.845; the only two slightly higher-ending body pages, `p0011` and `p0104`, were visually confirmed complete before verse/letter breaks). Problems: none (zero missing, duplicated, torn, clipped, or illegible leaves; occasional minor show-through and light staining on `p0145`–`p0146`, every word crisp and legible).

## Decisions
- Drive cache: 147 working leaves (+ `leaves.json`) packed into 5 zip parts (33.7 MB) and uploaded to Google Drive subfolder `german-atalantis-anon` (`13q2__xftbRKq3qH8uYYYJGkbXFcNRll2`); all `drive_id`s recorded in `wip/german-atalantis-anon/source.json`.
- Images cropped from `--full` colour leaves and visually verified (`within_limits: None`):
  - `images/cover.jpg` (510×1000 px, title page `p0000`, no outer binding in microfilm scan)
  - `images/p0002-1.jpg` (600×201 px, greyscale 3-row printer’s-flower headpiece above `Advertisement.` on `p0002`; listed in `book.json` `ornaments` as `"p0002-1"` and tagged `[[image: Decorative printer’s-flower headpiece]]`)
- Divisions: 3 reading divisions — `p0000` (`titlepage`), `p0002` (`preface`, `Advertisement`), and `p0004` (`chapter`, `The History of Fradonia and Baritia`), keeping both `## <i>The Story of</i> Baritia.` (`p0008`, mid-page) and `## <i>The History of</i> Fradonia.` (`p0079`, top of page) as symmetric `## ` subheadings within the continuous frame narrative (which later resumes Baritia’s and Calista’s narratives without headings).
- Stage 3 & 4 crop-verified transcription/markup fixes (11 pages):
  - `p0000`: matched small caps `I<sc>ntrigues</sc>,` to `A<sc>dventures</sc>` and `C<sc>ourts</sc>.`; confirmed Flash `<i>Foreign</i>`.
  - `p0002`: replaced filename placeholder in `[[image:p0002-1.jpg]]` with descriptive alt text `[[image: Decorative printer’s-flower headpiece]]`.
  - `p0012`: restored printed 1715 spelling `beautious` (Pro had modernized to `beauteous`) and reverted false Flash+judge period in `of.;` → `of;` (magnified crop showed a paper speck, not a period).
  - `p0050`, `p0051`: reverted false Flash italicization of `to` in letter headers (`<i>Baritia,</i> to <i>Fradonia.</i>`, `<i>Fradonia,</i> to <i>Baritia.</i>`); fixed unapplied judge `neither` spot on `p0051` to `H<i>AD I dared` (2-line roman drop initial + italic full capitals).
  - `p0059`: closed italic tags around upright roman `Gratintia’s` inside the italic letter.
  - `p0066`: matched italic 2-line drop initial `W` in `<i>WHY should</i> Cloe <i>flying, seem</i>`.
  - `p0088`: matched italic capital `H` after 2-line roman `T` in `T<i>Ho’ you have done`.
  - `p0105`: reverted false Flash `<sc>` edit to italic 2-line drop initial + italic full capitals `<i>THO’ I must confess`.
  - `p0142`: matched italic capital `T` after 2-line roman `A` in `A<i>T last I am permitted`; confirmed Flash `Baritia <i>to</i> Fradonia.`.
  - `p0146`: reverted false Flash+judge `blets’d` → `bless’d` (2× magnified crop confirmed faint-topped long-`ſ` + short-`s` = `bleſs’d`).
  - Confirmed on crops: Flash `<i>Fradonia</i>’s` (`p0077`), `<i>Where</i>` (`p0085`), `<i>Moritania</i>’s` (`p0099`); judge `Me-` (`p0016`), `Face;` (`p0019`), `them,` (`p0038`), `THO’` (`p0079`), `<i>Hosilta</i>` (`p0144`, clear crossbarred `t` matching `Stellinta`).
- Stage 4 `[[corr]]` printer’s errors (13 total, all verified on magnified scan crops):
  `expressd`→`express’d` (`p0014`), `to’allow`→`to allow` (`p0019`), `me.`→`me` (`p0040`), `Fondess`→`Fondness` (`p0048`), `jenoy`→`enjoy` (`p0079`), `know-`→`knowing` (`p0088`), `whlch`→`which` (`p0097`), `cold`→`could` (`p0104`), `have`→`I have` (`p0124`, dropped `I` across page turn where `p0123` prints catchword `I have`), `discursiing`→`discoursing` (`p0125`), `whieh`→`which` (`p0135`), `pleases.`→`pleases,` (`p0140`), `unavoidabe`→`unavoidable` (`p0145`).
- Preserved as printed: all genuine 1715 spellings (`stich’d`, `sollicitous`, `perswaded`, `chuse`, `Melancholly`, `tiresom`, `handsom`, `tast`, `wast`, `sate`, `wou’d`, `beautious`, `surrendred`, `wondred`, `flowry`, `busie`, `odness`, `Mariage`, `paralell’d`, `immediatly`, `imediately`, `Destraction`, `Filicity`, `imbraceing`, `pronounc’d`, `subdu’d`, `threw`, `then`), all proper-name variants (`Brisantum`/`Brisantium`, `Dulantin`/`Dulantine`, `Patisithia`/`Patasithia`, `Torgin`/`Targin`, `Emanda`/`Emenda`, `Steelentia`/`Stellinta`, `Hosilta`, `Ibenia`/`Ibemilt`/`Ibemita`/`Ibernia`, `Sailings`), and misnumbered printed folio `( 64 )` on `p0097` (p. 94).
- Completeness (`worddiff.py` + `f↔s`-normalized full-book diff against `_djvu.txt`): 0 dropped lines or words across all 147 leaves (all raw flags verified as IA long-`ſ` DjVu OCR noise).
- HTML preview (`/tmp/novels/german-atalantis-anon/html_preview`): inspected `index.html`, `01.html`, `02.html`, and `03.html` — clean TOC (3 divisions), title page, ornament figure (`alt="Decorative printer’s-flower headpiece"`), 143 body IA leaf URLs (`n4`–`n146`), 13 `<span class="corr">` entries and table, symmetric `<h2>` subheadings, and `FINIS.`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-09 | — | 147 fetched / 147 queued | Eligibility re-checked (incl. *Hanover Tales*), 4 sheets + 19 full leaves + 147-leaf pixel scan clean; Drive cached (5 parts); 2 crops verified; 6 draft batches prepared |
| Stage 2–3 draft/verify/judge | 2026-12-09 | Pro / Flash / Pro | 147 / 147 | Full 147-leaf draft, Flash second pass, blind Pro judge on 10 spots (7 verified, 2 draft, 1 neither) |
| Stage 4 QA | 2026-12-09 | Pro (qa-german) | 147 / 147 | All 10 judged spots + 8 unjudged Flash markup edits + front/verse/letter spot-reads + 1715 `f↔s`/OOV/proper-name sweep checked on magnified crops; 11 markup/text fixes, 13 `[[corr]]`; `worddiff` 0 drops; HTML preview verified; pure-Python preflight `0 to fix, 0 waived` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-09 | preflight PASS: german-atalantis-anon v1 — 0 to fix, 0 waived — tools@c3f0ff4c 2026-12-09 | corpus audits | First publication (112th novel; first 1710s novel) |
