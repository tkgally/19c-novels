# The Haunted Bridal Chamber: A Romance of Old-Time New Orleans — George Augustin (1902)

IA: `hauntedbridalcha00augu` (The Library of Congress copy `PZ3.A923 H`; 286 leaves, 300 ppi, LCCN `02-14605`).
Eligibility: checked 2026-12-11 (`data/queue.json`): original English historical/gothic romance published in 1902 (New Orleans, La.: Copyrighted and Published by the Author; for sale by Thos. F. Gessner, 611 Canal Street; 1 vol., first ed.; George Augustin, 1866–1935); complete 300 ppi Library of Congress scan on IA with `_jp2.zip`; not in Project Gutenberg (`pg_catalog.csv`), Standard Ebooks, English Wikisource, Faded Page, or The Online Books Page; no post-1914 non-POD print edition or free digital reading text; published before 1914 (Rule 5 met; author also died >70 years ago).

## Status
Stage reached: Published v1 (2026-12-12) | Next step: none.

## Page map
- `p0000` Color Card (`hidden_leaves: [0, 285]`)
- `p0001` Plain dark library rebound front board (no lettering)
- `p0002`–`p0006` Library of Congress patterned endpapers (`p0002`–`p0003`) and blank front flyleaves (`p0004`–`p0006`)
- `p0007` Title page (`THE / Haunted Bridal Chamber, / A ROMANCE OF OLD-TIME NEW ORLEANS. / By GEORGE AUGUSTIN.` + italicized epigraph quote from Page 229 + `COPYRIGHTED AND PUBLISHED BY THE AUTHOR.` + `FOR SALE BY / THOS. F. GESSNER, / 611 Canal Street, / NEW ORLEANS, LA.`)
- `p0008` Copyright verso (`Entered according to Act of Congress, in the year 1902 / By GEORGE AUGUSTIN, / In the office of the Librarian of Congress at Washington, D. C. / All rights of Translation or Dramatization Specially Reserved.`; LoC deposit stamp `MAY. 19 1902`, entry `Apr. 17, 1902`, `Class a XXc. No. 31616`, `COPY B.`)
- `p0009` Dedication (`—TO— / JOHN D. NIX, ESQ., / OF THE NEW ORLEANS BAR, / This Book is Respectfully Dedicated.`, unnumbered `[i]`)
- `p0010` Blank verso (`[ii]`) — skipped
- `p0011`–`p0012` `BY WAY OF PREFACE.` (`[iii]`–`iv`, signed `GEORGE AUGUSTIN.`, dated `NEW ORLEANS, APRIL, 1902.`)
- `p0013`–`p0016` `CONTENTS.` (`[v]`–`viii`, Prologue + Chapters I–XLII; JSON only)
- `p0017`–`p0025` `PROLOGUE. / AT MILNEBURG.` (printed pp. `[9]`–`17`)
- `p0026` Blank verso (`[18]`) — skipped
- `p0027` Internal half-title `THE / HAUNTED BRIDAL CHAMBER.` (`[19]`; JSON only)
- `p0028` Blank verso (`[20]`) — skipped
- `p0029`–`p0257` Main novel, **Chapters I–XLII** (printed pp. `[21]`–`249`, `printed_page = leaf_num - 8`; opens on `p0029` with drop-head title + `CHAPTER I. / MADEMOISELLE TITINE, MILLINER.` and ends on `p0257` p. `249` with `THE END.`):
  - I `p0029`, II `p0034`, III `p0038`, IV `p0043`, V `p0051`, VI `p0060`, VII `p0064`, VIII `p0071`, IX `p0076`, X `p0080`, XI `p0084`, XII `p0087`, XIII `p0091`, XIV `p0096`, XV `p0100`, XVI `p0105`, XVII `p0110`, XVIII `p0114`, XIX `p0119` (printed `CHAPTER XVII.`), XX `p0126`, XXI `p0133`, XXII `p0137`, XXIII `p0141`, XXIV `p0146`, XXV `p0149`, XXVI `p0158`, XXVII `p0176`, XXVIII `p0179`, XXIX `p0183`, XXX `p0186`, XXXI `p0189`, XXXII `p0196`, XXXIII `p0202`, XXXIV `p0205`, XXXV `p0222`, XXXVI `p0225`, XXXVII `p0231`, XXXVIII `p0238`, XXXIX `p0243`, XL `p0247`, XLI `p0251`, XLII `p0256`–`p0257`
- `p0258` Blank verso (`[250]`) — skipped
- `p0259`–`p0268` 10 unnumbered pages of rear local New Orleans advertisements — skipped
- `p0269`–`p0272` Original publisher’s dark pictorial paperback wrapper bound in at the rear (`p0269` front wrapper with gold-stamped title, author, and bride silhouette; `p0270`–`p0272` wrapper ads) — skipped from transcription; `p0269` used for `images/cover.jpg`
- `p0273`–`p0274` Original front preliminary leaf (`BY THE SAME AUTHOR.` / `THE HAUNTED BRIDAL CHAMBER.` half-title) accidentally bound upside-down at the rear by the Library of Congress — skipped
- `p0275`–`p0285` Blank rear flyleaves (`p0275`–`p0281`), LoC patterned endpapers (`p0282`–`p0283`), plain back library board (`p0284`, barcode `00022311967`), Color Card (`p0285`, hidden)
- **Transcribe range:** `7-9,11-25,27,29-257` (248 pages + 3 internal blank versos `p0010`, `p0026`, `p0028` = 251 page files).

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), PIL pixel-extent / ink-height / outer-1.5%-border scan across all 286 leaves, `hauntedbridalcha00augu_scandata.xml` (`hidden_leaves: [0, 285]`, 0 `Delete` leaves, 0 `handSide` breaks, contiguous page numbers across the body), and 22 full-size leaves checked 2026-12-12; problems: none.

