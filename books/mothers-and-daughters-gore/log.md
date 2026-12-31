# Mothers and Daughters — Mrs. Gore (1834)

IA: mothersanddaught00goreuoft (Robarts - University of Toronto; 492 leaves, 500 ppi).
Eligibility: re-checked 2026-12-31 (also checked 2026-12-30 in `data/queue.json`): `_jp2.zip` (211.0 MB, 492 leaves) and `scandata.zip` present and complete through p. 463 (`THE END.` and A. Spottiswoode colophon). English novel published 1834 (author Catherine Grace Frances Gore, 1799–1861); no free digital reading edition; no post-1914 reset print edition.

## Status
Stage reached: Ready to publish | Next step: Publish v1 (399th novel)
Preflight stamp: `preflight PASS: mothers-and-daughters-gore v1 — 0 to fix, 0 waived; to look at: hyphen-joins 15, quote-balance 8, caption-tail 1, accents 23, rare-forms 6, lowercase-after-stop 3 — tools@ecbb8ad34 2026-12-31`

## Page map
- `p0001`: Front board / spine barcode (skipped)
- `p0002`: University of Toronto library bookplate (Mrs. Andrew Kellogg) (skipped)
- `p0003`–`p0008`: Blank endpapers / flyleaves (skipped)
- `p0009`: Series title page (`STANDARD NOVELS. No XXXVII. MOTHERS AND DAUGHTERS. ... 1834.`; note right edge of `STREET` slightly clipped)
- `p0010`: Printer’s imprint (`London: Printed by A. Spottiswoode, New-Street-Square.`)
- `p0011`: Blank leaf (skipped)
- `p0012`: Engraved frontispiece plate (`F. Pickering, pinxt. / S. S. Smith, sculp.`)
- `p0013`: Engraved title page with vignette (`F. Pickering, pinxt. / S. S. Smith, sculp.`)
- `p0014`: Blank verso (skipped)
- `p0015`: Printed title page (`MOTHERS AND DAUGHTERS; A NOVEL. ... LONDON: RICHARD BENTLEY... 1834.`)
- `p0016`: Blank verso with University of Toronto library stamp (skipped)
- `p0017`–`p0169`: Volume I text, printed pp. [1]–153 (`printed_page = leaf - 16`; `END OF THE FIRST VOLUME.` on `p0169`)
- `p0170`–`p0316`: Volume II text, printed pp. 154–300 (`VOLUME THE SECOND. CHAPTER I.` on `p0170`; `END OF THE SECOND VOLUME.` on `p0316`)
- `p0317`–`p0479`: Volume III text, printed pp. 301–463 (`VOLUME THE THIRD. CHAPTER I.` on `p0317`; `THE END.` and A. Spottiswoode colophon on `p0479`)
- `p0480`: Blank verso (only show-through from p. 463) (skipped)
- `p0481`–`p0485`: Blank endpapers (skipped)
- `p0486`: University of Toronto library stamp (skipped)
- `p0487`: Library card pocket (skipped)
- `p0488`: Back cover / marbled board (skipped)
- `p0489`: Absent from IA `_jp2.zip`
- `p0490`–`p0491`: Color cards (`addToAccessFormats=false`, in `hidden_leaves`)
- `p0492`–`p0493`: White cards (`addToAccessFormats=false`, in `hidden_leaves`)

Scan check: all 13 contact sheets and 12 full-size leaves (`p0009`, `p0010`, `p0012`, `p0013`, `p0015`, `p0017`, `p0169`, `p0170`, `p0316`, `p0317`, `p0479`, `p0480`) checked 2026-12-31; pixel-height scan shows median `1113×1800`, with only the 4 hidden cards `p0490`–`p0493` (`1046×1566`) as outliers. Problems: none on text pages; slight right-edge trim of `STREET` on series title page `p0009`.

## Decisions
- Use `p0013` (engraved title page with vignette and clear title) as `images/cover.jpg` since front board `p0001` carries no book title.
- Keep `hidden_leaves: [490, 491, 492, 493]` strictly from `mothersanddaught00goreuoft_scandata.xml` (`addToAccessFormats=false`).
- Single-volume Bentley 1834 edition retains internal `VOLUME THE FIRST/SECOND/THIRD` divisions; marked as `parts` starting at `p0017`, `p0170`, `p0317`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Phase 1 prep | 2026-12-31 | coordinator/book-gore | 492 leaves | IA fetch, greyscale prep, 13 contact sheets, Drive cache, image crops, draft batches |

| Draft | 2026-12-31 | Pro | 471 pages | 471/471 direct Pro drafts, 0 fallback |
| Verify | 2026-12-31 | Flash | 471 pages | 471/471 second-pass proofreading, 24 edits, 0 skipped |
| Judge | 2026-12-31 | Pro | 8 pages | Blind A/B spot judge: 9 spots / 8 pages |
| Worddiff | 2026-12-31 | script | 471 pages | `djvu=167657 ours=163834 flagged=6` (all UofT bookplate/pocket or running-head OCR noise, 0 dropped body text) |
| Preflight | 2026-12-31 | script | 471 pages | Fixed `p0013` italic parens, `p0411` mid-page `[[cont]]`, removed `p0017` drop-head title, applied 13 `[[corr]]` marks (`p0040`, `p0061`, `p0074`, `p0093`, `p0129`, `p0134`, `p0137`, `p0151`, `p0165`, `p0294`, `p0295`, `p0423`, `p0466`). PASS (`0 to fix, 0 waived`). |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-31 | `preflight PASS: mothers-and-daughters-gore v1 — 0 to fix, 0 waived; to look at: hyphen-joins 15, quote-balance 8, caption-tail 1, accents 23, rare-forms 6, lowercase-after-stop 3 — tools@ecbb8ad34 2026-12-31` | — | 399th published novel; 1v Bentley Standard Novels with internal 3-vol structure |
