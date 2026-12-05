# The Constant Lovers — John Littleton Costeker (1731)

IA: `bim_eighteenth-century_the-constant-lovers-bei_costeker-john-littleton_1731` (Internet Archive / British Library microfilm; 257 leaves).
Drive cache: folder `constant-lovers-costeker` (`1ZU1K55LnVCGuzrNiZi5f9zuejA8-mDL8`), 9 parts (66.7 MB).
Eligibility: re-checked 2026-12-05 — 1731 English novel, complete 800 ppi scan with `_jp2.zip`, no free digital reading edition, no post-1914 non-POD print edition.

## Status
Stage reached: Stage 2 complete (256/256 drafts normalized: 234 Pro direct + 22 Tesseract+Pro fallback, 0 skipped; 11 Stage 3 verify batches prepared) | Next step: Stage 3 Gemini Flash second-pass proofreading (`verify/batches/batch-01.md`–`batch-11.md`).

## Page map
- `p0000` title page (*THE CONSTANT LOVERS: Being an Entertaining HISTORY OF THE Amours and Adventures OF SOLENUS and PERRIGONIA, ALEXIS and SYLVIA*, London: Printed for T. Green, M.DCC.XXXI.)
- `p0001` blank verso (British Museum circular stamp only — omit stamp, transcribe `[[blank]]`)
- `p0002`–`p0005` Dedication (*To Her Royal Highness The Princess Amelia*, signed *John Littleton Costeker.*; 4 unnumbered pages; decorative woodcut headpiece `p0002-1.jpg` and framed initial `P` on `p0002`; signature `a` on `p0002`; running head `DEDICATION.` on `p0003`–`p0005`)
- `p0006` blank verso
- `p0007` publisher’s advertisement (*BOOKS printed for T. GREEN, at Charing-Cross.*, 6 numbered titles; unnumbered recto)
- `p0008` half-title for Story 1 (*THE AMOURS AND ADVENTURES OF Solenus and Perrigonia.*, p. [1], signature `B`, typographic fleuron bands)
- `p0009` blank verso (p. [2])
- `p0010`–`p0101` *The Amours and Adventures of Solenus and Perrigonia*, printed pp. (3)–94 (continuous pagination `leaf_num - 7`; decorative woodcut headpiece `p0010-1.jpg` and framed initial `T` on `p0010`, signature `B 2`; ends p. 94 / `p0101` with 5-line verse *An After-Thought.*)
- `p0102` half-title for Story 2 (*THE AMOURS AND ADVENTURES OF Alexis and Sylvia.*, p. [95])
- `p0103` blank verso (p. [96])
- `p0104`–`p0255` *The Amours and Adventures of Alexis and Sylvia*, printed pp. (97)–248 (continuous pagination `leaf_num - 7`; decorative woodcut headpiece `p0104-1.jpg` and framed initial `I` on `p0104`, signature `H`; ends p. 248 / `p0255` with `F I N I S.` — omit British Museum acquisition date stamp `6 MA 50` printed above `FINIS.`)
- `p0256` blank trailing rear flyleaf (excluded from transcription range)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`) and 25 full-size leaves (`p0000`–`p0010`, `p0025`, `p0050`, `p0075`, `p0101`–`p0104`, `p0116`, `p0150`, `p0183`, `p0201`, `p0245`, `p0255`–`p0256`) checked 2026-12-05; hidden leaves in `scandata.xml`: none (`[]`); problems: none (printed pagination runs continuously pp. [1]–248 ending with `FINIS.`, zero missing, duplicated, clipped, blurred, or illegible pages).

## Decisions
- Cover image (`images/cover.jpg`, 562×1000, 92 KB): cropped from full-res `p0000.jpg` (1731 title page, `--gray --max 1000`).
- Decorative woodcut headpieces cropped (`--gray --max 600`) and listed in `book.json` `ornaments`:
  - `images/p0002-1.jpg` (600×201, 35 KB) — floral baskets/urns and birds headpiece opening Dedication.
  - `images/p0010-1.jpg` (600×248, 37 KB) — hilltop castle, town, mansion, and sun headpiece opening *Solenus and Perrigonia*.
  - `images/p0104-1.jpg` (600×215, 29 KB) — coastal landscape with tower, sailboat, angler, and rising sun headpiece opening *Alexis and Sylvia*.
- Typographic fleuron bands on `p0008` half-title are treated as printer’s rules rather than separate image crops; `p0008`–`p0009` and `p0102`–`p0103` half-titles and `p0007` publisher’s advertisement are transcribed in full and marked `"reading": false` (JSON only).
- Transcribed range: `p0000`–`p0255` (256 leaves; trailing blank rear flyleaf `p0256` omitted).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-05 | Gemini Pro | 234/256 | 11 batches (`batch-01`–`batch-11`); 22 pages hit recitation filter/fast-bail (`p0142`–`p0149`, `p0179`, `p0181`, `p0214`–`p0225`) |
| Draft (fallback) | 2026-12-05 | Tesseract + Gemini Pro | 22/256 | `p0142`–`p0149`, `p0179`, `p0181`, `p0214`–`p0225`; fixed 14 initial skipped `.corr` find-string typos -> 0 skipped patches; `normalize.py` changed 67 files; `256/256 complete` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
