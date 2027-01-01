# Miss Pritchard’s Wedding Trip — Clara Louise Burnham (1901)

IA: `misspritchardswe00burn_0` (Boston Public Library; 388 leaves; `_scandata.xml` `hidden_leaves`: `[0, 387]`, both Color Card).
Eligibility: re-checked 2027-01-01; `check_duplicate.py` PASS (0 matches >= 10% across 436 published novels; highest `wise-woman-burnham`: 0.01%).

## Status
Stage reached: Ready to publish | Next step: `tools/publish.py miss-pritchards-wedding-trip-burnham`

## Page map
- `p0000`: colour card (`addToAccessFormats="false"`, hidden leaf)
- `p0001`: front cover (decorative blue ribbed cloth with gilt title/author and red roses; minor lower-left library sticker)
- `p0002`: blank pastedown/flyleaf
- `p0003`: Boston Public Library Archive Collection bookplate
- `p0004`–`p0007`: blank endpapers/flyleaves
- `p0008`: front advertisement leaf (“By Clara Louise Burnham.”) — JSON only
- `p0009`: title page (`MISS PRITCHARD’S WEDDING TRIP / A Novel / BY / CLARA LOUISE BURNHAM / BOSTON AND NEW YORK / HOUGHTON, MIFFLIN AND COMPANY / The Riverside Press, Cambridge / 1901`), with `images/p0009-1.jpg` (Riverside Press device)
- `p0010`: copyright notice — JSON only
- `p0011`: dedication (`To M. D. / THIS BOOK IS INSCRIBED / WITH HAPPY MEMORIES`)
- `p0012`: blank verso
- `p0013`: printed Contents (Chapters I–XXI, pp. 1–355) — JSON only
- `p0014`: blank verso
- `p0015`–`p0380`: novel text, printed pp. 1–366 (`leafNum = printed_page + 14`; zero gaps or duplicates)
  - Ch. I (`p0015`, p. 1), Ch. II (`p0034`, p. 20), Ch. III (`p0059`, p. 45), Ch. IV (`p0073`, p. 59), Ch. V (`p0097`, p. 83), Ch. VI (`p0119`, p. 105), Ch. VII (`p0134`, p. 120), Ch. VIII (`p0154`, p. 140), Ch. IX (`p0176`, p. 162), Ch. X (`p0191`, p. 177), Ch. XI (`p0202`, p. 188), Ch. XII (`p0219`, p. 205), Ch. XIII (`p0233`, p. 219), Ch. XIV (`p0254`, p. 240), Ch. XV (`p0265`, p. 251), Ch. XVI (`p0285`, p. 271), Ch. XVII (`p0304`, p. 290), Ch. XVIII (`p0320`, p. 306), Ch. XIX (`p0337`, p. 323), Ch. XX (`p0354`, p. 340), Ch. XXI (`p0369`, p. 355)
- `p0381`: blank verso
- `p0382`: Riverside Press colophon — JSON only
- `p0383`–`p0384`: blank endpapers
- `p0385`: library barcode sticker
- `p0386`: back cover
- `p0387`: colour card (`addToAccessFormats="false"`, hidden leaf)

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`) and 17 full-size leaves checked 2027-01-01; leaf dimensions uniformly `1103×1800` for body leaves; `_scandata.xml` printed numbering continuous `p0016`–`p0380` = pp. 2–366; problems: none.

## Decisions
- Drive cache: 10 parts (78.6 MB) in folder `19lUYbibEzaepgk_11fszmOd3hByBFnL8`.
- Images: `images/cover.jpg` (625×1000 JPEG q75 from full-colour front cover `p0001`), `images/p0009-1.jpg` (491×600 greyscale Riverside Press device from `p0009`).
- Draft range: `p0008`–`p0382` (375 leaves). Direct Pro drafting drafted `p0008`–`p0014` and hit recitation blocks on `p0015`–`p0016`; `p0015`–`p0382` (368 leaves) were routed through `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + 8 Gemini Pro JSONL correction batches).
- Marked 4 unmistakable printed typos with `[[corr]]`:
  - `p0036`: `[[corr countenence|countenance]]`
  - `p0196`: `[[corr aud|and]]` (turned `n`)
  - `p0226`: `[[corr preceiving|perceiving]]`
  - `p0369`: `[[corr subiect|subject]]`
- Restored `[[page 83]]` on `p0097` (judge had selected `[[page ?]]`), removed repeated drop-head title above Chapter I on `p0015` (and set `[[page 1]]`), wired `[[image:p0009-1.jpg|The Riverside Press printer’s device]]` on `p0009`, added `"keep_hyphens": ["p0140"]` (`fellow-traveler`).
- Checked preflight observe lists on scan:
  - `rare-forms`: kept intentional dialect/non-English spellings (`hasking` `p0087`, `’ereabouts` `p0098`, `transpor’rted` `p0103`, `lattery` `p0170`, `gitar` `p0309`).
  - `quote-balance`: `p0109`, `p0160`, `p0169`, `p0179`, `p0282`, `p0303` all match printed 1901 quotation marks verbatim.
  - `catchwords`: `p0091→p0092` is a printed dittography (`which she had | had a fortunate`); kept as printed.
  - `accents`: `chateaux` (`p0131`, `p0164`) vs `châteaux` (`p0138`, `p0160`) kept as printed.
- `worddiff.py`: `djvu=88675 ours=86414 flagged=19` (all running heads or front/back OCR noise; 0 dropped lines).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2027-01-01 | Gemini Pro | 7 (`p0008`–`p0014`) | Hit recitation block on `p0015`–`p0016` |
| Draft (OCR fallback) | 2027-01-01 | Tesseract + Gemini Pro | 368 (`p0015`–`p0382`) | 8 JSONL batches; 4 skipped patches resolved |
| Verify | 2027-01-01 | Gemini Flash | 375 | 15 batches; 31 corrections, 0 skipped |
| Blind judge | 2027-01-01 | Gemini Pro | 7 spots (7 pages) | `{'verified': 6, 'draft': 1}`; all flagged + unjudged checked on scan |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: miss-pritchards-wedding-trip-burnham v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 6, verse-joins 2, accents 3, rare-forms 5, serial-commas 1, missing-stop 2, catchwords 2 — tools@7f7eb1c66 2027-01-01` | — | First publication; `epubcheck`: 0/0/0; LibreOffice ODT ok; `worddiff`: 0 dropped lines |
