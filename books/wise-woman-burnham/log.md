# The Wise Woman: A Novel — Clara Louise Burnham (1895)

IA: `wisewomannovel00burn_0` (Boston Public Library; 446 leaves).
Eligibility: re-checked 2026-12-26: original English novel published in 1895 (Boston and New York: Houghton, Mifflin and Co.; Clara Louise Burnham, 1854–1927). Complete 500 ppi scan with `_jp2.zip`, zero gaps. Not in PG, Wikisource, or post-1914 trade/scholarly print edition.

## Status
Stage reached: published v1 (2026-12-26) | Next step: none (complete).

## Page map
- `p0000`–`p0005` calibration card, front cover (`cover.jpg`), bookplate/stamps, blank endpapers (hidden)
- `p0006` publisher’s ad list (`By Clara Louise Burnham`, ca. 1919 reprint, JSON only)
- `p0007` title page (undated Houghton Mifflin / Riverside Press; device `p0007-1.jpg`)
- `p0008` copyright page (`Copyright, 1895`)
- `p0009` Contents (Chapters I–XXVIII)
- `p0010` blank verso (hidden)
- `p0011`–`p0440` printed pp. [1]–430 (offset `leaf = page + 10`)
- `p0441`–`p0445` rear blanks, pastedown, back cover, target (hidden)
Scan check: all 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`) and 22 full-size sample leaves checked 2026-12-26; problems: none (crisp, complete scan).

## Decisions
- `cover.jpg` cropped from `p0001` (front cloth cover with clear silver-stamped title/author); Riverside Press device cropped from `p0007`.
- This BPL copy is a ca. 1919 impression struck from the 1895 plates; noted in `notes_on_text`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-26 | Gemini Pro (5 direct) + `ocr_fallback.py` (429) | 434/434 | Recitation blocks on `p0009`, `p0013`–`p0014`; 8 fallback chunks, 3 skipped patches resolved |
| Verify | 2026-12-26 | Gemini Flash (11 batches) | 430/434 + 4 `NONE` | 587 edits (`526` `- ` soft-hyphen joins, `2` skipped) |
| Judge | 2026-12-26 | Gemini Pro (blind A/B) | 12 real spots / 12 pp | 11 verified / 1 draft (`p0294` confirmed period on scan) |
| Worddiff | 2026-12-26 | `tools/worddiff.py` | full vol | `djvu=99748 ours=97250 flagged=11`, 0 dropped body lines |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-26 | `preflight PASS: wise-woman-burnham v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, quote-balance 3, contents 2, drop-head-title 1, accents 2, rare-forms 3, serial-commas 1, missing-stop 2, catchwords 1 — tools@a78a12203 2026-12-26` | — | First publication; cover carousel |
