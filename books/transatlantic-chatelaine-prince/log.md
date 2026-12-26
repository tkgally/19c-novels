# A Transatlantic Chatelaine — Helen Choate Prince (1897)

IA: `transatlanticcha00prin` (Boston Public Library; 482 leaves).
Eligibility: re-checked 2026-12-26: original English novel published in 1897 (Boston and New York: Houghton, Mifflin and Company; Helen Choate Pratt Prince, b. 1857). Complete 360 ppi scan with `_jp2.zip`, zero gaps. Not in PG, Wikisource, or post-1914 trade/scholarly print edition.

## Status
Stage reached: published v1 (2026-12-26) | Next step: none (complete).

## Page map
- `p0000`–`p0005` target, front cover (`cover.jpg`), bookplate/stamp, blank endpapers (hidden)
- `p0006` publisher’s ad (`Books by Helen Choate Prince`, JSON only)
- `p0007` title page (Riverside Press device `p0007-1.jpg`)
- `p0008` copyright page (`Copyright, 1897`)
- `p0009`–`p0473` printed pp. [1]–465 (offset `leaf = page + 8`, Chapters I–XXI)
- `p0474`–`p0481` blanks, BPL barcode, back cover, target (hidden)
Scan check: all 13 contact sheets (`sheet-01.jpg`–`sheet-13.jpg`) and 24 full-size sample leaves checked 2026-12-26; problems: none (crisp, complete scan).

## Decisions
- `cover.jpg` cropped from `p0001` (front cloth cover with clear title and ornament); Riverside Press device cropped from `p0007`.
- Four genuine wrong-sort stray periods on Riverside Press plates marked `[[corr]]` (`p0015`, `p0016`, `p0038`, `p0181`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-26 | Gemini Pro (36 direct) + `ocr_fallback.py` (432) | 468/468 | 15 recitation blocks triggered fallback; 8 fallback chunks, 3 skipped patches resolved |
| Verify | 2026-12-26 | Gemini Flash | 468/468 | 1,171 edits (`1,064` `- ` soft-hyphen joins, `0` skipped) |
| Judge | 2026-12-26 | Gemini Pro (blind A/B) | 11 real spots / 11 pp | 11/11 verified |
| Worddiff | 2026-12-26 | `tools/worddiff.py` | full vol | `djvu=108284 ours=105551 flagged=4`, 0 dropped body lines |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-26 | `preflight PASS: transatlantic-chatelaine-prince v1 — 0 to fix, 0 waived; to look at: hyphen-joins 11, quote-balance 2, drop-head-title 1, accents 4, rare-forms 2, serial-commas 1, missing-stop 3, catchwords 1 — tools@53cc61d1b 2026-12-26` | — | First publication; cover carousel |
