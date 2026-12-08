# Charles and Teresa: An Original Novel — Joseph White (1774)

IA: `bim_eighteenth-century_charles-and-teresa-an-o_white-joseph-novelist_1774` (Internet Archive / British Museum microfilm `IA40310315-35`, shelfmark `1487. aaa. 5.`, 800 ppi, 255 leaves).
Eligibility: checked 2026-12-08 (see `data/queue.json`): original English epistolary historical novel published in Dublin in 1774 (Printed by Messrs. J. Williams, J. A. Husband, T. Walker, and C. Jenkin). Complete 800 ppi scan with `_jp2.zip`, `_scandata.xml`, and `_djvu.txt`. Not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Celebration of Women Writers, Online Books Page, or web search; no post-1914 non-POD print edition; published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 2 complete (252/252 Pro direct drafts checked & normalized; Stage 3 Flash verify batches prepared) | Next step: Stage 3 Flash second-pass verification.

## Page map
- `p0000`: Half-title (`CHARLES and TERESA. / AN ORIGINAL / N O V E L.`; top-right MS shelfmark `1487. aaa. 5.` omitted)
- `p0001`: Blank verso of half-title (British Museum `8 SEP 58` stamp omitted)
- `p0002`: Title page (`CHARLES and TERESA, / AN / ORIGINAL NOVEL. / IN A SERIES OF LETTERS. / FOUNDED ON TRUTH.` + epigraphs from *Life of Ninon d’Enclos* and *Virg. En.* + `BY J. WHITE.` + Dublin imprint `M.DCC.LXXIV.`; pencil `K` under `WHITE` omitted)
- `p0003`: Blank verso of title page (British Museum `8 SEP 58` stamp omitted)
- `p0004`–`p0005`: `PREFACE.` (pp. `[v]`–`vi`; `p0005` prints folio `vi` and catchword `DEDI-`)
- `p0006`: Dedication (`TO / Mrs. CHRISTMAS.`, signed `JOSEPH WHITE.`)
- `p0007`: Blank verso of dedication
- `p0008`–`p0208`: Body text, printed pp. `[1]`–`201` (`leaf - 7 = printed_page`; `p0008` has woodcut headpiece ornament `p0008-1` + drop-head title + `LETTER I.` + signature `B`; continuous through `p0207` = p. 200 and `p0208` = p. 201, catchword `THEY`)
- `p0209`–`p0210`: **Omitted** — microfilm duplicate retakes of printed pp. 200–201 (slightly darker exposure, identical text to `p0207`–`p0208`; waived in `book.json` under `leaves`)
- `p0211`–`p0253`: Body text, printed pp. `202`–`244` (`leaf - 9 = printed_page`; continuous from `p0208` catchword `THEY` → `p0211` `THEY have no other comfort...` through `p0253` = p. 244 ending `Adieu. / VALSAIN.` + `P. S.` + `F I N I S.` + British Museum stamp)
- `p0254`: **Omitted** — blank rear flyleaf

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), full PIL paper-extent/corner-darkness/text-span scan across all 255 leaves (0 short/clipped pages, 0 torn corners), and 27 full-size leaves (`p0000`–`p0008`, `p0027`, `p0029`–`p0031`, `p0158`, `p0161`, `p0169`–`p0171`, `p0184`, `p0206`–`p0211`, `p0226`, `p0238`, `p0252`–`p0254`) visually inspected 2026-12-08. Crisp 800 ppi microfilm scan; zero missing, clipped, torn, or illegible leaves; continuous printed pagination `[v]`–`vi`, `[1]`–`244`. Minor paper smudges/show-through (`p0027`, `p0030`, `p0031`, `p0158`, `p0169`–`p0171`, `p0226`, `p0238`) verified 100% legible at full resolution. Duplicate retake pair `p0209`–`p0210` (repeating pp. 200–201) confirmed slightly darker than clean `p0207`–`p0208` and omitted.

## Decisions
- Transcription leaf range: `p0000-p0208,p0211-p0253` (252 leaves total, excluding duplicate retakes `p0209`–`p0210` and blank rear flyleaf `p0254`).
- Cover image: title page (`p0002`, BIM microfilm scan has no binding/cover).
- Ornaments: woodcut headpiece on `p0008` (`images/p0008-1.jpg`, listed in `book.json` `ornaments`). No other illustrations or decorative ornaments in the book (`F I N I S.` on `p0253` uses plain horizontal rules only).
- 18th-century typography: long `ſ` → `s`; omit bottom-right catchwords, drop-head running titles above `LETTER I.` (keep `CHARLES and TERESA. / A / NOVEL.` or check style convention during Stage 4), and printer’s signatures (`B`, `K 4`, `K 5`, `L`, `M`, etc.); omit library shelfmarks, British Museum stamps, and pencil marks.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-08 | Gemini Pro (`pro`, 11 batches) | 252 (`p0000`–`p0208`, `p0211`–`p0253`) | 252/252 Pro direct complete, 0 recitation blocks, 0 fallback pages, 0 `〓`; `normalize.py` changed 59 files |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
