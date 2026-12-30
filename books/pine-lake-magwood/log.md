# Pine Lake: A Story of Northern Ontario — Millie Magwood (1901)

IA: `pinelakestoryofn00magw` (Fisher - University of Toronto; 212 leaves, 650 ppi, `_jp2.zip`, `_orig_jp2.tar`, `_scandata.xml`, `_djvu.txt`).
Eligibility: re-checked 2026-12-30: complete UofT Fisher scan (Toronto: William Briggs, 1901), ends cleanly `THE END.` (p. 198, `p0204`). Original English Canadian novel. Web search confirms no free digital reading edition and only a Forgotten Books POD replica (2018); no post-1914 reset print edition. Pre-1914 public domain.

## Status
Stage reached: Preflight PASS | Next step: `@verifier` review and `@publisher` publication

## Page map
- `p0000` colour card (`hidden_leaves`)
- `p0001` front cover (crimson cloth with olive-green frame, gilt title/subtitle/author legible — used for `images/cover.jpg`)
- `p0002` marbled endpaper
- `p0003` IA digitization notice (2014)
- `p0004`–`p0006` blank flyleaves
- `p0007` title page (`PINE LAKE / A STORY OF NORTHERN ONTARIO. / BY / MILLIE MAGWOOD. / TORONTO: / WILLIAM BRIGGS / 1901`)
- `p0008` copyright verso + UofT library stamp (`AUG 22 1969`, `PS 8475 A38 P5`)
- `p0009`–`p0204` body text, printed pp. 3–198 (Chapters I–XVIII; ends `THE END.`)
- `p0205`–`p0209` blank flyleaves
- `p0210` back cover
- `p0211` colour card (`hidden_leaves`)

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`), `_scandata.xml` page-number continuity (pp. 3–198, zero gaps), image dimensions (207 text/flyleaf leaves uniform `1149×1800`), and 10 full-size leaves (`p0007`, `p0008`, `p0009`, `p0040`, `p0068`, `p0100`, `p0124`, `p0150`, `p0183`, `p0204`) checked 2026-12-30; problems: none. Very crisp, clean typography; no interior illustrations or decorative ornaments.

## Decisions
- `source.hidden_leaves`: `[0, 211]` (exact IA `_scandata.xml` `addToAccessFormats="false"` leaves only).
- `images/cover.jpg`: full-colour front cover `p0001` (658×1000 px, 120 KB, title and author clearly legible).
- Removed drop-head `[[center]] PINE LAKE.` above `# Chapter I.` on `p0009`.
- Standardized Chapter VII (`p0082`), VIII (`p0089`), and IX (`p0102`) opening words after the drop initial to `<sc>…</sc>` to match the other 15 chapters (confirmed small capitals on scan).
- Marked one unmistakable printer's error on `p0141` (p. 135): `[[corr ‘|“]]There’s` (confirmed single opening quote printed on scan).
- Verified all remaining `preflight` `look` items on scans:
  - `hyphen-joins` (`p0122`): `in-|opportunely` → `inopportunely` (closed up).
  - `rare-forms` (`p0041` `belak`, `p0085` `machiner’`, `p0162` `weddins`): genuine Scots dialect as printed.
  - `catchwords` (`p0116→p0117`): intentional censorship dash (`fight if the——` / `The language was…`), not a catchword.
  - `missing-stop` (10): all reverential capitals (`His`, `He`).
  - `serial-commas` (1): false positive in `book.json` `summary`.
  - Also verified `p0154` (p. 148) prints literally `WITH our “shadows” in our pockets were turned to the fair-grounds` — kept faithful as printed.
- `worddiff.py`: `djvu=48728 ours=48043 flagged=1` (only the omitted IA digitization notice on `p0003`; zero dropped lines or sentences).
- Printer's signatures at bottom of signature-opening leaves (e.g., `12` at bottom of `p0183` / p. 177) omitted.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-30 | gemini-pro | 198 (`p0007`–`p0204`) | 8 batches, 198/198 drafted directly, 0 recitation blocks |
| Verify | 2026-12-30 | gemini-flash | 198 | 8 batches, 2 corrections applied (1 word, 1 markup), 0 skipped |
| Judge | 2026-12-30 | gemini-pro | 1 (1 spot) | `p0179` → `gaily` (verified, high confidence) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: pine-lake-magwood v1 — 0 to fix, 0 waived; to look at: hyphen-joins 1, rare-forms 3, serial-commas 1, missing-stop 10, catchwords 1 — tools@b92e3b425 2026-12-30` | — | Published v1 (370th novel) |
