# A Daughter of St. Peter’s — Janet C. Conger (1889)

IA: `daughterofstpete00cong` (Fisher - University of Toronto; 210 leaves, 500 ppi).
Eligibility: re-checked 2026-12-13 via `ia.py meta daughterofstpete00cong` and `data/queue.json`: original English novel published in 1889 (Montreal: John Lovell & Son, 1 vol.; also issued in New York by J. W. Lovell in 1889); complete 500 ppi scan with `_jp2.zip` (120.5 MB), `_djvu.txt`, and `_scandata.xml`; no free digital reading edition elsewhere; no post-1914 print edition (only 1889 editions and a 1981 CIHM microform record); published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 2 complete (200/200 Pro drafts checked & normalized; Stage 3 Flash verify batches prepared) | Next step: Stage 3 Gemini Flash second pass (`batch-01.md`–`batch-08.md`)

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (dark green cloth with gilt title `A DAUGHTER OF ST. PETER’S.` and blind-stamped double-rule frame) → `images/cover.jpg` (634×1000)
- `p0002`: front pastedown (University of Toronto Library bookplate)
- `p0003`: front decorative endpaper
- `p0004`: blank front flyleaf
- `p0005`: title page (`A Daughter of St. Peter’s.`, engraved vignette of St. Peter’s Basilica and Piazza San Pietro → `images/p0005-1.jpg` 1000×900, `BY JANET C. CONGER.`, `MONTREAL. / JOHN LOVELL & SON, PRINTERS. / 23 AND 25 ST. NICHOLAS ST.`)
- `p0006`: title verso (Canadian copyright notice, 1889, Ottawa)
- `p0007`: Dedication (`TO THE PEOPLE OF THE DOMINION…`; author’s handwritten presentation inscription at top right excluded from transcription)
- `p0008`: blank verso of Dedication
- `p0009`: Preface (`PREFACE.`, signed `WINDSOR HOTEL, MONTREAL, Sept. 3rd, 1889.`)
- `p0010`: blank verso of Preface
- `p0011`–`p0204`: body text, pp. [3]–196 (`printed_page = leaf - 8`, 194 leaves, 30 chapters, `THE END.` on `p0204` / p. 196):
  - Ch. I `p0011` (p. [3]) · Ch. II `p0020` (p. 12) · Ch. III `p0025` (p. 17) · Ch. IV `p0034` (p. 26) · Ch. V `p0044` (p. 36)
  - Ch. VI `p0050` (p. 42) · Ch. VII `p0056` (p. 48) · Ch. VIII `p0064` (p. 56) · Ch. IX `p0072` (p. 64) · Ch. X `p0078` (p. 70)
  - Ch. XI `p0081` (p. 73) · Ch. XII `p0085` (p. 77) · Ch. XIII `p0092` (p. 84) · Ch. XIV `p0097` (p. 89) · Ch. XV `p0101` (p. 93)
  - Ch. XVI `p0107` (p. 99) · Ch. XVII `p0115` (p. 107) · Ch. XVIII `p0118` (p. 110) · Ch. XIX `p0127` (p. 119) · Ch. XX `p0131` (p. 123)
  - Ch. XXI `p0135` (p. 127) · Ch. XXII `p0143` (p. 135) · Ch. XXIII `p0151` (p. 143) · Ch. XXIV `p0156` (p. 148) · Ch. XXV `p0167` (p. 159)
  - Ch. XXVI `p0169` (p. 161) · Ch. XXVII `p0173` (p. 165) · Ch. XXVIII `p0187` (p. 179) · Ch. XXIX `p0189` (p. 181) · Ch. XXX `p0199` (p. 191)
- `p0205`: blank rear flyleaf
- `p0206`–`p0207`: rear decorative endpapers
- `p0208`: back cover
- `p0209`: colour card (`hidden_leaves`)

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`), automated pixel-extent & row-intensity corner/height scans across all 194 body leaves (`p0011`–`p0204`), `scandata.xml` pagination check (0 mismatches from p. 4 to p. 196), and 19 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0009`, `p0011`, `p0012`, `p0018`, `p0045`, `p0048`, `p0056`, `p0060`, `p0083`, `p0100`, `p0120`, `p0121`, `p0165`, `p0166`, `p0181`, `p0203`, `p0204`) checked 2026-12-13; problems: none (crisp 500 ppi scan, continuous pagination pp. [3]–196, zero missing/duplicated/torn/obscured leaves).

## Decisions
- Title on the Montreal title page (`p0005`) and front cover (`p0001`) is *A Daughter of St. Peter’s* (without the “: A Novel” subtitle found in catalogue records for the New York J. W. Lovell issue).
- `images/cover.jpg` cropped from the full-size colour front cover (`p0001`, gilt title clearly legible); title-page wood engraving of St. Peter’s Basilica cropped to `images/p0005-1.jpg` (`--gray --max 1000`). Both crops visually verified with `view_file`.
- Handwritten presentation inscription at top right of `p0007` (Dedication) is excluded from transcription.
- Notable typography/structure features for drafting and verification:
  - Drop-head title `A DAUGHTER OF ST. PETER’S.` above `CHAPTER I.` on `p0011` (omit drop-head title; begin `# Chapter I.`).
  - Compositor frequently sets em-dashes as two adjacent hyphens/en-dashes (`--`) alongside solid em-dashes (`—`); normalize to `—`.
  - Footnotes present (e.g. `p0048` `*`, `p0056` footnote/block quote, `p0018` verse quote); check all footnote pages carefully.
  - Embedded verse extracts (e.g. `p0018`, `p0045`, `p0060`, `p0100`, `p0165`, `p0181`), embedded letters (`p0083`, `p0120`), and display newspaper headlines in varied fonts (`p0121`).
  - Watch for original printer’s errors and inconsistent proper-name spellings (e.g. `plusn` for `plush` on `p0181`; `Gratiani` on `p0203` vs `Grantini` on `p0204`—keep intentional/authorial name variants unless an unmistakable printer’s typo).
- Drive cache uploaded to subfolder `daughter-of-st-peters-conger` (`1WJowt2hWH1hUkyUyrJn2PNE3ezl1RD9Z`), 7 parts (52.1 MB).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, check, cache, crops, batch prep) | 2026-12-13 | main (`st-peters`) | p0000–p0209 (210 leaves; transcribe p0005–p0204) | 200 transcription leaves -> 8 draft batches (`batch-01.md`–`batch-08.md`, 25 leaves each) |
| Stage 2 (draft, check, normalize) | 2026-12-13 | Gemini Pro (`pro`) | p0005–p0204 (200 leaves) | 200/200 complete, 0 missing, 0 recitation blocks; `normalize.py` updated 65 files; 0 folio/illegible issues; 8 Flash verify batches prepared |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
