# Cleora: or, The Fair Inconstant — Anonymous (1752)

IA: `bim_eighteenth-century_cleora-or-the-fair-inc_1752` (Internet Archive, British Museum microfilm; 319 leaves, 800 ppi).
Eligibility: re-checked 2026-12-08:
- Rule 1: Complete, crisp 1-volume 800 ppi IA BIM microfilm scan (`_jp2.zip`, `_scandata.xml`, `_djvu.txt`, 319 leaves). Zero missing, torn, clipped, or illegible text pages; continuous pagination across front matter (`[i]`–`[xvi]`) and body prose (`[17]`–`316`, ending cleanly with `FINIS.`). Leaves `p0295`–`p0296` are verified identical microfilm duplicate retakes of pp. `294`–`295` (`p0293`–`p0294`).
- Rule 2: Original English novel published in 1752 (`1700 <= 1752 <= 1913`), divided into three Books (36 chapters total).
- Rule 3: No free digital reading edition found (checked Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, A Celebration of Women Writers, and web search).
- Rule 4: No post-1914 non-POD print edition found (cited in scholarship solely in the 1752 London edition).
- Rule 5: Published before 1914 (1752).

## Status
Stage reached: Stage 4 complete (all Python preflight checks pass: 0 to fix, 0 waived; ready for final `preflight.py` incl. `epubcheck` + LibreOffice, HTML visual check, and `publish.py`) | Next step: `@coordinator` final preflight + publication.

## Page map
- `p0000`: Half-title (`CLEORA: OR, The Fair Inconstant. A Recent and Authentic History.`, unnumbered `[i]`; typographic fleuron rules top and bottom)
- `p0001`: Blank verso of half-title (`[ii]`)
- `p0002`: Title page (`[iii]`, `MDCCLII.`; used for `images/cover.jpg`)
- `p0003`: Blank verso of title page (`[iv]`)
- `p0004`–`p0009`: `THE PREFACE.` — printed pp. `[v]` (unnumbered `p0004`), `vi`–`x` (`p0005`–`p0009`)
- `p0010`–`p0015`: `THE CONTENTS.` — printed pp. `[xi]`–`[xvi]` (unnumbered; lists Books I–III)
- `p0016`–`p0094`: **Book I** (*Our heroine’s adventures, at her first publick appearance on the stage of life.*), pp. `[17]`–`95` (`p0016` unnumbered drop-head `CLEORA: OR, The Fair Inconstant.` + `BOOK I.` + `CHAP. I.`, then `p0017`–`p0094` = pp. `18`–`95`, Chapters I–XI: `p0016`, `p0021`, `p0026`, `p0030`, `p0038`, `p0045`, `p0051`, `p0059`, `p0064`, `p0072`, `p0085`)
- `p0095`–`p0175`: **Book II** (*Adventures in her more advanced years.*), pp. `[ 96 ]`–`176` (`p0095` drop-head `CLEORA: OR, The Fair Inconstant.` + `BOOK II.` + `CHAP. I.`, Chapters I–IX: `p0095`, `p0102`, `p0111`, `p0117`, `p0125`, `p0133`, `p0145`, `p0149`, `p0171`)
- `p0176`–`p0294`, `p0297`–`p0317`: **Book III** (*Adventures in higher life than formerly, and in foreign parts.*), pp. `[ 177 ]`–`316` (`p0176` drop-head `CLEORA: OR, The Fair Inconstant.` + `BOOK III.` + `CHAP. I.`, Chapters I–XVI: `p0176`, `p0183`, `p0188`, `p0194`, `p0202`, `p0206`, `p0213`, `p0218`, `p0225`, `p0232`, `p0238`, `p0247`, `p0254`, `p0264`, `p0271`, `p0305`; ends on `p0317` = p. `316` with `FINIS.` and British Museum stamp `7 DE 71`)
- `p0295`–`p0296`: Excluded microfilm duplicate retakes of pp. `294`–`295` (identical to clean leaves `p0293`–`p0294`; listed in `source.hidden_leaves`)
- `p0318`: Blank rear endpaper (excluded; listed in `source.hidden_leaves`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), strict interior pixel-extent / text-height / ink-density scan across all 319 prepared leaves, `scandata.xml` continuity check, and 21 full-size leaves (`p0000`, `p0002`, `p0004`, `p0010`, `p0016`, `p0056`, `p0058`, `p0059`, `p0068`, `p0095`, `p0135`, `p0176`, `p0215`, `p0217`, `p0250`, `p0293`, `p0294`, `p0295`, `p0296`, `p0317`, `p0318`) inspected 2026-12-08; problems: none (0 missing, torn, clipped, or illegible text leaves; mild paper show-through on darker-contrast leaves such as `p0056`, `p0058`, `p0215`, `p0217` leaves every letter crisp and legible; `p0295`–`p0296` confirmed identical duplicate retakes of `p0293`–`p0294`).