## Decisions
- **Cover (`images/cover.jpg`):** Cropped in full colour (`626×1000`, 86 KB, `crop_image.within_limits()` OK) from the bound-in original pictorial paperback front wrapper (`p0269`, box `0.0985,0.052,0.944,0.948`), preserving the gold-on-charcoal title, author, border frame, and ghostly bride silhouette while cleanly excluding the bottom-left red-bordered library label (`x <= 0.0973`). Visually verified with `view_file`.
- **OCR fallback pages (42):** `p0164`, `p0166`, `p0168`–`p0184`, `p0210`, `p0213`–`p0234` hit an automated recitation filter during direct drafting and were drafted via `tools/ocr_fallback.py` (local Tesseract OCR + Gemini Pro JSONL corrections against the scan), then independently verified by Gemini Flash; named in `book.json` `notes_on_text`.
- **Judge & Flash crop checks:** Checked all 3 `judge/report.txt` spots (`p0043`, `p0124`, `p0225`), all other judged spots (`p0069`, `p0098`, `p0163`, `p0256`), and all unjudged Flash italic/spacing edits (`p0038`, `p0057`, `p0069`, `p0116`, `p0117`, `p0223`) on magnified crops:
  - Overrode judge on `p0225` (removed bogus `‘` before `<i>In My Den, March</i> 12, 1831.` — confirmed rising metal-space impression) and `p0098` (restored comma in `friends, at all events`); marked judge-confirmed `p0043` paragraph-end comma as `[[corr cards,|cards.]]`.
  - Overrode unjudged Flash italic removal on `p0069` (restored `<i>cried</i>`, visibly italic on scan); confirmed Flash right on `p0038` italics, `p0116`–`p0117` roman `“La Bernique”`, and `p0223` roman nuptial benediction.
  - Fixed 5 false-typo transcription errors verified on 2× crops: `p0030` `invariably`, `p0121` `me, sir`, `p0125` `Paul` (broken `l`), `p0194` first `the`, `p0212` `Pontchartrain`.
- **Compositor errors (`[[corr]]` = 347):** All 240 typo/punctuation/accent spots and all 69 `quote-balance` items inspected on 2× magnified crop sheets; 347 unmistakable 1902 small-press compositor errors marked with `[[corr printed|corrected]]`. Intentional dialect, Louisiana Creole (`p0114`–`p0116`), unaccented French borrowings (`Vieux Carre`, `Mere Jiguette`, `cafe-noir`, `fiance`, `debris`, `facade`), and authorial spellings (`Mamam`, `Guoneuille`, `threshhold`, `swadling`, `armoir`, `fanatism`, `jambooree`, `afright`, `footstole`, `Did’nt`, `Helespont`, `Maximillian`, `Tanhauser`) preserved unmarked.
- **Special structure & print quirks:** Kept printed `CHAPTER XVII.` for Ch. XIX on `p0119`, mid-sentence Ch. X ending on `p0083`, and duplicate slug lines on `p0244` (`[[corr wili|will]]` followed by `will`); removed `[[cont]]` on `p0109` `<verse>` to preserve stanza break after `p0108`; added `keep_hyphens: ["p0211"]` (`self-control`).
- **`worddiff.py` completeness:** 0 dropped words or lines across all 248 transcribed pages (only running headers, front-matter stamps, and rear ads after `p0257` flagged).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, inspect, cover crop, initial metadata) | 2026-12-12 | — | 286 leaves (248 to transcribe: `7-9,11-25,27,29-257`) | 100% scan PASS; `images/cover.jpg` (`626×1000`) cropped from full-colour `p0269` & verified; initial `book.json` and `log.md` written |
| Stage 2–3 (Pro draft + 42 `ocr_fallback.py` pages + Flash verify + Pro blind judge) | 2026-12-12 | Pro + Flash | 248 transcribed + 3 blank versos = 251 files | 42 recitation-filtered pages (`p0164`, `p0166`, `p0168`–`p0184`, `p0210`, `p0213`–`p0234`) drafted via `ocr_fallback.py`; 8 judged spots (`7` verified, `1` draft) |
| Stage 4 (crops, `worddiff`, structure, `preflight.py`) | 2026-12-12 | — | 251 files (53,556 reading words; 46 reading / 48 total divisions) | 240 typo/punct/accent + 69 quote-balance 2× crops inspected; 347 `[[corr]]` marked; 0 dropped words/lines in `worddiff.py`; `keep_hyphens: ["p0211"]`; `preflight PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-12 | `preflight PASS: haunted-bridal-chamber-augustin v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, contents 1, accents 6, rare-forms 5, missing-stop 1, lowercase-after-stop 5 — tools@40a661cb0 2026-12-12` | Corpus sampled audits (`data/audits.json`) | First publication (130th published novel; 53,556 reading words, 46 reading divisions, 347 crop-verified `[[corr]]`, 42 `ocr_fallback.py` pages; built HTML TOC, title page `<pref>229</pref>`, Prologue, Creole song, zig-zag verse, Ch. XXXVI letter, and Ch. XLII tombstones visually inspected). |
