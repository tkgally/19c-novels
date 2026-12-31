# Deacon Bradbury (`deacon-bradbury-dix`)

## Status

- **Stage:** Stage 4 complete — **ready to publish**.
- **Preflight stamp:** `preflight PASS: deacon-bradbury-dix v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, accents 1, rare-forms 24, serial-commas 1, catchwords 1 — tools@b1d7f81b4 2026-12-31` (`epubcheck` 0/0/0, LibreOffice ODT ok).
- **Word count:** 60,404 words (approx., excl. markup) across 296 page files (`p0007`–`p0302`, 293 transcribed + 3 `[[blank]]` internal versos `p0008`, `p0012`, `p0014`).
- **`[[corr]]` count:** 0 (De Vinne Press printing spotless).
- **Source:** Internet Archive `deaconbradburyno00dixe` (Boston Public Library, 314 leaves in `_scandata.xml`, `_jp2.zip` 112.3 MB). Drive folder `11i3llI-k7mGTI2LJOYgmnlZ9LLhIqVGv` (9 parts).
- **Edition note:** Title page (`p0009`) prints `1901` (`NEW YORK / THE CENTURY CO. / 1901`); copyright page (`p0010`) prints `Copyright, 1900, by / The Century Co.` and `The De Vinne Press.` `book.json` records `year: 1901` with `edition_statement: "Copyright 1900; this printing dated 1901"`.
- **Duplicate check:** `check_duplicate.py` PASS across 401 published novels (0 matches ≥ 10.0%; highest: `nelly-armstrong-whitehead` at 0.03%, 17/65,553 shared 8-word sequences).

## Stage 4 verification notes (2026-12-31)

- **OCR fallback:** 94 leaves drafted via `ocr_fallback.py` (`p0013, p0016–p0034, p0041–p0059, p0145–p0149, p0151–p0184, p0195–p0199, p0203, p0205, p0245–p0249, p0251, p0260, p0280, p0283`); documented in `book.json` `notes_on_text`.
- **Blind judge & verify spot-checks (magnified crops):**
  - `p0010`: restored space in `D<sc>e</sc> V<sc>inne</sc>` (`THE DE VINNE PRESS.`).
  - `p0072`: reverted `<i>good!</i>` → `<i>good</i>!` (roman exclamation mark confirmed on crop).
  - `p0119`: confirmed printed `forebore` on magnified crop.
  - `p0164`: confirmed roman `grievous` on magnified crop.
  - `p0234`: confirmed italic `<i>your</i>` on magnified crop.
  - `p0008`, `p0012`, `p0014`: added `[[page ?]]` header above `[[blank]]`.
  - `p0015`: omitted drop-head title `[[center]] DEACON BRADBURY` above `# I`.
  - `p0015`, `p0107`, `p0119`, `p0286`: changed chapter openings from `<sc>` to full capitals (`THE`, `THE`, `BUT`, `“WELL?”`) matching scans and all other chapters.
  - `images/p0009-1.jpg` (294×306, greyscale): cropped The Century Co. printer’s device from `p0009` and visually verified.
- **`worddiff.py`:** `djvu=65794 ours=64141 flagged=4` — all 4 flagged items are front/back cover or library-bookplate/running-header OCR noise (`p0007`, `p0027`, `p0031`, `p0302`). Zero dropped lines or sentences.
- **Preflight `to look at` items (all benign):** `hyphen-joins 2` (`p0167` `con-|sciously` properly closed; `p0037` `fellow-townsmen` added to `keep_hyphens` matching `fellow-townspeople` on `p0125`), `accents 1` (`resume` verb vs. `résumé` noun on `p0236`), `rare-forms 24` (all intentional New England dialect forms), `serial-commas 1` (two-item phrase in summary), `catchwords 1` (`p0020→p0021` intentional dialogue echo `Lawyer Clark`).

## Leaf / page map

