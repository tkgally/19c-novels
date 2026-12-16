# The Freaks of Fortune; or, Memoirs of Captain Conyers — Anonymous (1790)

IA: `bim_eighteenth-century_the-freaks-of-fortune-o_1790` (Internet Archive / British Museum copy via Eighteenth Century microfilm `IA40313509-13`; 193 leaves, 800 ppi).
Eligibility: pre-1914 English novel (1790; London: Printed for C. Stalker, Stationers’ Court, Ludgate-Street, 1 vol.); complete, crisp 800 ppi scan on IA; no other free digital reading edition and no post-1914 print edition (`data/queue.json` checked 2026-12-15).

## Status
Stage reached: Published v1 | Next step: none

## Page map
- `p0000`: Half-title (`THE / FREAKS OF FORTUNE.` between double horizontal rules; unnumbered, `front`, `reading: false`).
- `p0001`: Blank verso of half-title (British Museum circular stamp only; `[[blank]]` written in `pages/p0001.txt`).
- `p0002`: Title page (`THE / FREAKS OF FORTUNE; / OR, / MEMOIRS / OF / CAPTAIN CONYERS. / A NOVEL. / [swell rule] / LONDON: / PRINTED FOR C. STALKER, STATIONERS’ COURT, / LUDGATE-STREET. / MDCCXL.`; unnumbered, `titlepage`). Note: `MDCCXL.` is a 1790 printer’s misprint for `MDCCXC.` (confirmed by C. Stalker’s 1788–1789 books advertised on `p0190`–`p0191` and ESTC/BL catalogue).
- `p0003`: Blank verso of title page (British Museum circular stamp only; `[[blank]]` written in `pages/p0003.txt`).
- `p0004`–`p0123`: Main narrative, Part I (pp. `[1]`–`( 120 )`; opens with `# The Freaks of Fortune.` and drop-cap `L` + `ET`; ends on p. 120 with 3 lines and bottom-right catchword `HISTORY`).
- `p0124`–`p0152`: Interpolated tale *History of Henrietta le Clerq.* (pp. `( 121 )`–`( 149 )`; opens with `## <i>History of Henrietta le Clerq.</i>` and drop-cap `H` + `ENRIETTA LE CLERQ,`; concludes after the first paragraph of p. 149, where the main narrative resumes with “When Mrs. Bellmour had finished the melancholy history of Henrietta…”).
- `p0152`–`p0189`: Main narrative resumed to end (pp. `( 149 )`–`( 186 )`; ends on p. 186 with 3 lines + `FINIS.`, followed by British Museum date stamp `4 DE 58`).
- `p0190`–`p0191`: Publisher’s advertisements (`BOOKS printed for C. STALKER.`, 2 unnumbered pages, `advertisements`, `reading: false`).
- `p0192`: Trailing blank leaf after advertisements (excluded).

**Hidden leaves (`scandata.xml`):** none (`[]`).
**Page files (`pages/`):** `p0000`–`p0191` (192 leaves total: 190 text leaves + 2 `[[blank]]` versos `p0001`, `p0003`; `p0192` excluded).

Scan check: all 5 contact sheets (`sheet-01.jpg`–`sheet-05.jpg`), full header-strip verification of all 186 printed page numbers (`p0004` `[1]` and `p0005`–`p0189` `( 2 )`–`( 186 )` via `folios2.jpg`), 20 full-size leaves (`p0000`–`p0005`, `p0045`, `p0085`, `p0123`–`p0124`, `p0126`, `p0131`, `p0146`, `p0148`, `p0152`, `p0173`, `p0180`, `p0186`, `p0189`–`p0192`), and an automated inner-frame pixel-extent check across all 193 leaves checked 2026-12-16.
Problems: **none**. All 186 printed text pages run continuously (`printed_page = leaf_num - 3`) with zero missing, duplicated, torn, folded, clipped, or obscured leaves. A few pages have light inking in small patches (`p0126`, `p0146`, `p0186`) or a small ink blot over “by” on ad page `p0191`, all fully legible at 800 ppi.

## Typographic notes (1790 print)
- Long s (`ſ`) throughout -> normalize to `s`; full `f↔s` rare-word and proper-name sweep completed in Stage 4.
- Centered parenthesized page numbers `( 2 )`–`( 186 )`, no running heads.
- Bottom-right catchwords and centered printer’s signatures (`B`–`I 5`) omitted.
- Running left-margin quotation marks (`“`) down multi-line speeches/narratives (e.g., `p0052`–`p0064`) removed, retaining opening and closing marks as printed.
- Drop-cap openings followed by full capitals (`LET` on `p0004`, `HENRIETTA LE CLERQ` on `p0124`, `MYRTLE` on `p0190`) transcribed as plain capitals.
- No illustrations or pictorial ornaments (only plain horizontal / swell rules).
- Cover image: `images/cover.jpg` (569×1000 px, 43 KB) cropped from full-size `p0002` (title page), visually verified.

