# Emilia de St. Aubigne: A Novel — Anne Burke (1788)

IA: `bim_eighteenth-century_emilia-de-st-aubigne-a_burke-mrs_1788` (British Library / Internet Archive BIM microfilm; 231 leaves, 800 ppi, `hidden_leaves: []`).
Eligibility: checked 2026-12-16 in `data/queue.json` (1788 English novel published as “By the Author of Ela, or The Delusions of the Heart”; no free digital reading edition; no post-1914 print edition; pre-1914 rule met).

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS, 0 to fix, 0 waived; HTML/EPUB/ODT verified) | Next step: `@coordinator` publication via `tools/publish.py`.

## Page map
- `p0000`–`p0003`: **excluded** (duplicate initial microfilm shots of title page `p0000`, verso `p0001`, p. [1] `p0002`, and blank endpaper `p0003`)
- `p0004`: Title page (*EMILIA DE ST. AUBIGNE. A NOVEL. BY THE AUTHOR OF ELA, OR THE DELUSIONS OF THE HEART. … LONDON: PRINTED FOR C. ELLIOT, AND T. KAY, OPPOSITE SOMERSET-PLACE, STRAND, AND C. ELLIOT EDINBURGH. M.DCC.LXXXVIII.*)
- `p0005`: blank title-page verso (`[[page ?]]` / `[[blank]]`; manuscript shelfmark `1607/-2504` and British Museum stamp `15 APR 71`)
- `p0006`: p. [1] (`CHAP. I.`)
- `p0007`–`p0144`: pp. 2–139 (continuous, `printed = leaf - 5`; p. 62 misnumbered `162` on `p0067`)
  - `p0025` p. 20 `CHAP. II.` · `p0057` p. 52 `CHAP. III.` · `p0073` p. 68 `CHAP. IV.` · `p0090` p. 85 `CHAP. V.` · `p0108` p. 103 `CHAP. VI.` · `p0123` p. 118 `CHAP. VII.` · `p0139` p. 134 `CHAP. VIII.`
- `p0145`–`p0146`: **excluded** (`source.hidden_leaves: [145, 146]`; duplicate camera spread of pp. 138–139, identical to `p0143`–`p0144`)
- `p0147`–`p0228`: pp. 140–221 (continuous, `printed = leaf - 7`; ends cleanly `FINIS.` on p. 221)
  - `p0148` p. 141 `CHAP. IX.` · `p0156` p. 149 `CHAP. X.` · `p0172` p. 165 `CHAP. XI.` · `p0177` p. 170 `CHAP. XII.` · `p0183` p. 176 `CHAP. XIII.` · `p0191` p. 184 `CHAP. XIV.` · `p0202` p. 195 `CHAP. XV.` · `p0213` p. 206 `CHAP. XVI.`
- `p0229`–`p0230`: **excluded** (back flyleaf with upside-down manuscript notes, blank back endpaper)

**Transcription range:** `p0004`–`p0144`, `p0147`–`p0228` (223 page files: title page + blank verso + pp. [1]–221; 27,159 reading words).

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`), 18 full-size leaves, and pixel-extent text-block height scan checked 2026-12-16. Problems: **none** (zero missing pages, zero torn/short text pages, sharp 800 ppi microfilm type throughout). Note that IA’s `_scandata.xml` `pageNumber` metadata had mis-shifted leaf numbers and falsely reported a duplicate at leaves 192–195; visual inspection confirmed `p0192`–`p0195` are continuous pp. 185–188 and the actual duplicate spreads are `p0000`–`p0003` and `p0145`–`p0146`, with the novel ending on p. 221 (`p0228`).

## Decisions
- **Cover image:** `images/cover.jpg` cropped from full-size colour title page `p0004` (`0.055,0.032,0.94,0.968`, 602×1000 px, visually verified); microfilm scan has no binding cover and no illustrations/ornaments (only plain horizontal rules).
- **18th-century typography:** long `ſ` modernized to `s`; bottom-right catchwords, printer’s signatures, running headers, and drop-head title on p. [1] omitted; running left-margin opening quotation marks normalized to modern multi-paragraph quotation convention. Genuine 18th-century spellings and dialect forms (`shew`, `chear`, `surprize`, `intreaty`, `goaler`, `seperate`, `pacquet`, `heretick`, `shoud’nt`, `whereever`, `then` for `than`) preserved unmarked.
- **Chapter openings:** all 16 chapter openings verified on zoomed scan crops to use a drop initial followed by full capitals (not small capitals); harmonized `p0108`, `p0123`, `p0172`, `p0177`, and `p0213` from `<sc>` to full capitals.
- **Printer’s errors (`[[corr]]`, 30 total):** every candidate confirmed on zoomed scan crops before marking (`p0014` `discrning`, `p0028` missing `“`, `p0057` `friends,`, `p0063` `hevery ope`, `p0065` `Harriet. Clifton.` & `palid`, `p0069` missing `“`, `p0074` `sliped`, `p0077` `Woodvilie`, `p0078` `<i>ax</i>.` & `interruped`, `p0113` stray `”`, `p0116` `sum-beams`, `p0122` `paradoxial`, `p0125` `detirium`, `p0126` `faimily`, `p0128` `Chan paigne`, `p0134` `splended`, `p0142` `Mrs,`, `p0148` `enthusiasim`, `p0155` `deprieved`, `p0178` duplicated `can ` at page top, `p0193` `paused—-and`, `p0197` `taping`, `p0203` `cha ming` & `generonsly`, `p0214` `boson`, `p0215` `presenr`, `p0222` `minature`, `p0224` `penitance`).
- **Stage 4 scan-crop & `f↔s` catches:** fixed long-`ſ` misread `fought`→`sought` on `p0088`; fixed false single quotes `!’”`→`!”` on `p0112` (2x); fixed `To <i>Mrs. WOODVILLE.</i>` on `p0224`, small-cap signature `D<sc>orothy</sc> R<sc>ailton</sc>` on `p0109`, and uniform imprint lines on `p0004`. All 14 `hyphen-joins` verified as non-compound words (no `keep_hyphens` needed). Full `_djvu.txt` `worddiff.py` completeness check run (all diffs caused by noisy 1788 long-`ſ` DjVu OCR and duplicate spread `p0145`–`p0146`; zero missing lines).
- **Drive cache:** 8 parts (57.8 MB) uploaded to subfolder `emilia-de-st-aubigne-burke` (`1yDcJ9T_QOBmChduAZyJoSGT-kGHygHgZ`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-16 | prep-emilia | 231 leaves fetched; 222 in range | Complete & clean; Drive cached; `cover.jpg` cropped |
| Stage 2–3 draft, verify & judge | 2026-12-16 | Gemini Pro + Gemini Flash + Pro judge | 222 leaves | Independent Flash second pass + blind Pro judge (8 spots on 8 pages: 7 verified, 1 draft) |
| Stage 4 cleanup & preflight | 2026-12-16 | finish-emilia | 223 page files | Added blank `p0005.txt`, hid `[145, 146]`, harmonized 16 chapter openings, crop-verified 30 `[[corr]]`, `f↔s` sweep, `worddiff.py`, spot-read title/verse/letters, HTML check, `preflight.py` PASS |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: emilia-de-st-aubigne-burke v1 — 0 to fix, 0 waived; to look at: hyphen-joins 14, folios 2, quote-balance 3, rare-forms 1, serial-commas 3 — tools@67d8ac156 2026-12-16` | — | Ready for publication |
