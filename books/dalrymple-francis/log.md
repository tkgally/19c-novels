# Dalrymple: A Romance of the British Prison Ship, The Jersey — Mary C. Francis (1904)

IA: `dalrympleromance00fran` (The Library of Congress; 386 leaves, 300 ppi).
Eligibility: checked 2026-12-21: complete 300 ppi Library of Congress scan on IA (`_jp2.zip`; continuous bracketed folios `[3]`–`[371]`, 0 `_scandata.xml` Deletes); original 1904 English historical novel by Mary C. Francis (New York: James Pott & Company, 1 vol.); not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, CWW, or OBP; no post-1914 non-POD print edition.

## Status
Stage reached: Stage 4 complete (preflight PASS, worddiff clean, HTML preview verified) | Next step: Stage 5 (blind sampled audit & publish)

## Page map
- `p0000` IA calibration/colour card (omitted)
- `p0001` Front cloth cover (`DALRYMPLE / A ROMANCE OF THE PRISON SHIP THE JERSEY / by MARY C. FRANCIS`, source for `images/cover.jpg`)
- `p0002`–`p0006` Front endpapers/flyleaves (`p0002` Library of Congress bookplate; `p0003`–`p0006` blank, omitted)
- `p0007`–`p0008` Title page (with James Pott & Company floral/book emblem `p0007-1`) and Copyright verso (`COPYRIGHTED, 1904, BY JAMES POTT & COMPANY`; LC stamp)
- `p0009`–`p0010` Epigraph (`“The inextinguishable spark, / which fires the souls of patriots.” —LEONIDAS.`) and blank verso
- `p0011`–`p0012` Contents (`[3]`–`[4]`, Chapters I–XXVII + Notes (Appendix) 369; `reading: false`)
- `p0013`–`p0375` Body text, Chapters I–XXVII, pp. `[5]`–`[367]` (formula: printed page = leaf − 8)
- `p0376` Blank verso (`[368]`)
- `p0377`–`p0379` Appendix / NOTES (`[369]`–`[371]`, author’s historical notes citing Captain Thomas Dring’s *Recollections of the Jersey Prison Ship* and Notes for Chapters IV, VI, IX, X, XI, XV, XVIII and XIX)
- `p0380`–`p0385` Blank rear flyleaves/endpapers (`p0384` LC barcode), rear board and calibration card (`p0385`, omitted)

Scan check: all 10 contact sheets, pixel-extent check across all 386 leaves (median `1079×1800`, only outliers `p0000` and `p0385` at `1200×1800`), and 14 full-size leaves (`p0007`–`p0013`, `p0060`, `p0130`, `p0200`, `p0280`, `p0375`, `p0377`, `p0379`) visually verified 2026-12-21; problems: none.

## Decisions
- `images/cover.jpg` (`649 × 1000` px) cropped from front cloth cover `p0001` (dark green cloth with silver/gilt lettering, prison ship *The Jersey* in chains, crossed sabers; recommended carousel kind: `cover`).
- James Pott & Company title-page emblem cropped from `p0007` as `images/p0007-1.jpg` (`399 × 573` px, `--gray --max 600`, `ornaments`).
- Drive cache: folder `1CLNews69RbiJkvoEGMh9sBvQ5IlCCcfy`, 11 parts (`80.7 MB`) uploaded 2026-12-21.
- Stage 4 crop checks verified:
  - `p0007` (`MARY C. FRANCIS`, `JAMES POTT & COMPANY`) and `p0008` (`JAMES POTT & COMPANY`) are full-height capitals, while `C<sc>opyrighted</sc>, 1904, <sc>by</sc>` on `p0008` is small caps.
  - All 27 chapter openings (`p0013`–`p0356`) use full-height capitals after the drop cap; 20 chapters standardized from `<sc>` to full capitals to match the scan and the other 7 chapters (clearing all 7 `openings` notices). Appendix opening `M<sc>y</sc>` (`p0377`) confirmed true small caps.
  - `p0256` confirmed `scarcely` (judge right, Flash misread `c` as `o`).
  - Two unmistakable printer’s errors confirmed on zoomed crops and marked `[[corr]]`: `p0343` (p. 335) `[[corr ee|see]]` and `p0356` (p. 348) `three [[corr men.’|men.]]`.
  - Both `rare-forms` verified intentional: `p0180` `Wale boght` (historical Dutch name for Wallabout Bay, cf. `Wale Bogt` on `p0377`) and `p0279` dialect `flirtin’`.
  - All 6 listed `hyphen-joins` (`attendance`, `overwhelming`, `temperament`, `rebukes`, `nightfall`, `unceremoniously`) verified normal closed words (`keep_hyphens` not needed).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-21 | Gemini Pro | 373 (`p0007`–`p0379`) | 373/373 direct Pro, 0 recitation blocks |
| Second pass | 2026-12-21 | Gemini Flash | 373 | 10 edits proposed |
| Blind judge | 2026-12-21 | Gemini Pro | 8 (9 spots) | 6 draft, 3 verified; Stage 4 crops verified all 6 draft items and restored full-height capitals on `p0007`–`p0008` |
| Stage 4 checks | 2026-12-21 | Tools + crops | 373 | `worddiff.py` 0 dropped lines/sentences across 82,975 words (21 flagged spans all cover/LC stamps/Contents/running headers); 20 chapter openings standardized to full capitals; 2 `[[corr]]` marked (`p0343`, `p0356`); `book.json` finalized (31 divisions, 30 reading); HTML preview (`index.html`, `01.html`, `02.html`, `03.html`, `30.html`) verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-21 | `preflight PASS: dalrymple-francis v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, contents 1, rare-forms 2 — tools@481083605 2026-12-21` | pending | Stage 4 complete; 30 reading divisions (Title Page, Epigraph, Ch. I–XXVII, Appendix: Notes), ~82,760 reading words |
