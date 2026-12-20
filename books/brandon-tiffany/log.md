# Brandon; or, A Hundred Years Ago — Osmond Tiffany (1858)

IA: `brandonorhundred00tiffiala` (University of California Libraries; 500 ppi; 304 leaves: `p0001`–`p0300`, `p0302`–`p0305`; `p0000` and `p0301` absent from archive).
Eligibility: checked 2026-12-19 (see `data/queue.json`): 1858 original English novel (New York: Stanford & Delisser, 1 vol.), complete 500 ppi IA scan with `_jp2.zip`, no free digital reading edition elsewhere, no post-1914 print edition, pre-1914 author rule met (Osmond Tiffany, 1823–1895).

## Status
Stage reached: READY TO PUBLISH (preflight PASS, worddiff clean, HTML verified) | Next step: `@coordinator` publish (`tools/publish.py brandon-tiffany`, `carousel.py add brandon-tiffany --kind title`).

## Page map
- `p0001`: front cover (blind-stamped dark cloth with `S&D` monogram, untitled)
- `p0002`: front pastedown / flyleaf with library pencil marks
- `p0003`: title page (*Brandon; or, A Hundred Years Ago. A Tale of the American Colonies.*, New York: Stanford & Delisser, 1858)
- `p0004`: title verso (copyright 1858 by Stanford & Delisser; Edward O. Jenkins, Printer and Stereotyper, 26 Frankfort St.)
- `p0005`: dedication (to Rev. Convers Francis, D.D., of Harvard College, Cambridge, Massachusetts; library accession stamp `2054395` at foot)
- `p0006`: blank verso of dedication
- `p0007`–`p0010`: Preface (pp. [v]–viii; dated Swampscott, Mass., August 14, 1858)
- `p0011`–`p0014`: Contents (pp. [ix]–xii; Chapters I–XXXI)
- `p0015`–`p0291`: text, Chapters I–XXXI, pp. (9)–285 (continuous, ending with “The End.” on p. 285)
- `p0292`: blank verso of p. 285
- `p0293`–`p0294`: publisher’s advertisements (Stanford and Delisser, 2 pages)
- `p0295`–`p0299`: blank rear endpapers (`p0298` pencil mark, `p0299` UCLA barcode)
- `p0300`: back cover (blind-stamped dark cloth)
- `p0302`–`p0303`: color cards (`addToAccessFormats=false`)
- `p0304`–`p0305`: white cards (`addToAccessFormats=false`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), 16 full-size leaves (`p0001`, `p0003`, `p0004`, `p0005`, `p0007`, `p0011`, `p0015`, `p0016`, `p0050`, `p0100`, `p0150`, `p0200`, `p0251`, `p0291`, `p0293`, `p0294`), `scandata.xml`, `page_numbers.json`, and automated ink-extent/crop-box scan checked 2026-12-20. Problems: none — 0 `Delete` or duplicate leaves, uniform `1524x2688` interior crop boxes, continuous printed page numbers (9)–285 with 0 gaps, 0 clipped or unreadable pages, crisp 500 ppi print throughout.

## Decisions
- Cover image (`images/cover.jpg`): cropped from full-size colour title page (`p0003`) because the front cloth cover (`p0001`) is untitled (publisher monogram `S&D` only); carousel kind `title`.
- No illustrations or decorative ornaments in the volume (plain horizontal rules only).
- Draft batch range: `3-294` (292 leaves covering title page through rear publisher’s advertisements, including blank leaves `p0006` and `p0292` to keep `pages/` contiguous).
- Drop-head title on `p0015` omitted above `# Chapter I.` so Chapter I opens cleanly without repeating the book title.
- Page-break hyphens: `keep_hyphens: ["p0052"]` keeps dialect drawl `ex-ten-sive` (`p0051`–`p0052`); missing page-break hyphen at bottom of `p0201` (`judged her un` / `justly`) restored as `un-` so it joins cleanly into `unjustly`.
- Inline italics on `p0293`: restored `‘<i>Life-Thoughts</i>’` after scan check; `p0272` roman quotes outside italics confirmed on scan.
- Printer’s errors marked with `[[corr]]` after scan verification (3 total): `p0059` `[[corr wiil|will]]`, `p0216` `[[corr faithfull|faithful]]`, `p0294` `[[corr hisorical|historical]]`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-20 | Gemini Pro | 292 (`p0003`–`p0294`) | 12 batches, 0 recitation blocks, `check-draft` 292/292 complete, `normalize.py` changed 133 files. |
| Verify | 2026-12-20 | Gemini Flash | 292 (`p0003`–`p0294`) | 12 batches; `apply-verify` 292/292 written, 13 corrections applied, 0 skipped; 8 spots on 8 pages prepared for Pro judge; 3 unjudged inline-markup changes checked on scan (`p0272` OK; `p0293` restored `<i>Life-Thoughts</i>`). |
| Judge | 2026-12-20 | Gemini Pro | 8 spots on 8 pages | 4 verified / 4 draft; all 4 `report.txt` items (`p0115`, `p0134`, `p0136`, `p0165`) confirmed on scan. |
| Preflight & Worddiff | 2026-12-20 | — | 292 (`p0003`–`p0294`) | `worddiff.py`: 84,336 words, 0 dropped lines/sentences (all 126 flags are running headers). `preflight.py`: `PASS` (0 to fix, 0 waived; `epubcheck` 0/0/0; LibreOffice ODT->PDF ok). Rendered HTML checked (`01.html`–`34.html`). |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-20 | `preflight PASS: brandon-tiffany v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, rare-forms 8, serial-commas 3, missing-stop 1 — tools@8c0d15243 2026-12-20` | — | Ready to publish. |
