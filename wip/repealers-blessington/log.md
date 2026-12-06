# The Repealers — Marguerite, Countess of Blessington (1833)

IA: `repealersnovel00bles` (The Library of Congress; 422 leaves; first American edition by Carey, Lea, & Blanchard, Philadelphia, 1833, binding Volume I and Volume II together in one physical volume).
Eligibility: re-checked 2026-12-06 (and 2026-12-05 in queue): Rule 1: complete 300 ppi `_jp2.zip` scan of both volumes with zero missing, duplicated, clipped, or illegible text leaves; Rule 2: original English novel published 1833 (`1700 <= year <= 1913`); Rule 3: no free digital reading edition elsewhere; Rule 4: no post-1914 non-POD print edition; Rule 5: published before 1914 (author 1789–1849).

## Status
Stage reached: Stage 1 complete (fetched, inspected, cached to Google Drive, cover cropped, initial `book.json`/`log.md` written, draft batches prepared) | Next step: Draft transcription (`Model: "pro"`).

## Page map
- `p0000` colour card (`hidden_leaves`)
- `p0001` plain dark buckram front cover (no readable title)
- `p0002` front pastedown (Library of Congress stamp)
- `p0003`–`p0004` blank front flyleaf (recto/verso)
- `p0005` Volume I title page (p. [1]; used for `images/cover.jpg`)
- `p0006` Volume I title page verso (p. [2]; blank except LC pencil call number and Supreme Council exchange stamp)
- `p0007`–`p0207` Volume I text, pp. [3]–203 (201 leaves; Chapters I–XXXVI; drop-head `THE REPEALERS.` above `CHAPTER I.` on `p0007`; ends `END OF VOL. I.` on `p0207`)
- `p0208` Volume I final verso (blank except faint pencil scribble)
- `p0209` Volume II title page (p. [1]; `kind: "front"`, `reading: false`)
- `p0210` Volume II title page verso (p. [2]; blank)
- `p0211`–`p0415` Volume II text, pp. [3]–207 (205 leaves; Chapters I–XXXI; drop-head `THE REPEALERS.` above `CHAPTER I.` on `p0211`; ends `THE END.` on `p0415`)
- `p0416` Volume II final verso (blank)
- `p0417`–`p0418` blank back flyleaf (Bookkeeper deacidification sticker on `p0418`)
- `p0419` back pastedown (blank)
- `p0420` plain back cover (LC barcode)
- `p0421` colour card (`hidden_leaves`)

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`) and 16 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0008`, `p0067`, `p0140`, `p0207`, `p0208`, `p0209`, `p0210`, `p0211`, `p0212`, `p0300`, `p0369`, `p0415`) visually checked 2026-12-06; problems: none. Continuous printed pagination confirmed across Vol. I (pp. [3]–203; note `scandata.xml` mislabelled the blank verso `p0208` and Vol. II title leaf `p0209`–`p0210` as 204–206, and back flyleaves as 208–211, whereas the actual printed pages run [1]–203 and [1]–207). No illustrations, ornaments, or publisher's advertisements.

## Decisions
- `images/cover.jpg`: cropped from Volume I title page (`p0005`, box `0.01,0.02,0.98,0.99`, 530×1000 px, JPEG quality 75) because the front cover (`p0001`) is an untitled library buckram rebinding. Visually verified with `view_file`.
- Multi-volume single scan: transcribed contiguous range `p0005-p0415` (411 leaves, including blank versos `p0006`, `p0208`, `p0210`). Presented as `Volume I` (`parts` before `p0007`) and `Volume II` (`parts` before `p0211`); Volume II title page (`p0209`–`p0210`) kept in JSON only (`kind: "front"`, `reading: false`).
- Typography notes for drafters:
  - Rich Irish dialect throughout (`dhrop`, `bhetter`, `aisy`, `Easther`, `shebean-house`, `forenent`, `unaisy`, `harken`, `raison`, `deceaving`, `dhrives`, `tould`, `manes`, `desarving`, `is’nt`, `dacent`, `ating`, `dhrinking`, `drames`, `Repalers`, `creathures`, etc.) and occasional French phrases in italics — keep exact spelling and apostrophe placement as printed.
  - Chapter openings set first word (or first title + name, e.g. `L<sc>ady</sc> O<sc>riel</sc>`) in genuine small capitals (`O<sc>ch</sc>!`, `W<sc>ell</sc>,`, `T<sc>he</sc>`).
  - Almost every chapter opens with a verse or prose epigraph with flush-right attribution; omit the drop-head `THE REPEALERS.` above `CHAPTER I.` on `p0007` and `p0211` and omit printer's signatures (`VOL. I. 14*`, `14*`, `VOL. II. 10`, etc.) at the foot of pages.
  - Footnotes marked `*` and `†` appear on several pages (e.g. `p0008`, `p0009`, `p0022`, `p0039`, `p0106`, `p0174`, `p0218`, `p0369`).
  - Library perforation (`LIBRARY SUPREME COUNCIL 33° WASHINGTON`) overlaps `1833.` on `p0005` (`1833.` is clearly legible); pencil notes on `p0005`, `p0006`, `p0007`, `p0208`, `p0209` are omitted.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch & cache | 2026-12-06 | — | 422 leaves | Cached in Drive subfolder `repealers-blessington` (`167Mc7bWavo0k1cwaVZTEX6iKVPxGwodA`, 13 parts, 94.9 MB) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
