# Patricia Kemball: A Novel — E. Lynn Linton (1875)

IA: `patriciakemballn00lind` (University of Illinois Urbana-Champaign; 476 leaves; Chatto & Windus, Piccadilly, 1875; frontispiece by George Du Maurier; publisher’s catalogue dated Dec. 1879).
Note: IA metadata misspells the author as “Lindon, E. Lynn”; the cover and title page print “E. LYNN LINTON” (Elizabeth Lynn Linton, 1822–1898).
Eligibility: re-checked 2026-12-29 (recorded in `data/queue.json`): complete single-volume scan with `_jp2.zip` (391.5 MB), `_scandata.xml`, and `_djvu.txt`; English novel published 1875 (first pub. 1874); no free digital reading edition elsewhere; no reset post-1914 print edition.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, ready for independent verification by `@verifier-2`) | Next step: `@verifier-2` verification, then `@publisher`.

## Page map
- `p0000`: colour card (`addToAccessFormats="false"`, hidden)
- `p0001`: front cover (dark olive stamped cloth, “PATRICIA KEMBALL” / “E. LYNN LINTON”; cropped to `images/cover.jpg`)
- `p0002`: UIUC library bookplate
- `p0003`: library due-date slip
- `p0004`: blank flyleaf
- `p0005`: half-title (`PATRICIA KEMBALL.`)
- `p0006`: blank verso
- `p0007`: IA digitization notice / blank
- `p0008`: frontispiece engraving by George Du Maurier (printed sideways; cropped and rotated 270° CCW to `images/frontispiece.jpg`)
- `p0009`–`p0010`: tissue guards (`addToAccessFormats="false"`, hidden)
- `p0011`: title page (Chatto & Windus medallion cropped to `images/title-ornament.jpg`)
- `p0012`: blank verso
- `p0013`: dedication (“INSCRIBED / TO / MY BELOVED SISTER / LUCY.”)
- `p0014`: blank verso
- `p0015`–`p0016`: Contents (pp. vii–viii; Chapters I–XLII)
- `p0017`–`p0440`: novel body (pp. 1–424; Chapter I starts on `p0017`, Chapter XLII ends on `p0440` with `THE END.` and printer colophon `BILLING AND SONS, PRINTERS, GUILDFORD, SURREY.`)
- `p0441`–`p0470`: Chatto & Windus 32-page publisher catalogue (skipped; note pp. 15–16 absent in the catalogue between leaves 454 and 455, unrelated to the novel)
- `p0471`–`p0473`: blank endpapers
- `p0474`: back cover
- `p0475`: colour card (`addToAccessFormats="false"`, hidden)

`source.hidden_leaves`: `[0, 9, 10, 475]` (strictly IA `_scandata.xml` `addToAccessFormats="false"` leaves).
Transcribed leaf range: `5,11,13,15-440` (429 transcribed leaves; 434 total files in `pages/` including blank/frontispiece leaves `p0006`, `p0007`, `p0008`, `p0012`, `p0014`).

Scan check: all 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`) and 13 full-size leaves (`p0001`, `p0008`, `p0011`, `p0012`, `p0013`, `p0015`, `p0016`, `p0017`, `p0100`, `p0200`, `p0300`, `p0400`, `p0440`) inspected 2026-12-29; PIL ink-bbox height scan on `p0011`–`p0441` found 0 short/torn pages. Problems: none.

## Decisions
- Front cover `p0001` clearly displays both title and author in colour, so `images/cover.jpg` (635×1000) is taken from the full-size colour scan of `p0001`.
- Frontispiece `p0008` is printed sideways; rotated 270° counter-clockwise to upright `images/frontispiece.jpg` (1000×649) with full “DU MAURIER” signature preserved.
- Title-page medallion cropped to `images/title-ornament.jpg` (600×554).
- Omitted repeated drop-head title `[[center]] PATRICIA KEMBALL.` above `# Chapter I.` on `p0017`.
- Marked three unmistakable printer errors verified on the scans: `p0026` `[[corr good.’|good.”]]`, `p0050` `[[corr good-night.|good-night.”]]`, and `p0291` `[[corr in-|in]]` (stray trailing hyphen at foot of page before `[[cont]]the` on `p0292`).
- Checked remaining preflight `look` items and left as printed: `p0050` “patte” (French *patte*), `p0106` “hough” (substring of “though”), `p0268` “hunches” (bread and meat), `p0406` “bam” (slang), `p0060` unclosed `“` (continues onto `p0061`), `a`/`à` and `ruse`/`rusé` (French), 4 hyphen-joins (`peach-blossom`, `uninterested`, `scarecrow`, `thumb-screw`), and 2 serial-comma false positives (two-item pairs in `book.json`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-29 | Gemini Pro | 4 (`p0005`, `p0011`, `p0013`, `p0015`) | Direct drafting |
| Draft (fallback) | 2026-12-29 | Tesseract + Gemini Pro JSONL | 425 (`p0016`–`p0440`) | Automated recitation filter triggered on direct drafting; drafted via `ocr_fallback.py` |
| Verify | 2026-12-29 | Gemini Flash | 429 | 80 pages changed vs draft |
| Judge | 2026-12-29 | Gemini Pro | 37 pages (42 spots) | `{'verified': 37, 'draft': 5}`; applied |
| Worddiff | 2026-12-29 | anchored `_djvu.txt` check | 429 | 336 anchors, 1.6s, 0 dropped body lines/sentences (11,916-word catalogue trimmed; 13 flagged items are library front matter and running heads) |
| Final fixes & preflight | 2026-12-29 | `book-linton-2` | 434 files (`36 [[corr]]`) | Fixed `p0017`, `p0026`, `p0050`, `p0291`; saved `preflight.txt` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-29 | `preflight PASS: patricia-kemball-linton v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 1, accents 2, rare-forms 4, serial-commas 2 — tools@5950f1787 2026-12-29` | pending | Ready for `@verifier-2` |