| Leaves | Printed pages | Content | Action |
|---|---|---|---|
| `p0000` | — | Delete (`addToAccessFormats="false"`) | Hidden / skip |
| `p0001` | — | Illustrated green/gold cloth front cover | Cropped to `images/cover.jpg` (669×1000, full colour) |
| `p0002` | — | Inside front cover / BPL bookplate | Skip |
| `p0003`–`p0006` | — | Blank endpapers / flyleaves | Skip |
| `p0007` | — | Half-title (`DEACON BRADBURY`) | Draft (`front`, `reading: false`) |
| `p0008` | — | Blank verso | Draft (`[[blank]]`) |
| `p0009` | — | Title page (`DEACON BRADBURY / A Novel / BY / EDWIN ASA DIX / ... / NEW YORK / THE CENTURY CO. / 1901`) | Draft (`titlepage`) |
| `p0010` | — | Copyright page (`Copyright, 1900, by The Century Co.`; `The De Vinne Press.`; ignore pencil shelfmark) | Draft |
| `p0011` | — | Contents (Chapters I–XVII) | Draft (`contents`) |
| `p0012` | — | Blank verso | Draft (`[[blank]]`) |
| `p0013` | — | Second half-title (`DEACON BRADBURY`) | Draft (`front`, `reading: false`) |
| `p0014` | — | Blank verso | Draft (`[[blank]]`) |
| `p0015`–`p0302` | 1–288 | Body text, Chapters I–XVII (continuous, zero gaps or duplicates) | Draft |
| `p0303`–`p0307` | — | Blank endpapers / flyleaves | Skip |
| `p0308` | — | Back cover | Skip |
| `p0309`–`p0313` | — | Delete / Color Card / White Card (`addToAccessFormats="false"`) | Hidden / skip |

- **Hidden leaves (`source.hidden_leaves`):** `[0, 309, 310, 311, 312, 313]` (strictly `_scandata.xml` `addToAccessFormats="false"`).
- **Exact leaf range to draft:** `p0007-p0302` (296 leaves, including 3 blank versos `p0008`, `p0012`, `p0014`).
- **Illustrations:** 0 text illustrations or plates; 1 cover image (`images/cover.jpg` from colour `p0001`). Title page (`p0009`) has The Century Co. printer’s device.

## Inspection notes (2026-12-31)

- Inspected all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`) and 12 full-size leaves (`p0001`, `p0007`, `p0009`, `p0010`, `p0011`, `p0013`, `p0015`, `p0036`, `p0141`, `p0223`, `p0286`, `p0302`).
- Scan quality is sharp, clean, and uniform (`1131×1800` across all 288 body leaves). No torn corners, clipped lines, blurred pages, or missing/duplicated page numbers.
- Final page `p0302` (p. 288) concludes cleanly: `“He’d gone up to Mattie’s.”`
- Typography notes for drafting: chapter openings use a drop initial followed by **full capitals** (`THE`, `IT`, `MISS JEWETT`, `I THINK`, `WELL?`); omit bottom-left printer’s signatures (`1`, `14`, etc.) and page folios; De Vinne Press prints spaced contractions (`did n’t`, `I ’d`, `he ’d`) which should be closed up to modern spacing.

## Chapter openings

| Ch. | Title | Printed p. | Leaf |
|---|---|---|---|
| I | The Letter of the Law | 1 | `p0015` |
| II | A Scar | 22 | `p0036` |
| III | Undercurrents | 42 | `p0056` |
| IV | Counter-currents | 51 | `p0065` |
| V | Forbidden Thoughts | 60 | `p0074` |
| VI | The Crash | 76 | `p0090` |
| VII | Results | 93 | `p0107` |
| VIII | Rebellion | 105 | `p0119` |
| IX | Argument | 127 | `p0141` |
| X | The Going Forth | 147 | `p0161` |
| XI | Afterward | 161 | `p0175` |
| XII | Strategy | 191 | `p0205` |
| XIII | A Fight | 209 | `p0223` |
| XIV | Heroes and a Heroine | 222 | `p0236` |
| XV | Coming to his Own | 233 | `p0247` |
| XVI | Revelations | 251 | `p0265` |
| XVII | To Know Thyself? | 272 | `p0286` |
