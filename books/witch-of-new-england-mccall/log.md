# The Witch of New England: A Romance — John C. M’Call (1824)

IA: `witchofnewenglan1824mcal` (Phillips Library at The Peabody Essex Museum; 234 leaves, 300 ppi).
Eligibility: re-checked 2026-12-30: complete 300 ppi scan on IA (`_jp2.zip`, `_scandata.xml`, `_djvu.txt`, Philadelphia: H. C. Carey & I. Lea, 1824); ends cleanly with `FINIS.` on printed p. 217 (`p0223`). Original English novel published before 1914; no free digital reading edition elsewhere; no post-1914 print edition.

## Status
Stage reached: Preflight PASS | Next step: Verification by `@verifier` and publication by `@publisher`

## Page map
- `p0000`: colour card (`hidden_leaves`, `addToAccessFormats="false"`)
- `p0001`: front cover (dark blank board; no readable title)
- `p0002`: Essex Institute bookplate (`Purchase / Nov. 30, 1903.`)
- `p0003`–`p0006`: blank flyleaves
- `p0007`: half-title (`THE WITCH OF NEW ENGLAND, A ROMANCE.`) [p. 1] (`kind: "front"`, `reading: false`)
- `p0008`: blank verso [p. 2]
- `p0009`: title page (`THE WITCH OF NEW ENGLAND; A ROMANCE. … PHILADELPHIA: H. C. CAREY & I. LEA.—CHESTNUT STREET. 1824.`) [p. 3] (`kind: "titlepage"`)
- `p0010`: copyright notice (Eastern District of Pennsylvania, July 26, 1824) [p. 4]
- `p0011`–`p0014`: Introduction [p. 5], pp. 6–8 (`kind: "introduction"`)
- `p0015`: Chapter I opening [p. 9]
- `p0016`–`p0223`: text pp. 10–217 (`p0223` ends `FINIS.`), Chapters I–XVII (`Chap. XIII.` as printed; *The Lover: A Dramatic Fragment* embedded in Ch. VI on pp. 59–65 / `p0065`–`p0071`)
- `p0224`–`p0230`: blank endpapers
- `p0231`: inside back cover with barcode sticker
- `p0232`: back cover
- `p0233`: colour card (`hidden_leaves`, `addToAccessFormats="false"`)

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`) and 12 full-size leaves (`p0003`, `p0007`, `p0009`, `p0010`, `p0011`, `p0015`, `p0050`, `p0065`, `p0100`, `p0140`, `p0180`, `p0223`) checked 2026-12-30; `_scandata.xml` page numbering continuous with zero gaps/jumps; all 234 leaves height=1800 px (width 963–1200 px). Problems: none (small folded corner repair on `p0090` covers printed folio `84`; body text complete and legible).

## Decisions
- `p0001` (front cover) has no readable title, so `images/cover.jpg` (535×1000, 62 KB) is taken from the full-colour title page (`p0009`).
- Drive cache folder: `1jNB7LNcdlcy81SCjPVmPDZhI302U_L7o` (`pages-001.zip`–`pages-007.zip`, 55.1 MB).
- `p0009` epigraph and `p0010` copyright notice both print `theis` (`“Call you theis witches?”`); kept as printed.
- No long `ſ` in this 1824 Philadelphia printing.
- Removed drop-head running title `THE / WITCH OF NEW ENGLAND.` above `# Chapter I.` on `p0015`.
- Removed mid-page `[[cont]]` after `</verse>` on `p0093`.
- Reverted 4 bogus Flash unjudged inline-markup edits verified on scan (`p0072`, `p0099`, `p0127`, `p0161`).
- Removed stray speck `‘` before `The` on `p0063` (`features. The`).
- Marked 22 scan-verified printer’s errors with `[[corr printed|corrected]]` (`p0035`, `p0037`, `p0039` ×2, `p0040`, `p0042`, `p0046`, `p0058`, `p0062`, `p0079`, `p0080`, `p0100`, `p0123`, `p0128`, `p0157`, `p0165`, `p0177`, `p0204`, `p0206`, `p0215`, `p0220` ×2).
- Added `keep_hyphens: ["p0129"]` for `eye-balls`.
- Kept `tosing` (`p0114`, ambiguous between `toning`/`tossing`), `wende` (`p0134`, archaic poetic verb), and `vituals` (`p0135`, dialect) unmarked.
- `worddiff.py` against IA `_djvu.txt`: `djvu=71231 ours=68349 flagged=54` — zero dropped lines or sentences (all 54 flags are running heads, printer signatures, or library bookplate/pencil).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-30 | Gemini Helium (Pro-tier) | 28 (`p0007`–`p0024`, `p0032`–`p0041`) | Fast-bailed after 2 consecutive recitation blocks |
| Draft (fallback) | 2026-12-30 | Tesseract (`OMP_THREAD_LIMIT=1`) + Gemini Helium JSONL | 189 (`p0025`–`p0031`, `p0042`–`p0223`) | 2 skipped patches (`p0081`, `p0123`) fixed manually |
| Verify | 2026-12-30 | `gemini-3.8-flash-tiered` | 217 | 74 corrections applied, 0 skipped, 0 length outliers |
| Judge | 2026-12-30 | Gemini Helium (blind A/B) | 29 (32 spots) | 17 draft / 15 verified; 21 spots reviewed on scan |
| Scan/preflight review | 2026-12-30 | Main worker | 217 | 4 Flash markup reverts, 22 `[[corr]]` added, `worddiff` 0 drops |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: witch-of-new-england-mccall v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, quote-balance 8, verse-joins 4, accents 1, rare-forms 3, serial-commas 1 — tools@f622af507 2026-12-30` | — | W3C `epubcheck` 0/0/0; LibreOffice ODT OK |
