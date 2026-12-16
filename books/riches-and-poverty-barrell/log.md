# Riches and Poverty: A Tale — P. Barrell (1808)

IA: `richespovertytal00barr` (Harry Ransom Center, University of Texas at Austin; 228 leaves; 360 ppi; Wolff 313).
Eligibility: checked 2026-12-15 (see `data/queue.json`).

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: Stage 5 publication (`publish.py` + `carousel.py` by coordinator)

## Page map
- `p0000`: colour card / scanner target (`hidden_leaves`)
- `p0001`: front cover (marbled boards, untitled)
- `p0002`–`p0003`: blank front endpapers (pencil shelfmark at top right of `p0003`)
- `p0004`: Internet Archive digitization slip (2025)
- `p0005`: blank verso
- `p0006`: engraved frontispiece (“Emilia in the presence of Sir Edward thanking the old servant for his kindness in offering her his purse.”; `I. Uwins, del.`, `H. Meyer, sculpᵗ.`, published April 1, 1808 by S. Tipper & Joseph Robins) — cropped to `images/p0006-1.jpg`
- `p0007`: title page (`RICHES AND POVERTY: / A TALE. / BY MISS BARRELL.` + epigraph + London: Printed for Samuel Tipper, 37, Leadenhall Street; and Joseph Robins, 57, Tooley Street. 1808.; circular Metropolitan Police Force stamp at right) — cropped to `images/cover.jpg`
- `p0008`: blank verso of title page (`[[blank]]`)
- `p0009`–`p0220`: pp. [1]–212 (continuous body text, `printed = leaf - 8`, Letters I–XXXI, ending cleanly `AMELIA HERMAN.` / `THE END.` / `Printed by Mercier and Co. / King’s Head Court, St. Paul’s Church Yard.` on `p0220` = p. 212; circular Metropolitan Police Force stamp at lower right of `p0220`)
- `p0221`–`p0225`: blank back endpapers
- `p0226`: back marbled pastedown
- `p0227`: back cover / scanner target (`hidden_leaves`)

**Exact `--pages` range transcribed:** `6-7,9-220` (214 leaves: frontispiece `p0006`, title page `p0007`, and body `p0009`–`p0220` = pp. [1]–212; blank verso `p0008.txt` added as `[[blank]]`).

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`), 14 full-size leaves (`p0000`, `p0006`, `p0007`, `p0009`, `p0011`, `p0046`, `p0070`, `p0099`, `p0125`, `p0150`, `p0175`, `p0195`, `p0219`, `p0220`), and a PIL pixel-extent height scan across all 228 leaves checked 2026-12-16; problems: none (zero missing, duplicated, clipped, torn, or unreadable pages; uniform 990–991×1800 interior leaf dimensions; true final page is p. 212 on `p0220`, correcting the `217` OCR typo in `queue.json`). Minor faint ink/paper crease near bottom of `p0125` (p. 117) is fully legible.

## Typography & layout notes
- **No long `ſ` in body text** (modern round `s` throughout; only calligraphic long `s` in the engraved script caption on frontispiece `p0006`, which also spells the heroine’s name “Emilia” rather than “Amelia”).
- **No catchwords.** Centered bottom printer’s signatures (`B`, `B 2`, `B 3`, …) omitted.
- **Running heads** (`RICHES AND POVERTY :` on versos, `A TALE.` on rectos) and outer-corner page numbers omitted (`[[page N]]` only).
- **Letter openings:** drop-head `RICHES AND POVERTY: / A TALE.` + swelled rule on `p0009` above `LETTER I` (no period after `I` on `p0009`), recipient line in small caps (`AMELIA TO CATHERINE.` or `THE SAME TO THE SAME.`), right-aligned place line (`Glamorganshire.`, `Devonshire Place.`, etc.), and small-caps opening word (`I <sc>address</sc> you…`, `E<sc>very</sc> thing…`).
- **Continuations:** mid-letter `IN CONTINUATION.` centered in small caps.
- **Inset verse and tales:** *Verses on the Setting Sun* (`p0044`–`p0045`), *Yahtah: A Ballad* (`p0046`–`p0055`), *The Marriage Day* (`p0085`–`p0089`), *The Story of the Prince of the Mountain* (`p0099`–`p0128`).
- **Illustrations / ornaments:** single engraved frontispiece (`p0006-1.jpg`, 793×1000). Cover uses full-colour title page (`p0007` → `images/cover.jpg`, 550×1000).

## Decisions
- Drive cache uploaded to per-book subfolder `1YJV1JvGMa_b9MmjfeZlH5mUfPQjklSKZ` (`5` parts, `34.6 MB`, recorded in `source.json`).
- `cover.jpg` taken from title page `p0007` (marbled cover `p0001` has no lettering); `p0006-1.jpg` cropped tightly to the engraved plate border (caption transcribed in `p0006.txt`).
- **Stage 4 crop-verified edits:**
  - Marked 9 unmistakable printer’s errors `[[corr]]` after confirming each on magnified scan crops: `p0015` `lengh`→`length`, `p0046` `be`→`he`, `p0059` `onesself`→`oneself`, `p0111` `constitùted`→`constituted`, `p0123` `sinecrity`→`sincerity`, `p0181` `coudescend`→`condescend`, `p0188` `accouut`→`account`, `p0189` `desigu`→`design`, `p0220` `viscissitudes`→`vicissitudes`.
  - Reverted 3 erroneous Flash verifier markup edits (`p0027` `<i>alone</i>` → roman `alone`, `p0030` rejoined single flush-left paragraph, `p0038` `<i>Devonshire Place.</i>` → roman), kept verified `p0007` `<i>LONDON:</i>`, `p0084` `[[page ?]]`, `p0183` `faulteringly`.
  - Fixed `p0133` false comma after `Miss Herman` (paper speck on crop) and 3 false `’”` closing quotes in *The Marriage Day* (`p0086`, `p0088` ×2 → plain `”` on magnified crops); removed 4 unnecessary `<verse>` `[[cont]]` tags at stanza boundaries (`p0086`–`p0089`); added `p0008.txt` (`[[blank]]`).
  - Verified all 8 `quote-balance` items (`p0038`, `p0040`, `p0057`, `p0108`, `p0182`, `p0214`, `p0217` ×2) and `hyphen-joins` (`unreasonable`, `enfeebled`) against scans; `worddiff.py` (`djvu=31242 ours=30026 flagged=4`) confirmed 0 dropped lines/words; HTML preview (`index.html`, `01.html` title page + frontispiece, `02.html`, `11.html`, `32.html`, display controls) inspected.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1. Fetch, scan check, Drive cache, crops | 2026-12-16 | — | 228 leaves (214 to transcribe) | PASS; 5 parts (34.6 MB) in Drive `1YJV1JvGMa_b9MmjfeZlH5mUfPQjklSKZ` |
| 2. Draft | 2026-12-16 | Gemini Pro | 214 leaves (`6-7,9-220`) | 0 blocks |
| 3. Second pass + blind judge | 2026-12-16 | Gemini Flash + Pro | 214 leaves | 14 verifier edits, 7 judge spots |
| 4. Spot-reads, crops, worddiff, preflight | 2026-12-16 | — | 215 page files (`p0006`–`p0220`) | 9 `[[corr]]`, 0 dropped words, HTML preview checked, `preflight PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: riches-and-poverty-barrell v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, quote-balance 8, serial-commas 2 — tools@8ee47d9ec 2026-12-16` | — | Ready for publication |