## Drive cache
- Subfolder `freaks-of-fortune-anon`: `1O6ICFRaFi_Hcx8pYAJgiHKbWWOocMNhz`
- 5 parts (`pages-001.zip`–`pages-005.zip`, 37.1 MB total).

## Decisions
- Title-page date `MDCCXL.` preserved faithfully as printed on `p0002` and documented in `notes_on_text` and `summary`, with `year: 1790` in `book.json`.
- Opening heading `# The Freaks of Fortune.` included on `p0004` (unchaptered single-narrative novel, matching `thelamont-anon`); interpolated tale *History of Henrietta le Clerq.* (`p0124`–`p0152`) kept as a `## <i>History of Henrietta le Clerq.</i>` subheading within the continuous chapter since it ends mid-page on p. 149.
- Blank versos `p0001.txt` and `p0003.txt` written as `[[page ?]]\n\n[[blank]]\n` for continuous leaf coverage (`p0000`–`p0191`).
- Overturned 6 of 8 blind-judge picks (`p0078` `forrow`→`sorrow`, `p0080` `fitting`→`sitting`, `p0083` `foul`→`soul`, `p0084` `fight`→`sight`, `p0092` `foul`→`soul`, `p0096` `foothed`→`soothed`) after 4× crop verification confirmed all 6 are long `ſ` (no right crossbar); confirmed the other 2 judge picks (`p0115` `see`, `p0170` `seeing`) and verified `p0097` unjudged Flash edit (`buthe`) as a real printed missing-space typo (`[[corr buthe|but he]]`).
- Confirmed 28 genuine 1790 printed compositor errors on magnified crops / 800 ppi scans and marked each `[[corr printed|corrected]]`: `p0008` `fobbing|sobbing` (true wrong-sort `f` at 6×), `p0009` `fobbing|sobbing` (true wrong-sort `f` at 6×), `p0021` `dictinction|distinction`, `p0034` `when when|when`, `p0036` `F eeman|Freeman`, `p0047` `as as|as`, `p0055` `exerted.|exerted.”`, `p0059` `instant.|instant.”`, `p0086` `Mrs,|Mrs.` & `rivaliry|rivalry`, `p0087` `hastily,”|hastily,`, `p0088` `them.|them.”`, `p0097` `buthe|but he`, `p0103` `withou tan|without an`, `p0112` `obtained.”|obtained.`, `p0115` `my|“my`, `p0122` `virtue.|virtue.”`, `p0128` `borneany|borne any`, `p0138` `sh|she` & `i|it`, `p0140` `Hentietta|Henrietta`, `p0146` `eyes;”|eyes;`, `p0147` `mistaken.|mistaken.”`, `p0157` `tresolutions|resolutions`, `p0168` `impuse|impulse`, `p0169` `surpise|surprise` & `a|as`, `p0191` `confimed|confirmed`. Also restored italic `<i>George!</i>` on `p0055` and kept `p0132` `a[[supplied ny]]` (uninked right-margin letters).
- Preserved genuine 1790 spellings (`rigourous`, `ecclaircissement`, `Maréchausés`/`Meréchausés`, `surprize`, `shew`, `your’s`, etc.) and proper-name variants (`Bellmour`/`Belmour`/`Bellmore`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 Prep | 2026-12-16 | book-freaks | 193 scanned / 190 to draft | IA fetched once; 193 leaves prepared; 5 contact sheets + 186 folios + 20 full-size leaves + pixel-extent check all clean; 5 parts cached to Drive (`1O6ICFRaFi_Hcx8pYAJgiHKbWWOocMNhz`); `cover.jpg` cropped & verified; 8 draft batches prepared. |
| Stage 2 Draft | 2026-12-16 | gemini-pro | 190 (`p0000`, `p0002`, `p0004`–`p0191`) | Complete 8 batches, normalized; 0 recitation blocks. |
| Stage 3 Verify & Judge | 2026-12-16 | gemini-flash / gemini-pro | 190 / 8 spots | Flash second pass + review (8 word spots, 1 markup edit `p0097`); Pro blind judge picked 6 verified / 2 draft. |
| Stage 4 Structure & Verification | 2026-12-16 | s4-freaks | 192 (`p0000`–`p0191`) | Overturned 6/8 judge long-`ſ` misreads on 4× crops; verified all 53 `worddiff` runs (0 dropped lines/words); full `f↔s`, rare-word, 1–2 letter, double-word, and quote-balance sweeps; added blank versos `p0001`/`p0003` and `# The Freaks of Fortune.` on `p0004`; marked 28 crop-verified `[[corr]]` typos; restored `<i>George!</i>` (`p0055`); spot-read front matter, `p0004`, `p0124`, `p0152`, `p0165`, `p0189`–`p0191`; finalized `book.json`. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: freaks-of-fortune-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, quote-balance 8 — tools@05152c103 2026-12-16` | — (periodic corpus audit) | First publication (179th novel; 192 pp., 25,464 reading words, 28 [[corr]]). |
