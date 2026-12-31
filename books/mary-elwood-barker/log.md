# Mary Elwood — J. M. Barker (1884)

IA: `maryelwoodnovel00bark` (Vol. I, 298 leaves, `hidden_leaves: [0, 297]`), `maryelwoodnovel00bark_0` (Vol. II, 278 leaves, `hidden_leaves: [0, 277]`).
Contributor: Harry Ransom Center, University of Texas at Austin (576 leaves total).
Eligibility: re-checked 2026-12-31 — complete readable scans of both volumes; 1884 English novel.

## Duplicate check
```
check_duplicate PASS (maryelwoodnovel00bark, maryelwoodnovel00bark_0): 0 matches >= 10.0% across 406 published novels (highest: larger-faith-coulter: 0.02% (10/64500 shared 8-word sequences))
```

## Status
Stage reached: Stage 4 complete (`preflight PASS`, ready to publish) | Next step: coordinator publish (`publish.py`), ledger/metrics, commit.

## Page map
- **Volume I (`maryelwoodnovel00bark`, offset 0, 298 leaves `p0000`–`p0297`, `hidden_leaves: [0, 297]`):**
  - `p0000` hidden target · `p0001` green cloth front cover (no title) · `p0002`–`p0006` endpapers, blanks, IA digitization notice, library bookplate
  - `p0007` title page (Vol. I) · `p0008` blank verso (`[[blank]]`)
  - `p0009`–`p0292` Chapters I–XVI (printed pp. 1–284, ending `END OF VOL. I.`)
  - `p0293`–`p0296` blank endpapers / back cover · `p0297` hidden colour card
- **Volume II (`maryelwoodnovel00bark_0`, offset 1000, 278 leaves `p1000`–`p1277`, `hidden_leaves: [0, 277]`):**
  - `p1000` hidden target · `p1001` green cloth front cover (no title) · `p1002`–`p1006` endpapers, blanks, HR Center bookplate
  - `p1007` title page (Vol. II, `reading: false`) · `p1008` IA digitization notice (blank verso, `[[blank]]`)
  - `p1009`–`p1272` Chapters I–XVII (printed pp. 1–264, ending `THE END.`)
  - `p1273`–`p1276` blank endpapers / back cover · `p1277` hidden colour card

Scan check: all 15 contact sheets and 7 key full-size leaves checked 2026-12-31; all 576 leaves 1800 px high (1067–1105 px wide). Continuous pagination across both volumes (zero jumps in `_scandata.xml`), no missing/duplicated/torn/obscured pages. Clean 1884 Victorian serif type (no long `ſ`, no catchwords). No illustrations or plates in the text.

## Decisions
- `images/cover.jpg` cropped from Vol. I title page (`p0007`) because the cloth cover (`p0001`) has no title.
- Draft range: `p0007,p0009-p0292,p1007,p1009-p1272` (550 leaves = 22 batches of 25).
- `source.hidden_leaves` strictly mirrors `_scandata.xml` `addToAccessFormats="false"` leaves (`[0, 297]` for Vol. I, `[0, 277]` for Vol. II).
- Stage 4 verified edits on magnified crops:
  - `p0033` `[[corr you|your]]`, `p0091` `[[corr Effiie|Effie]]`, `p0092` `[[corr havn’t|haven’t]]`.
  - `p1025` removed erroneous `[[cont]]` after `<verse>` on `p1024`.
  - Verified and kept as printed: `p0110` `in-doors`, `p0204` `with him!’`, `p1107` `a few yards,`, `p1119` `laid down His for His enemies!`, `p0273` `eave`, `p1036` `deodoras`, `p0169` `puffin`, `p0221` `warse`, `p0222` `nursin’`, `p1199` `napped`, `p1262` `ark’ardness` / `tret`, `p1021` `was`, `p1025` printed quote marks.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-31 | book-ianthe | 576 | Both vols fetched, prepped, verified, Drive-cached, 22 draft batches |
| Stage 4 QA | 2026-12-31 | book-ianthe | 550 | `worddiff` 0 dropped lines; 3 `[[corr]]`, 1 `[[cont]]` fix; `preflight PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-31 | `preflight PASS: mary-elwood-barker v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, folios 1, quote-balance 6, accents 1, rare-forms 7, serial-commas 2, missing-stop 2 — tools@000af744d 2026-12-31` | — | epubcheck 0/0/0; LibreOffice ODT OK; 500 OCR-fallback pages noted in `notes_on_text` |
