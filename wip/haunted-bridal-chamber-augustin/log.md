# The Haunted Bridal Chamber: A Romance of Old-Time New Orleans — George Augustin (1902)

IA: `hauntedbridalcha00augu` (The Library of Congress copy `PZ3.A923 H`; 286 leaves, 300 ppi, LCCN `02-14605`).
Eligibility: checked 2026-12-11 (`data/queue.json`): original English historical/gothic romance published in 1902 (New Orleans, La.: Copyrighted and Published by the Author; for sale by Thos. F. Gessner, 611 Canal Street; 1 vol., first ed.; George Augustin, 1866–1935); complete 300 ppi Library of Congress scan on IA with `_jp2.zip`; not in Project Gutenberg (`pg_catalog.csv`), Standard Ebooks, English Wikisource, Faded Page, or The Online Books Page; no post-1914 non-POD print edition or free digital reading text; published before 1914 (Rule 5 met; author also died >70 years ago).

## Status
Stage reached: Stage 1 complete | Next step: Pro drafting (`--pages 7-9,11-25,27,29-257`), normalize, and Flash verification.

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
  - I `p0029`, II `p0034`, III `p0038`, IV `p0043`, V `p0051`, VI `p0060`, VII `p0064`, VIII `p0071`, IX `p0076`, X `p0080`, XI `p0084`, XII `p0087`, XIII `p0091`, XIV `p0096`, XV `p0100`, XVI `p0105`, XVII `p0110`, XVIII `p0114`, XIX `p0119`, XX `p0126`, XXI `p0133`, XXII `p0137`, XXIII `p0141`, XXIV `p0146`, XXV `p0149`, XXVI `p0158`, XXVII `p0176`, XXVIII `p0179`, XXIX `p0183`, XXX `p0186`, XXXI `p0189`, XXXII `p0196`, XXXIII `p0202`, XXXIV `p0205`, XXXV `p0222`, XXXVI `p0225`, XXXVII `p0231`, XXXVIII `p0238`, XXXIX `p0243`, XL `p0247`, XLI `p0251`, XLII `p0256`–`p0257`
- `p0258` Blank verso (`[250]`) — skipped
- `p0259`–`p0268` 10 unnumbered pages of rear local New Orleans advertisements (Southern Pacific, Gessner’s, Hotel et Restaurant de la Louisiane, The Daily States, The Mosquitos of New Orleans, The Augustin Literary Syndicate, Denver Road, Dr. Isadore Dyer / Grand Opera House / Claudel / Old “27”, Colorado Denver Road, Grunewald’s Pianos / Picayune’s Creole Cook Book) — skipped
- `p0269`–`p0272` Original publisher’s dark pictorial paperback wrapper bound in at the rear (`p0269` front wrapper with gold-stamped title, author, and bride silhouette; `p0270`–`p0272` wrapper ads) — skipped from transcription; `p0269` used for `images/cover.jpg`
- `p0273`–`p0274` Original front preliminary leaf (`BY THE SAME AUTHOR.` / `THE HAUNTED BRIDAL CHAMBER.` half-title) accidentally bound upside-down at the rear by the Library of Congress — skipped
- `p0275`–`p0285` Blank rear flyleaves (`p0275`–`p0281`), LoC patterned endpapers (`p0282`–`p0283`), plain back library board (`p0284`, barcode `00022311967`), Color Card (`p0285`, hidden)
- **Transcribe range:** `7-9,11-25,27,29-257` (248 pages total; excludes the 3 internal blank versos `p0010`, `p0026`, `p0028` and all rear ads/wrappers/endpapers).

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), PIL pixel-extent / ink-height / outer-1.5%-border scan across all 286 leaves, `hauntedbridalcha00augu_scandata.xml` (`hidden_leaves: [0, 285]`, 0 `Delete` leaves, 0 `handSide` breaks, contiguous page numbers across the body), and 22 full-size leaves (`p0001`, `p0007`–`p0009`, `p0011`–`p0013`, `p0016`, `p0017`, `p0027`, `p0029`, `p0051`, `p0115`, `p0157`, `p0227`, `p0237`, `p0256`, `p0257`, `p0259`, `p0269`, `p0273`, `p0274`) checked 2026-12-12; problems: none (printed pagination `[i]`–`viii`, `[9]`–`249` runs continuously with zero missing, duplicated, clipped, torn, or obscured leaves).

## Decisions
- **Cover (`images/cover.jpg`):** Cropped in full colour (`626×1000`, 86 KB, `crop_image.within_limits()` OK) from the bound-in original pictorial paperback front wrapper (`p0269`, box `0.0985,0.052,0.944,0.948`), which preserves the crisp gold-on-charcoal title, author, border frame, and ghostly bride silhouette while cleanly excluding the bottom-left red-bordered library label (`x <= 0.0973`). Visually verified with `view_file`.
- **Rear upside-down half-title (`p0273`–`p0274`) & rear ads (`p0259`–`p0268`, `p0270`–`p0272`):** Not transcribed; noted in `omitted_from_reading` and `notes_on_text`.
- **Typography:** Plain chapter headings without drop caps; zero footnotes; no left-margin running quotes; frequent French phrases, dialect, a 2-stanza Louisiana Creole song (`p0115`), a zig-zag indented verse ditty (`p0157`), embedded letters (e.g., Ch. XXXVI `p0225`–`p0230`), and centered cemetery inscriptions (`p0256`). Watch for small-press compositor typos during Stage 4 (`flve`, `suffising`, reversed opening quotes, turned sorts in Creole song, misprints in Contents `Sepert`/`Chrildren`/`Solioquy`).
- **Stage 4 check:** Verify how the drop-head title above `CHAPTER I.` on `p0029` compiles after `p0027` (`reading: false`), and refine `summary`, `notes_on_text` (including `[[corr]]` count/examples), and any `keep_hyphens` once full text is verified.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, inspect, cover crop, initial metadata) | 2026-12-12 | — | 286 leaves (248 to transcribe: `7-9,11-25,27,29-257`) | 100% scan PASS; `images/cover.jpg` (`626×1000`) cropped from full-colour `p0269` & verified; initial `book.json` and `log.md` written |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
