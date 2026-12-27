# The Involuntary Inconstant; or, The History of Miss Francfort: A Novel — Anonymous (1772)

IA: `bim_eighteenth-century_the-involuntary-inconsta_1772_1` (Vol. I, 219 leaves, offset 0 -> `p0000`–`p0218`) and `bim_eighteenth-century_the-involuntary-inconsta_1772_2` (Vol. II, 229 leaves, offset 1000 -> `p1000`–`p1228`); contributor: Internet Archive (British Museum microfilm, 448 leaves total).
Eligibility: re-checked 2026-12-27 (queue entry verified: 1772 English anonymous two-volume epistolary novel, “By the Editor of The Fatal Compliance”, London: Printed for T. Jones and B. Jones; complete crisp scans of both volumes; no free digital reading edition and no post-1914 non-POD print edition).

## Status
Stage reached: Stage 2 complete (443/443 direct Pro drafts, 0 recitation blocks, normalized) | Next step: Stage 3 Flash (`gemini-3.8-flash-tiered`) second-pass verification (18 batches, 443 leaves).

## Page map
- **Volume I (`p0000`–`p0218`, 219 leaves):**
  - `p0000` half-title (“THE / INVOLUNTARY INCONSTANT; / OR, THE HISTORY OF / Miss FRANCFORT.”, manuscript shelfmark `012611.g.16` omitted)
  - `p0001` blank verso (British Museum stamp)
  - `p0002` title page (Vol. I, “LONDON: Printed for T. JONES, at his Circulating Library in the Strand, opposite Hungerford-Street. And B. JONES, at his Circulating Library, in Oxford-street, the Corner of Berwick-street. M DCC LXXII.”)
  - `p0003` blank verso (British Museum stamp)
  - `p0004`–`p0174` body pp. [1]–171 (Letter I through Letter XXXII p. 171; continuous pagination, `leaf = folio + 3`)
  - `p0175`–`p0176` **excluded**: microfilm duplicate retake of printed pp. 170–171 (already cleanly scanned on `p0173`–`p0174`; waived in `book.json`)
  - `p0177`–`p0213` body pp. 172–208 (continuing Letter XXXII on p. 172 through Letter XXXIX ending on p. 208 “END OF THE FIRST VOLUME.”; continuous pagination, `leaf = folio + 5`)
  - `p0214`–`p0216` publisher’s advertisements (“BOOKS printed for T. JONES.”, 3 unnumbered pages; `reading: false`)
  - `p0217`–`p0218` blank back endpapers (excluded from drafting)
- **Volume II (`p1000`–`p1228`, 229 leaves):**
  - `p1000` half-title (Vol. II, `reading: false`)
  - `p1001` blank verso (British Museum stamp)
  - `p1002` title page (Vol. II, `reading: false`)
  - `p1003` blank verso (British Museum stamp)
  - `p1004`–`p1225` body pp. [1]–222 (Letter I through Letter XLVIII ending on p. 222 “F I N I S.”; continuous pagination, `leaf = 1000 + folio + 3`)
  - `p1226`–`p1227` publisher’s advertisements (“BOOKS printed for T. JONES.”, 2 unnumbered pages; `reading: false`)
  - `p1228` blank back flyleaf (excluded from drafting)

Scan check: all 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`), pure-PIL pixel-extent scan across all 448 leaves (0 size/torn-corner/blackout defects), and 20 full-size leaves across both volumes (`p0000`–`p0005`, `p0121`, `p0171`, `p0173`–`p0177`, `p0195`, `p0213`–`p0214`, `p1002`, `p1004`, `p1048`, `p1107`, `p1116`, `p1119`, `p1225`–`p1227`) checked 2026-12-27. Problems: only the 2-leaf microfilm duplicate retake of Vol. I pp. 170–171 (`p0175`–`p0176`), which is excluded and waived; horizontal crease/staining on `p1107`, `p1116`, `p1119` and moderate show-through on `p0171`, `p0195`, `p1048` are all 100% legible at full size. No illustrations or decorative ornaments require cropping; Vol. I title page (`p0002`) used for `images/cover.jpg` (recommended carousel `--kind title`).

## Decisions
- Combined Vol. I (39 letters, pp. [1]–208) and Vol. II (48 letters, pp. [1]–222) into a single digital edition with `parts` (`Volume I` before `p0004`, `Volume II` before `p1004`), keeping each volume’s own letter numbering underneath.
- Letter openings feature a 2-line drop initial followed by full capitals (`BELIEVE`, `SHE`, `THERE`), transcribed in full capitals rather than small capitals per `notes/lessons.md`.
- Drop-head titles (`THE INVOLUNTARY INCONSTANT; OR, THE HISTORY OF Miss FRANCFORT.`) above Letter I on `p0004` and `p1004`, running titles, bottom-right catchwords, printer’s signatures (`Vol. I. B`, `I 2`, etc.), manuscript shelfmarks, and British Museum stamps are omitted.
- Microfilm duplicate retake leaves `p0175`–`p0176` (Vol. I pp. 170–171) are omitted from `pages/` and waived in `book.json` rather than listed in `hidden_leaves` so IA viewer leaf numbering stays exact.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-27 | Gemini Pro (`gemini-4-neon-high`) | 443 (`p0000`–`p0174`, `p0177`–`p0216`, `p1000`–`p1227`) | 443/443 direct Pro drafts across 18 batches; 0 recitation blocks, 0 `ocr_fallback.py`; `normalize.py` changed 175 files |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
