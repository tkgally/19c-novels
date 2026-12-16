# Riches and Poverty: A Tale — P. Barrell (1808)

IA: `richespovertytal00barr` (Harry Ransom Center, University of Texas at Austin; 228 leaves; 360 ppi; Wolff 313).
Eligibility: checked 2026-12-15 (see `data/queue.json`).

## Status
Stage reached: Stage 1 (scan check, Drive cache, crops, initial metadata) | Next step: Stage 2 draft (`ocr_batch.py prepare-draft --pages 6-7,9-220`)

## Page map
- `p0000`: colour card / scanner target (`hidden_leaves`)
- `p0001`: front cover (marbled boards, untitled)
- `p0002`–`p0003`: blank front endpapers (pencil shelfmark at top right of `p0003`)
- `p0004`: Internet Archive digitization slip (2025)
- `p0005`: blank verso
- `p0006`: engraved frontispiece (“Emilia in the presence of Sir Edward thanking the old servant for his kindness in offering her his purse.”; `I. Uwins, del.`, `H. Meyer, sculpᵗ.`, published April 1, 1808 by S. Tipper & Joseph Robins) — cropped to `images/p0006-1.jpg`
- `p0007`: title page (`RICHES AND POVERTY: / A TALE. / BY MISS BARRELL.` + epigraph + London: Printed for Samuel Tipper, 37, Leadenhall Street; and Joseph Robins, 57, Tooley Street. 1808.; circular Metropolitan Police Force stamp at right) — cropped to `images/cover.jpg`
- `p0008`: blank verso of title page
- `p0009`–`p0220`: pp. [1]–212 (continuous body text, `printed = leaf - 8`, Letters I–XXXI, ending cleanly `AMELIA HERMAN.` / `THE END.` / `Printed by Mercier and Co. / King’s Head Court, St. Paul’s Church Yard.` on `p0220` = p. 212; circular Metropolitan Police Force stamp at lower right of `p0220`)
- `p0221`–`p0225`: blank back endpapers
- `p0226`: back marbled pastedown
- `p0227`: back cover / scanner target (`hidden_leaves`)

**Exact `--pages` range to transcribe:** `6-7,9-220` (214 leaves: frontispiece `p0006`, title page `p0007`, and body `p0009`–`p0220` = pp. [1]–212; blank verso `p0008` excluded).

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`), 14 full-size leaves (`p0000`, `p0006`, `p0007`, `p0009`, `p0011`, `p0046`, `p0070`, `p0099`, `p0125`, `p0150`, `p0175`, `p0195`, `p0219`, `p0220`), and a PIL pixel-extent height scan across all 228 leaves checked 2026-12-16; problems: none (zero missing, duplicated, clipped, torn, or unreadable pages; uniform 990–991×1800 interior leaf dimensions; true final page is p. 212 on `p0220`, correcting the `217` OCR typo in `queue.json`). Minor faint ink/paper crease near bottom of `p0125` (p. 117) is fully legible.

## Typography & layout notes
- **No long `ſ` in body text** (modern round `s` throughout; only calligraphic long `s` in the engraved script caption on frontispiece `p0006`, which also spells the heroine’s name “Emilia” rather than “Amelia”).
- **No catchwords.** Centered bottom printer’s signatures (`B`, `B 2`, `B 3`, …) must be omitted.
- **Running heads** (`RICHES AND POVERTY :` on versos, `A TALE.` on rectos) and outer-corner page numbers are omitted as usual (`[[page N]]` only).
- **Letter openings:** drop-head `RICHES AND POVERTY: / A TALE.` + swelled rule on `p0009` above `LETTER I` (note: no period after `I` on `p0009`, whereas later letters have `LETTER II.`, etc.), recipient line in small caps (`AMELIA TO CATHERINE.` or `THE SAME TO THE SAME.`), right-aligned place line (`Glamorganshire.`, `Devonshire Place.`, etc.), and small-caps opening word (`I <sc>ADDRESS</sc> you…`, `E<sc>VERY</sc> thing…`).
- **Continuations:** mid-letter `IN CONTINUATION.` centered in small caps (`p0020`, `p0025`, `p0081`, `p0085`, `p0090`, `p0097`, `p0153`, `p0157`, `p0174`, `p0176`, `p0178`, `p0182`, `p0192`, `p0206`, `p0208`).
- **Inset verse and tales:**
  - *Verses on the Setting Sun* (`p0044`–`p0045`, pp. 36–37)
  - *Yahtah: A Ballad* (`p0046`–`p0055`, pp. 38–47; stanza-opening `“` quotes)
  - *The Marriage Day* (`p0085`–`p0089`, pp. 77–81)
  - *The Story of the Prince of the Mountain* (`p0099`–`p0128`, pp. 91–120; multi-paragraph quoted inset tale)
- **Illustrations / ornaments:** single engraved frontispiece (`p0006-1.jpg`, 793×1000). No interior plates or woodcut ornaments; only printer’s rules (`---`). Cover uses full-colour title page (`p0007` → `images/cover.jpg`, 550×1000) because the marbled front cover has no title.

## Decisions
- Drive cache uploaded to per-book subfolder `1YJV1JvGMa_b9MmjfeZlH5mUfPQjklSKZ` (`5` parts, `34.6 MB`, recorded in `source.json`).
- `cover.jpg` taken from title page `p0007` (marbled cover `p0001` has no lettering); `p0006-1.jpg` cropped tightly to the engraved plate border (caption transcribed in `p0006.txt`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1. Fetch, scan check, Drive cache, crops | 2026-12-16 | — | 228 leaves (214 to transcribe) | PASS; 5 parts (34.6 MB) in Drive `1YJV1JvGMa_b9MmjfeZlH5mUfPQjklSKZ` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
