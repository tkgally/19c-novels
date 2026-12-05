# The Constant Lovers — John Littleton Costeker (1731)

IA: `bim_eighteenth-century_the-constant-lovers-bei_costeker-john-littleton_1731` (Internet Archive / British Library microfilm; 257 leaves).
Drive cache: folder `constant-lovers-costeker` (`1ZU1K55LnVCGuzrNiZi5f9zuejA8-mDL8`), 9 parts (66.7 MB).
Eligibility: re-checked 2026-12-05 — 1731 English novel, complete 800 ppi scan with `_jp2.zip`, no free digital reading edition, no post-1914 non-POD print edition.

## Status
Stage reached: Stage 5 complete — READY TO PUBLISH (`preflight PASS`, `epubcheck: 0/0/0`, `odt: OK`, blind audit 29/30 recall, 0 real errors, 0 fixed) | Next step: `tools/publish.py constant-lovers-costeker`, `carousel.py add`, `notes/metrics.md`, commit, push, deploy.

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
- Twelve unmistakable printer’s errors verified on scans and marked `[[corr printed|corrected]]`: `p0049` (`may.|may`), `p0063` (`Iooked|looked`), `p0078` (`condemnning|condemning`), `p0094` (`yon|you`), `p0097` (`my|in my`, restoring `in` printed as catchword on `p0096`), `p0098` (`live,|live.`), `p0106` (`Sylvia|Sylvia.`), `p0108` (`Sequel,|Sequel.`), `p0134` (`opprtunity|opportunity`), `p0179` (`hs|his`), `p0198` (`Sylvia.|Sylvia`), `p0251` (`Bracehus|Bracchus`).
- Magnified crops verified `Clôthes` (`p0026`) is a genuinely cast circumflex sort (kept as printed) and `To SYLVIA.` (`p0230`) uses the standard 1731 italic swash `Y` (fixed misread `STLVIA.` -> `SYLVIA.`). Kept catchword `you` removed at end of `p0015`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-05 | Gemini Pro | 234/256 | 11 batches (`batch-01`–`batch-11`); 22 pages hit recitation filter/fast-bail (`p0142`–`p0149`, `p0179`, `p0181`, `p0214`–`p0225`) |
| Draft (fallback) | 2026-12-05 | Tesseract + Gemini Pro | 22/256 | `p0142`–`p0149`, `p0179`, `p0181`, `p0214`–`p0225`; fixed 14 initial skipped `.corr` find-string typos -> 0 skipped patches; `normalize.py` changed 67 files; `256/256 complete` |
| Verify | 2026-12-05 | Gemini Flash | 256/256 | 11 batches; 20 corrections applied, 0 skipped; 14 spots on 12 pages queued for blind judge; 4 unjudged inline markup edits + `p0032` `myself` verified on scans (all 5 confirmed) |
| Blind judge | 2026-12-05 | Gemini Pro | 12 (14 spots) | 11 verified / 3 draft, all high-confidence; key spots (`p0022`, `p0078`, `p0098`, `p0130`, `p0194`, `p0221`, `p0237`) verified on scans |
| Stage 4 checks | 2026-12-05 | Main worker | 256/256 | `f↔s` + 60-book corpus OOV sweep, `worddiff.py` (0 dropped lines/words), magnified crop checks, 12 `[[corr]]` marked, HTML preview inspected |
| Blind audit | 2026-12-05 | Gemini Pro | 6 (`p0058`, `p0066`, `p0136`, `p0147`, `p0168`, `p0179`) | 29/30 planted errors caught (97%: capital 1/1, dropped word 6/6, letter 6/6, modernized 5/5, punctuation 5/6, real word 6/6; 5/5 on both fallback pages `p0147` & `p0179`), 0 candidates, 0 real errors, 0 fixed |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-05 | `preflight PASS: constant-lovers-costeker v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, joins 1, verse-joins 2, accents 2, rare-forms 12, serial-commas 1, catchwords 1 — tools@af4e21a3 2026-12-05` | 6 pp (2 fallback), 29/30 recall (97%), 0 real errors, 0 fixed | First publication; 1731 London first edition (T. Green), 3 woodcut headpieces, 12 `[[corr]]` printer’s errors |