## Decisions
- Transcribed leaf range: `0-294,297-317` (316 leaves total; excludes duplicate microfilm retakes `p0295`–`p0296` and trailing blank `p0318`).
- Typography notes: 1752 print with long s (`ſ` → `s`), bottom-right catchwords and printer’s signatures (omitted), running left-margin single opening quotation marks (`‘` — normalized to paragraph-opening marks), drop-cap initial followed by full capitals at chapter openings (full capitals, not `<sc>`), and repeated drop-head title `CLEORA: OR, The Fair Inconstant.` above Books I–III (omitted).
- No woodcut illustrations, headpieces, or tailpieces in the volume (only plain horizontal printer’s rules and typographic fleuron bars on the half-title). `images/cover.jpg` cropped from full-resolution title page (`p0002`, 545×1000).
- Structure: `Book I`, `Book II`, and `Book III` are automatically compiled as `kind="part"` divisions from `# Book I.` / `# Book II.` / `# Book III.` with their printed subtitles (43 total divisions, 41 reading divisions, 59,617 reading words / 60,196 total JSON words).
- `keep_hyphens`: `["p0220", "p0311"]` (`Aix-la-Chapelle`, `wedding-chariot`); all other 4 unsettled page-break hyphen joins (`droop-|ing`, `husband-|man’s`, `heart-burn-|ing`, `ter-|minate`) correctly de-hyphenated.
- Leaf D3 vertical paper fold (`p0044`–`p0045`, printed pp. 45–46): 13 pinched letters restored with `[[supplied …]]` (`wi[[supplied t]]h`, `co[[supplied n]]firmed`, `a[[supplied n]]y`, `o[[supplied b]]servation`, `ju[[supplied s]]tly`, `a[[supplied m]]ong`, `h[[supplied i]]s`, `[[supplied w]]here`, `Lindam[[supplied i]]ra`, `civil[[supplied l]]y`, `e[[supplied n]]quiring`, `[[supplied w]]ere`, `so[[supplied m]]e`) and 4 pinched word spaces restored.
- 18 unmistakable printer’s errors marked with `[[corr printed|corrected]]` after magnified scan-crop verification (`whieh`, `Lindamire`, `NOTWITSANDING`, `prettly`, `oppottunity`, `distateful`, `pouuds`, `afterwars`, `bliskly`, `frustate`, `rnore`, `he` after stop, `suprized`, `wat`, `goomy`, missing `‘` before `How`, `preturbation`, `ladjes`). Genuine 18th-century spellings (`pryed`, `quarelling`, `medecinal`, `carelesly`, `eclaircissment`, `publick`, `surprize`, `shew`, `chuse`, `cloaths`, `rellish`, `truely`, `midling`) preserved unmarked.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-08 | Gemini Pro (`pro`) | 316 (`p0000`–`p0294`, `p0297`–`p0317`) | 13 batches, 0 recitation blocks, 0 missing/refused, 0 bad folios, 0 `〓`, 0 leftover `ſ`; `normalize.py` touched 161 files; all 12 batch boundaries + `p0294`→`p0297` verified continuous |
| Verify | 2026-12-08 | Gemini Flash (`flash`) | 316 | 13 batches; `apply-verify`: 20 applied, 0 skipped, 0 `[[cont]]` changes, 0 length outliers; 6 unjudged inline-markup edits checked on scans (2 confirmed roman `Ostend` on `p0014`/`p0225`; 4 false de-italicizations reverted on `p0014`/`p0232`/`p0238`/`p0247` + roman `London;` fixed on `p0014`) |
| Judge | 2026-12-08 | Gemini Pro (`pro`) | 13 (14 spots) | `{'verified': 13, 'draft': 1}`; all 14 spots inspected on 2.5× crops: 4 medium-sure/ink-blot judge picks reverted (`p0059` verso show-through dash, `p0084` stray-speck comma, `p0264` ink-blotted `t` in `than`, `p0313` stray-speck `”`); `p0044` `co[[supplied n]]firmed` fold crease confirmed |
| Stage 4 QC | 2026-12-08 | Manual + tools | 316 | `worddiff.py` verified 0 dropped lines/words; 1752 long-`ſ` `f↔s` + corpus-absent hapax + single-quote balance sweeps caught 4 shared transcription errors (`p0030` `firsit`→`first`, `p0044` `caufe`→`cause`, `p0170` dropped `‘`, `p0305` `neigbourhood`→`neighbourhood`), 18 `[[corr]]`, 13 D3 fold `[[supplied]]`, and title-page/salutation uniform-cap fixes (`p0002`, `p0083`, `p0256`, `p0311`); spot-read title page, Preface, letters, verse, `p0317`; `preflight.py --skip-epubcheck --skip-odt`: **0 to fix, 0 waived** |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-08 | `preflight PASS: cleora-anon v1 — 0 to fix, 2 waived; to look at: hyphen-joins 5, rare-forms 3, serial-commas 1 — tools@941c5ed1 2026-12-08` | Corpus sampled audits (`data/audits.json`) | First publication (103rd published novel); HTML visually verified (`index.html`, `01.html`, `03.html`, `41.html`; caught & fixed `p0295`–`p0296` IA leaf-link offset via `waivers` instead of `hidden_leaves`); `carousel.py add --kind title`. |
