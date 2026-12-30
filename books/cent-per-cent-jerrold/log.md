# Cent per Cent: A Story Written upon a Bill Stamp — Blanchard Jerrold (1869)

IA: `cu31924013488840` (Cornell University Library; Benno Loewy Library copy; 312 leaves, 300 ppi, Kirtas APT 2400).
Eligibility: re-checked 2026-12-29 in `data/queue.json`: complete Cornell scan with `_jp2.zip` and `_scandata.xml`; English original (1869); no free digital reading edition elsewhere; no post-1914 print edition; pre-1914 public domain.

## Status
Stage reached: preflight PASS (ready for QA verification) | Next step: `@verifier` review and publish

## Page map
- `p0000`: blank dark front cover (skipped)
- `p0001`: Cornell University Library bookplate (skipped)
- `p0002`: Cornell Library Home Use Rules slip (skipped)
- `p0003`: IA notice (skipped)
- `p0004`–`p0005`: blank endpapers (skipped)
- `p0006`: Half-title (`CENT PER CENT. / A STORY / Written upon a Bill Stamp.`)
- `p0007`–`p0008`: blank (`[[blank]]`)
- `p0009`: Coloured frontispiece (“BEAUTIFUL BOULONG!”) → `images/p0009-1.jpg`
- `p0010`: Title page (with vignette → `images/p0010-1.jpg`; full page → `images/cover.jpg`)
- `p0011`: blank verso (`[[blank]]`)
- `p0012`: Publisher’s Note
- `p0013`: blank verso (`[[blank]]`)
- `p0014`–`p0015`: Contents (Ch. I–VII; Ch. VIII–XIV, printed folio `viii` on `p0015`)
- `p0016`: List of Illustrations (5 coloured plates)
- `p0017`: blank verso (`[[blank]]`)
- `p0018`: Half-title (`CENT PER CENT.`)
- `p0019`: blank verso (`[[blank]]`)
- `p0020`–`p0279`: Novel body, pp. 1–268 (14 chapters, ending `THE END.` on `p0279`/p. 268), with 4 tipped-in coloured plates and their blank versos:
  - `p0042`: Plate “THE SIMPLE CHILD.” (facing p. 38) → `images/p0042-1.jpg`; `p0043`: blank verso
  - `p0176`: Plate “THE FIRST QUARREL.” (facing p. 170) → `images/p0176-1.jpg`; `p0177`: blank verso
  - `p0230`: Plate “THE MAN IN POSSESSION.” (facing p. 222) → `images/p0230-1.jpg`; `p0231`: blank verso
  - `p0260`: Plate “WELCOME TO WHITECROSS STREET.” (facing p. 250) → `images/p0260-1.jpg`; `p0261`: blank verso
- `p0280`–`p0307`: John Camden Hotten’s trailing publisher’s catalogue (omitted; note duplicate leaves in scan)
- `p0308`–`p0310`: blank endpapers (skipped)
- `p0311`: rear cover (skipped)

Note: `_scandata.xml` has `addToAccessFormats="true"` on all 312 leaves, so `source.hidden_leaves` is `[]`.
Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), pixel-extent height check across all 312 leaves (308/312 exact `1122×1800`, 6 short ink-bbox leaves all confirmed as half-titles/chapter ends), and full-size sample leaves (`p0006`, `p0007`, `p0008`, `p0010`, `p0012`, `p0014`, `p0015`, `p0016`, `p0020`, `p0100`, `p0150`, `p0200`, `p0250`, `p0279`, plus all 5 colour plates) inspected 2026-12-30. Problems: none in novel text (minor printed typo on Contents `p0015`: Ch. XIII listed as p. 205 instead of 235).

## Decisions
- `cover.jpg` taken from full title page (`p0010`) in colour, since front cover (`p0000`) is blank cloth.
- Title-page vignette cropped in colour (`images/p0010-1.jpg`).
- All 5 coloured plates extracted at full resolution from JP2 and cropped without captions (`images/p0009-1.jpg`, `p0042-1.jpg`, `p0176-1.jpg`, `p0230-1.jpg`, `p0260-1.jpg`); captions transcribed as text.
- Trailing publisher’s catalogue (`p0280`–`p0307`) omitted from transcription and noted in `omitted_from_reading`.
- Recitation-filter fallback (`ocr_fallback.py`, `OMP_THREAD_LIMIT=1` Tesseract + Pro-tier JSONL patches) used on 249 body pages: `p0020`–`p0037`, `p0041`, `p0044`–`p0175`, `p0178`–`p0229`, `p0232`–`p0259`, `p0262`–`p0279` (1 skipped patch on `p0218` verified clean).
- All 10 unjudged Flash inline-markup edits (`p0034`, `p0061`, `p0122`, `p0130`, `p0151`, `p0192`, `p0199`, `p0238`, `p0239`, `p0262`) inspected on scans and reverted (10/10 were erroneous Flash edits); `p0271` `[[cont]]` verified true.
- 21 confirmed printer’s errors marked `[[corr printed|corrected]]`; 34 flagged spots inspected on magnified crop sheets (`sheet-1.jpg`, `sheet-2.jpg`), restoring 10 crisp words misread as typos and fixing `p0064` `’<sc>he</sc>` → `T<sc>he</sc>`, `p0172` `indistinot` → `indistinct`, `p0212` `explair` → `explain`, `p0278` `debasemént` → `debasement`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-30 | `gemini-helium-medium` | 10 + 15 blank/plate | `p0006`, `p0010`, `p0012`, `p0014`–`p0016`, `p0018`, `p0038`–`p0040`; hit recitation at `p0020`/`p0021` & `p0041`/`p0044` |
| Draft (fallback) | 2026-12-30 | Tesseract + `gemini-helium-medium` JSONL | 249 | `p0020`–`p0037`, `p0041`, `p0044`–`p0175`, `p0178`–`p0229`, `p0232`–`p0259`, `p0262`–`p0279` (1 skipped patch verified clean) |
| Verify (2nd pass) | 2026-12-30 | `gemini-3.8-flash-tiered` | 274 | 72 corrections applied, 0 skipped, 0 length outliers; all 10 unjudged inline-markup edits reverted after scan check |
| Judge (blind) | 2026-12-30 | `gemini-helium-medium` | 44 (50 spots) | 31 verified, 19 draft; 34 spots checked on magnified crops |
| Worddiff | 2026-12-30 | `worddiff.py` vs `_djvu.txt` | all | `djvu=56687 ours=44870 flagged=13` (bookplate, running headers, trailing Hotten ads only; 0 dropped lines) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: cent-per-cent-jerrold v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, quote-balance 6, accents 2, rare-forms 2, serial-commas 1 — tools@e302f48b6 2026-12-30` | — | Ready for `@verifier` review |
