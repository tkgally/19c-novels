# The Hermit: A Novel — Margaret Minifie (1769)

IA: `hermitnovel01lond` (Vol. I, 214 leaves) and `hermitnovel02lond` (Vol. II, 206 leaves) — University of Illinois Urbana-Champaign, 500 ppi, 420 leaves total.
Eligibility: checked 2026-11-29 (vetting subagent + Google Search verification): first edition London: Printed for H. Gardner, J. Walter, and G. Pearch, 1769, 2 vols., published anonymously (“By a Lady”; 1770 Dublin ed. names Miss Minifie). Not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Celebration of Women Writers, VWWP, or Penn Online Books Page; no post-1914 non-POD print edition (modern scholarly editions cover *Barford Abbey*, not *The Hermit*). Margaret Minifie (1734–1803) died >70 years ago.

## Status
Published v1 (2026-11-29).

## Page map
- **Volume I (`p0000`–`p0213`, 214 leaves, `hermitnovel01lond`)**:
  - `p0000` black backdrop (`Delete`/hidden) · `p0001` marbled front cover · `p0002` inside front cover + UIUC bookplate · `p0003`–`p0006` blank front flyleaves (`p0003` manuscript pencil note, `p0004` IA digitization overlay)
  - `p0007` half-title (`THE / HERMIT. / VOL. I.`) · `p0008` blank verso
  - `p0009` title page (`MDCCLXIX.`, manuscript ink `ATKINS` in margin omitted) · `p0010` blank verso
  - `p0011`–`p0202` body text, printed pp. `[1]`–`192` (`scan - 10 = printed_page`; `CHAP. I.`–`CHAP. XIV.`, with `CHAP. VII.` skipped in the 1769 printing between `p0048` `CHAP. VI.` and `p0078` `CHAP. VIII.`; `p0202` ends `END of the FIRST VOLUME.`)
  - `p0203`–`p0207` blank endpapers/pastedown · `p0208` marbled back cover · `p0209`–`p0213` black backdrop, ColorChecker targets, white cards (hidden)
- **Volume II (`p1000`–`p1205`, 206 leaves, `hermitnovel02lond`)**:
  - `p1000` black backdrop (`Delete`/hidden) · `p1001` marbled front cover · `p1002` inside front cover + UIUC bookplate · `p1003`–`p1006` blank front flyleaves
  - `p1007` half-title (`THE / HERMIT. / VOL. II.`) · `p1008` blank verso
  - `p1009` title page (`MDCCLXIX.`, manuscript ink `Miss` / `ATKINS.` crossing out `A LADY.` omitted) · `p1010` blank verso
  - `p1011`–`p1194` body text, printed pp. `[1]`–`184` (`scan - 1010 = printed_page`; `CHAP. XV.`–`CHAP. XIX.`; `p1194` ends `F I N I S.`)
  - `p1195`–`p1199` blank endpapers/pastedown · `p1200` marbled back cover · `p1201`–`p1205` black backdrop, ColorChecker targets, white cards (hidden)
- **Scan check**: All 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`) and >150 full-size leaves inspected 2026-11-29; zero missing, duplicated, clipped, blurry, or hand-in-frame leaves; continuous pagination across both volumes. Minor printer quirks noted: `CHAP. VII.` skipped in numbering; `p1083` prints `VOL. I.` on directional line; `p0097` repeats signature `E 3`; `p0013` top-right `3` heavily inked.

## Decisions
- Transcribe `p0007`–`p0202` (Vol. I, 196 leaves) and `p1007`–`p1194` (Vol. II, 188 leaves) = 384 leaves total (including 4 blank versos `p0008`, `p0010`, `p1008`, `p1010`).
- Cover image: full-colour Volume I title page (`p0009`). Ornaments cropped (`--gray --max 600`) and listed in `book.json` `ornaments`: `p0009-1` (Vol. I title fleuron), `p0011-1` (Vol. I headpiece), `p1011-1` (Vol. II headpiece); single-line typographic rules above Chapters II–XIV and XVI–XIX omitted as decorative chapter rules.
- 18th-century typography: long `ſ` → `s`; omit bottom-right catchwords and printer’s signatures (`VOL. I. B`, etc.); strip repeated left-margin `“` marks on continuation lines while keeping modern multi-paragraph quotation marks; preserve small-caps paragraph openings (`T<sc>he</sc>`, etc.), full-cap drop-initial chapter openings (verified on all 18 chapter scans), authentic 1769 spellings (`sympathetick`, `cambrick`, `shewn`, dialect `<i>keey</i>`, Scipio’s `fater`/`moter`), and italic proper names.
- Marked 9 scan-verified compositor errors with `[[corr]]`: `p0092` (`reservé`→`reserve`), `p0098` (`parties.`→`partner.`), `p0123` (`bear dwhich`→`beard which`), `p0129` (`misfortnnes`→`misfortunes`), `p0131` (`relianee`→`reliance`), `p0139` (`enaged`→`engaged`), `p0169` (`be`→`“be`), `p1038` (`interupt`→`interrupt`), `p1144` (`thy`→`they`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-11-29 | Gemini Pro (`pro`, 16 batches) | 384 (`p0007`–`p0202`, `p1007`–`p1194`) | 384/384 complete, 0 recitation blocks, 0 `〓`; `normalize.py` changed 14 files |
| Second pass | 2026-11-29 | Gemini Flash (`flash`, 16 batches) | 384 | 82 corrections applied (`15` words, `63` markup, `4` punctuation), `0` skipped; confirmed 3 `[[cont]]` removals (`p0019`, `p1103`, `p1186`) and restored 6 false `<sc>` removals by Flash Batch 06 (`p0143`, `p0144`, `p0146`, `p0147`, `p0149`, `p0151`) |
| Blind judge & scan checks | 2026-11-29 | Gemini Pro (`pro`) + visual crops | 19 spots on 19 pp + 35+ scans/crops | Judge picked `15` verified / `4` draft; visual scans overturned 3 draft picks (`p1034` `“EDWARD`, `p1083` `<i>ford</i>`, `p1103` `“I <sc>always</sc>`); fixed `p1082` double `</i>`, all 18 chapter drop-cap openings, and 9 magnified-crop `[[corr]]` marks; full `_djvu.txt` word-stream diff showed 0 dropped lines across 43,221 words |
| Blind sampled audit | 2026-11-29 | Gemini Pro (`pro`) | 6 (`p0046`, `p0163`, `p0172`, `p1035`, `p1040`, `p1099`; `--min-chars 450`) | `30/30` planted errors found (`100%` recall), `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-11-29 | `preflight PASS: hermit-minifie v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, folios 1, quote-balance 1, accents 1, rare-forms 2, serial-commas 1 — tools@57c797e 2026-11-29` | 6 pp, `30/30` (`100%`), `0` real errors | First publication; first 18th-century novel on the site (1769, 2 vols., 3 ornaments) |
| 2 | 2026-12-06 | `preflight PASS: hermit-minifie v2 — 0 to fix, 0 waived; to look at: hyphen-joins 8, folios 1, quote-balance 1, accents 1, rare-forms 2, serial-commas 1 — tools@8a88514b 2026-12-07` | Corpus `audit-002` (5 pp., 1 error fixed) | Restored printed 2-em dash (`Mr.——`) on Vol. II p. 96 (`p1106`) |
| 3 | 2026-12-09 | preflight PASS: hermit-minifie v3 — 0 to fix, 0 waived — tools@4142f46a 2026-12-09 | audit-005 | Restored full-cap AH on Vol. II p. 37 (p1047) |
