# The Successors of Mary the First — Elizabeth Stuart Phelps (1901)

IA: `successorsofmary00phel` (Boston Public Library; 312 leaves).
Drive cache: folder `1PxYermTMz8qhdKc_989EkqBPgexnR21L` (`the-successors-of-mary-the-first-phelps`), 7 zip parts uploaded (48.6 MB).
Eligibility: re-checked 2027-01-01 (per `data/queue.json`): English domestic novel by Elizabeth Stuart Phelps (Boston and New York: Houghton, Mifflin and Company, The Riverside Press, Cambridge, 1901). Complete 360 ppi BPL scan with `_jp2.zip` (312 leaves). `check_duplicate.py` PASS 0.02% max vs `henderson-young`. No free digital reading edition; no non-POD post-1914 print edition.

## Status
Stage: Stage 4 complete (ready to publish) | Next step: `tools/publish.py the-successors-of-mary-the-first-phelps`

## Page map
- `p0000`: Color card (`hidden_leaves`, IA `addToAccessFormats="false"`)
- `p0001`–`p0002`: Paper dust jacket front and blank verso
- `p0003`: Green cloth front cover with gold gilt lettering (used for `images/cover.jpg`)
- `p0004`–`p0009`: Endpaper, Archive Collection bookplate, blank, IA digitization stamp, blanks
- `p0010`–`p0011`: List of works by Elizabeth Stuart Phelps, blank verso
- `p0012`: Frontispiece plate by Arthur I. Keller — “SHE KISSED MARY ON HER LOVING, LOYAL LIPS (page 37)” (`images/p0012-1.jpg`)
- `p0013`–`p0014`: Tissue guard (`hidden_leaves`, IA `addToAccessFormats="false"`)
- `p0015`: Title page (*The Successors of Mary the First*, by Elizabeth Stuart Phelps, Boston and New York: Houghton, Mifflin and Company, The Riverside Press, Cambridge, 1901)
- `p0016`: Copyright page (1900 and 1901 by The Curtis Publishing Company; 1901 by Elizabeth Stuart Phelps Ward)
- `p0017`–`p0018`: Note (signed Elizabeth Stuart Phelps Ward)
- `p0019`: Contents (Chapters I–XIV, pp. 1–253)
- `p0020`: blank verso
- `p0021`: List of Illustrations (Drawn by Arthur I. Keller; 7 plates: Frontispiece, pp. 84, 110, 128, 176, 222, 240)
- `p0022`: blank verso
- `p0023`–`p0301`: Body text, Chapters I–XIV, printed pp. 1–267, with 6 inserted landscape illustration plates (each followed by a blank verso):
  - `p0107` (facing p. 84, blank verso `p0108`): “SHE GAVE ONE LOOK AND FLED THE PLACE” (`images/p0107-1.jpg`, rotated 270° CCW)
  - `p0135` (facing p. 110, blank verso `p0136`): “HELLO, POPPER! ... I NEVER SAW YOU AND MOMMER FIGHT BEFORE!” (`images/p0135-1.jpg`, rotated 270° CCW)
  - `p0155` (facing p. 128, blank verso `p0156`): “JOVE! WHAT A PRETTY LUNATIC!” (`images/p0155-1.jpg`, rotated 270° CCW)
  - `p0205` (facing p. 176, blank verso `p0206`): “THE ASTOUNDED FAMILY COLLECTED THEIR LETTERS AND COUNTED THEM” (`images/p0205-1.jpg`, rotated 270° CCW)
  - `p0253` (facing p. 222, blank verso `p0254`): “BOTH OF ’EM CAME IN TOGETHER” (`images/p0253-1.jpg`, rotated 270° CCW)
  - `p0273` (facing p. 240, blank verso `p0274`): “MOMMER, THIS IS OUR NEW HOUSEKEEPER” (`images/p0273-1.jpg`, rotated 270° CCW)
- `p0302`: Riverside Press colophon (Electrotyped and printed by H. O. Houghton & Co., Cambridge, Mass., U.S.A.)
- `p0303`–`p0309`: Blank endleaves and back pastedown barcode (`p0306`)
- `p0310`: Back dust jacket (publisher ad for *Elizabeth Stuart Phelps Ward* works)
- `p0311`: Color card (`hidden_leaves`, IA `addToAccessFormats="false"`)

`hidden_leaves`: `[0, 13, 14, 311]` (strictly IA `_scandata.xml` `addToAccessFormats="false"`).
Scan check: All 8 contact sheets (`sheet-01.jpg` through `sheet-08.jpg`) and full-size sample leaves (`p0012`, `p0015`, `p0016`, `p0019`, `p0021`, `p0023`, `p0107`, `p0108`, `p0135`, `p0155`, `p0205`, `p0253`, `p0273`, `p0301`, `p0302`, `p0303`) inspected 2027-01-01. Leaf dimensions uniform (`h=1800`, `w=[1053..1200]`, zero outliers). Continuous printed pagination 1–267; the 6 `scandata.xml` page-number resets (after pp. 84, 110, 128, 176, 222, 240) correspond exactly to the 6 inserted illustration plates and their blank versos listed in the List of Illustrations. No missing, duplicated, clipped, or torn pages.

## Decisions
- Cover image: green cloth binding with gold gilt lettering and tea-set silhouette (`p0003`, `images/cover.jpg`, 632×1000).
- All 7 Arthur I. Keller illustrations cropped from full-size colour JP2 leaves to `images/pNNNN-1.jpg` (longest side 1000 px, JPEG q75); the 6 landscape inserted plates rotated 270° CCW (90° CW) upright. Captions excluded from the image crops and will be transcribed on the page files.
- Drafting range: `12,15-302` (289 leaves: frontispiece, title page, copyright, Note, Contents, List of Illustrations, Chapters I–XIV with 6 plates and blank versos, colophon).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2027-01-01 | Gemini Pro | 2 | `p0012`, `p0015`; `p0016`–`p0017` hit recitation blocks |
| Draft (fallback) | 2027-01-01 | Tesseract + Gemini Pro | 287 | `p0016`–`p0302`, 6 JSONL batches, 1 skipped patch on `p0280` resolved on scan |
| Verify | 2027-01-01 | Gemini Flash | 289 | 12 batches, 17 corrections applied, 0 skipped, 3 unjudged inline markup edits checked (`p0012`, `p0120` fixed; `p0275` kept) |
| Judge | 2027-01-01 | Gemini Pro (blind) | 3 (5 spots) | 4 draft / 1 verified; 4 report items checked (`p0016`×3, `p0018`×1 small caps confirmed) |
| Spot checks & preflight | 2027-01-01 | main + scan crops | 289 | 2 `[[corr]]` marked (`p0029` `large.`→`large,`, `p0093` `handerchief`→`handkerchief`); `p0023` drop-head removed; `p0034` `[[cont]]` after musical staff; `keep_hyphens: ["p0087"]` (`pillow-case`); `worddiff` 0 dropped lines |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: the-successors-of-mary-the-first-phelps v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, quote-balance 2, contents 8, accents 1, rare-forms 1, serial-commas 5 — tools@5da8d79b6 2027-01-01` | — | First publication; `epubcheck` 0/0/0; LibreOffice ODT ok |
