# The Freaks of Fortune; or, Memoirs of Captain Conyers — Anonymous (1790)

IA: `bim_eighteenth-century_the-freaks-of-fortune-o_1790` (Internet Archive / British Museum copy via Eighteenth Century microfilm `IA40313509-13`; 193 leaves, 800 ppi).
Eligibility: pre-1914 English novel (1790; London: Printed for C. Stalker, Stationers’ Court, Ludgate-Street, 1 vol.); complete, crisp 800 ppi scan on IA; no other free digital reading edition and no post-1914 print edition (`data/queue.json` checked 2026-12-15).

## Status
Stage reached: Stage 1 complete (scan verified, Drive cached, cover cropped, draft batches prepared) | Next step: Stage 2 Pro drafting (`batch-01.md`–`batch-08.md`).

## Page map
- `p0000`: Half-title (`THE / FREAKS OF FORTUNE.` between double horizontal rules; unnumbered, `front`, `reading: false`).
- `p0001`: Blank verso of half-title (British Museum circular stamp only; `[[blank]]`, excluded from draft batches).
- `p0002`: Title page (`THE / FREAKS OF FORTUNE; / OR, / MEMOIRS / OF / CAPTAIN CONYERS. / A NOVEL. / [swell rule] / LONDON: / PRINTED FOR C. STALKER, STATIONERS’ COURT, / LUDGATE-STREET. / MDCCXL.`; unnumbered, `titlepage`). Note: `MDCCXL.` is a 1790 printer’s misprint for `MDCCXC.` (confirmed by C. Stalker’s 1788–1789 books advertised on `p0190`–`p0191` and ESTC/BL catalogue).
- `p0003`: Blank verso of title page (British Museum circular stamp only; `[[blank]]`, excluded from draft batches).
- `p0004`–`p0123`: Main narrative, Part I (pp. `[1]`–`( 120 )`; opens with `THE / FREAKS OF FORTUNE.` and drop-cap `L` + `ET`; ends on p. 120 with 3 lines and bottom-right catchword `HISTORY`).
- `p0124`–`p0152`: Interpolated tale *History of Henrietta le Clerq.* (pp. `( 121 )`–`( 149 )`; opens with italic heading `History of Henrietta le Clerq.` and drop-cap `H` + `ENRIETTA LE CLERQ,`; concludes after the first paragraph of p. 149, where the main narrative resumes with “When Mrs. Bellmour had finished the melancholy history of Henrietta…”).
- `p0152`–`p0189`: Main narrative resumed to end (pp. `( 149 )`–`( 186 )`; ends on p. 186 with 3 lines + `FINIS.`, followed by British Museum date stamp `4 DE 58`).
- `p0190`–`p0191`: Publisher’s advertisements (`BOOKS printed for C. STALKER.`, 2 unnumbered pages, `advertisements`, `reading: false`).
- `p0192`: Trailing blank leaf after advertisements (excluded).

**Hidden leaves (`scandata.xml`):** none (`[]`).
**Draft `--pages` range:** `p0000,p0002,p0004-p0191` (190 text leaves across 8 batches of 25; `p0001` and `p0003` will be written as `[[blank]]` in `pages/`; `p0192` excluded).

Scan check: all 5 contact sheets (`sheet-01.jpg`–`sheet-05.jpg`), full header-strip verification of all 186 printed page numbers (`p0004` `[1]` and `p0005`–`p0189` `( 2 )`–`( 186 )` via `folios2.jpg`), 20 full-size leaves (`p0000`–`p0005`, `p0045`, `p0085`, `p0123`–`p0124`, `p0126`, `p0131`, `p0146`, `p0148`, `p0152`, `p0173`, `p0180`, `p0186`, `p0189`–`p0192`), and an automated inner-frame pixel-extent check across all 193 leaves checked 2026-12-16.
Problems: **none**. All 186 printed text pages run continuously (`printed_page = leaf_num - 3`) with zero missing, duplicated, torn, folded, clipped, or obscured leaves. A few pages have light inking in small patches (`p0126`, `p0146`, `p0186`) or a small ink blot over “by” on ad page `p0191`, all fully legible at 800 ppi.

## Typographic notes (1790 print)
- Long s (`ſ`) throughout -> normalize to `s`; run full `f↔s` rare-word and proper-name sweep in Stage 4.
- Centered parenthesized page numbers `( 2 )`–`( 186 )`, no running heads.
- Bottom-right catchwords and centered printer’s signatures (`B`–`I 5`) omitted.
- Running left-margin quotation marks (`“`) down multi-line speeches/narratives (e.g., `p0052`–`p0067`, `p0093`, `p0113`) -> normalize with `tools/running_quotes.py` / manual verification.
- Drop-cap openings followed by full capitals (`LET` on `p0004`, `HENRIETTA LE CLERQ` on `p0124`, `MYRTLE` on `p0190`) transcribed as plain capitals.
- No illustrations or pictorial ornaments (only plain horizontal / swell rules).
- Cover image: `images/cover.jpg` (569×1000 px, 43 KB) cropped from full-size `p0002` (title page), visually verified.

## Drive cache
- Subfolder `freaks-of-fortune-anon`: `1O6ICFRaFi_Hcx8pYAJgiHKbWWOocMNhz`
- 5 parts (`pages-001.zip`–`pages-005.zip`, 37.1 MB total).

## Decisions
- Title-page date `MDCCXL.` will be preserved faithfully in transcription (and evaluated in Stage 4 for `[[corr MDCCXL.|MDCCXC.]]` vs. note in `notes_on_text`, keeping `year: 1790` in `book.json`).
- *History of Henrietta le Clerq* (`p0124`–`p0152`) starts with a centered italic heading at the top of p. 121 and ends mid-page on p. 149; keep continuous main narrative structure and review division vs. `## ` subheading in Stage 4.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 Prep | 2026-12-16 | book-freaks | 193 scanned / 190 to draft | IA fetched once; 193 leaves prepared; 5 contact sheets + 186 folios + 20 full-size leaves + pixel-extent check all clean; 5 parts cached to Drive (`1O6ICFRaFi_Hcx8pYAJgiHKbWWOocMNhz`); `cover.jpg` cropped & verified; 8 draft batches prepared. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
