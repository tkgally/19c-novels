# The Generous Guardian: Or, The History of Horatio Saville, Esq., and Miss Louisa C**** — Anonymous (1767)

IA: `bim_eighteenth-century_the-generous-guardianbo_1767_1` (Vol. I, 262 leaves, 800 ppi) + `bim_eighteenth-century_the-generous-guardianbo_1767_2` (Vol. II, 206 leaves, 800 ppi) = 468 leaves total (Internet Archive / Eighteenth Century Collections microfilm).
Eligibility: re-checked 2026-12-08 (`data/queue.json`): original English novel published in 1767 (London: Printed for T. Vernor and J. Chater, at their Circulating Library, on Ludgate-Hill; 2 vols., first ed.); complete readable 800 ppi `_jp2.zip` scans for both volumes; not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Celebration of Women Writers, or Online Books Page; no post-1914 non-POD print edition; published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 2 complete (468/468 leaves drafted: 444 direct Pro + 24 `ocr_fallback.py` Pro on `p1039`–`p1062` with 0 skipped patches; normalized; 19 Flash verify batches prepared) | Next step: Stage 3 Gemini Flash second-pass verification (`verify/batches/batch-01.md`–`batch-19.md`).

## Page map
- **Volume I (`p0000`–`p0261`, 262 leaves):**
  - `p0000` Title page (`VOLUME THE FIRST.`, `MDCCLXVII.`, `MISS LOUISA C****` — 4 asterisks)
  - `p0001` Blank verso (oval library stamp + pencil note omitted)
  - `p0002`–`p0004` `THE PREFACE.` (3 unnumbered pages; signatures `A 2`, `A 3`)
  - `p0005` Blank verso
  - `p0006`–`p0011` `THE CONTENTS OF THE FIRST VOLUME.` (6 unnumbered pages; Chap. I p. 1 – Chap. XXIII p. 229)
  - `p0012` Chap. I opening (unnumbered p. `[1]`, sig. `VOL. I. B`): woodcut printer’s-flower headpiece (`p0012-1.jpg`), drop-head title `THE GENEROUS GUARDIAN: OR, THE HISTORY OF H. SAVILLE, Esq; and Miss C——.` (omitted), factotum drop initial `I` + `N`
  - `p0013`–`p0261` Printed pp. `2`–`250` (`printed_page = leaf_num - 11`), Chapters I–XXIII, ending `p0261` p. `250` `End of the First Volume.`
- **Volume II (`p1000`–`p1205`, 206 leaves):**
  - `p1000` Title page (`VOLUME THE SECOND.`, `MDCCLXVII.`, JSON only)
  - `p1001` Blank verso (JSON only)
  - `p1002`–`p1005` `CONTENTS of VOL. II.` (4 unnumbered pages; Chap. I p. 1 – Chap. XXIX p. 193, Conclusion p. 196; JSON only)
  - `p1006` Chap. I opening (unnumbered p. `[1]`, sig. `VOL. II. B`, catchword `think`): woodcut printer’s-flower headpiece (`p1006-1.jpg`), drop-head title `THE HISTORY OF HORATIO and LOUISA.` (omitted), factotum drop initial `C` + `ONTRARY`
  - `p1007`–`p1205` Printed pp. `4`–`202` (`printed_page = leaf_num - 1003`, 100% continuous word-for-word from `p1006` catchword `think` → `p1007` `think abruptly to our subject.`; printer misnumbered `B1v` as `4` instead of `2`), Chapters I–XXIX + unheaded Conclusion (`p1199`, p. `196`, drop cap `A Few`), ending `p1205` p. `202` `F I N I S.`

Scan check: all 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`), interior text-height / pixel-extent scan (0 short/torn/dark anomalies), perceptual-hash near-duplicate frame detector (0 duplicate frames in either volume), full-volume folio continuity OCR check, and 20 full-size leaves (`p0000`, `p0002`, `p0006`, `p0012`, `p0013`, `p0041`, `p0148`, `p0149`, `p0261`, `p1000`, `p1002`, `p1006`, `p1007`, `p1008`, `p1014`, `p1058`, `p1106`, `p1198`, `p1199`, `p1205`) checked 2026-12-08; problems: none (Vol. II `B1v` printer misnumbering `4` for `2` verified continuous on scan).

## Decisions
- Combined both volumes into a single digital edition (`Volume I` before `p0012`, `Volume II` before `p1006`); Vol. I title page opens the reading editions, while Vol. II title page (`p1000`–`p1001`) and both printed Tables of Contents (`p0006`–`p0011`, `p1002`–`p1005`) are preserved in JSON only.
- Title page prints four asterisks (`MISS LOUISA C****`) in both Vol. I and Vol. II.
- Cropped `images/cover.jpg` from full-res Vol. I title page (`p0000`) and decorative printer’s-flower headpieces `images/p0012-1.jpg` and `images/p1006-1.jpg` (`ornaments` in `book.json`). Factotum drop-cap frames (`IN` on `p0012`, `CONTRARY` on `p1006`) are standard text drop caps, not images.
- Vol. I uses single quotation marks (`‘ … ’`) with left-margin running opening quotes; Vol. II uses double quotation marks (`“ … ”`) with left-margin running opening quotes. Both preserve their printed mark style while removing left-margin continuation repeats.
- Stage 2 items flagged for Stage 3/4 scan check: `p0119` (`〓` ink smudge/obliteration), `p0124`→`p0125` (`took` / `hint` possible dropped `the`), `p1137`→`p1138` (`performance.` kept catchword or doubled word).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, inspect, Drive cache, crops, batch prep) | 2026-12-08 | — | 468 (`0-261,1000-1205`) | 100% scan PASS; 13/13 parts uploaded to Drive folder `1EZeMm5lop1Qs4kgUf_VyWrNaPHEbaw0A`; 19 draft batches prepared |
| Stage 2 (draft + OCR fallback + normalize) | 2026-12-08 | Gemini Pro | 468 (444 direct + 24 `ocr_fallback.py` on `p1039`–`p1062`) | 0 skipped fallback patches (after fixing 2 tiny `.raw.txt` find mismatches on `p1048`/`p1060`); `check-draft` 468/468 complete; `normalize.py` updated 95 files; 0 bad folios, 0 `ſ`, 0 running heads; 19 Flash verify batches prepared |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
