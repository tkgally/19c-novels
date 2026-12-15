# Lillias Davenant: A Novel — Elizabeth M. Stewart (1852)

IA: `lilliasdavenantn00stew` (University of California Libraries / SRLF UCLA; 272 leaves, 400 ppi).
Eligibility: checked 2026-12-14: original English novel published in 1852 (London: G. Routledge & Co., printed by Savill & Edwards, 1 vol., first edition; by Elizabeth M. Stewart, 1812–1882). Complete, crisp 400 ppi UCLA scan on Internet Archive (`_jp2.zip` present; continuous pagination pp. [1]–255 concluding cleanly with “THE END.” and printer colophon; zero scandata pagination gaps, zero internal Delete leaves). Not on Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, A Celebration of Women Writers, or Penn Online Books Page; no post-1914 non-POD print edition. Published 1852 (< 1914) → Rule 5 met.

## Status
Stage reached: Published v1 (2026-12-15) | Next step: None.

## Page map
- `p0000` scanner mesh (`Delete`, hidden)
- `p0001` marbled/cloth front cover with UCLA barcode (no title visible on cover; omitted)
- `p0002`–`p0004` UCLA bookplate, blank endpaper, IA 2008 digitization notice (omitted)
- `p0005` Title page (`[1]`, source for `images/cover.jpg`): *LILLIAS DAVENANT: A Novel. BY E. M. STEWART, AUTHOR OF “LORD DACRE OF GILSLAND,” “RODENHURST,” “ROYALISTS AND ROUNDHEADS,” ETC. ETC. LONDON: G. ROUTLEDGE & CO., FARRINGDON STREET. 1852.* (perforated UCLA library stamp across blank centre)
- `p0006` Title verso (`[2]`, blank apart from perforated stamp show-through)
- `p0007`–`p0259` Body text, Chapters I–XXXV, pp. `[3]`–`255` (`leaf - 4 = printed page number`), ending with `THE END.` and printer colophon `Savill & Edwards, Printers, Chandos-street Covent-garden.` on `p0259`
- `p0260`–`p0266` blank rear flyleaves/endpapers, UCLA date-due slip, call-number/barcode pastedown, marbled rear cover (omitted)
- `p0267`–`p0271` scanner mesh and colour/white calibration cards (`hidden_leaves`)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), 20 full-size leaves (`p0005`, `p0006`, `p0007`, `p0008`, `p0012`, `p0014`, `p0031`, `p0036`, `p0055`, `p0087`, `p0120`, `p0150`, `p0175`, `p0200`, `p0223`, `p0240`, `p0250`, `p0254`, `p0258`, `p0259`), and a PIL pixel-extent width/height/corner/edge scan across all 272 leaves checked 2026-12-15; problems: none. Body pages uniform `1053–1084 × 1800` px; zero missing, duplicated, torn, or margin-clipped leaves despite the IA metadata note “narrow margins”.

## Decisions
- Working leaves cached in Google Drive subfolder `lillias-davenant-stewart` (`18RQdAgUaIEfRbvQz3odEUr-mNXrkhc50`; 10 zip parts, 75.8 MB).
- `images/cover.jpg` (`546 × 1000` px, JPEG q75) cropped from full-colour title page `p0005` (front board `p0001` has no printed title). No illustrations or ornaments appear in the book.
- Transcription range: `p0005`–`p0259` (255 leaves; 11 batches of 25).
- Typographic conventions: omitted drop-head `LILLIAS DAVENANT.` on `p0007`, running headers, printer signatures (`B 2`, `E 2`, etc.), mid-page chapter-divider rules, and UCLA library marks; preserved line-by-line title page (`p0005`), small-cap chapter openings (all except Ch. XVIII `p0128`, verified printed in lowercase `To`), `<verse>` epigraphs + flush-right attributions, Victorian comma-dashes (`,—`), and colophon `Savill & Edwards, Printers, Chandos-street Covent-garden.` on `p0259`.
- Stage 4 zoomed-crop checks confirmed 17 unmistakable printer’s errors (marked `[[corr printed|corrected]]`): `p0077` `qulities`→`qualities`, `p0099` `ma’am, retorted the other;”`→`ma’am,” retorted the other; “`, `p0102` `to-morrow.`→`to-morrow.”`, `p0107` `smimming`→`swimming`, `p0112` `asmall`→`a small`, `p0118` `occcasion`→`occasion`, `p0119` `triffle`→`trifle`, `p0146` `you.’`→`you.’”` & `shehad`→`she had`, `p0157` `tco`→`too`, `p0174` `sonnambulism`→`somnambulism`, `p0182` `”really`→`“really`, `p0186` `though tshe`→`thought she`, `p0198` `revertng`→`reverting`, `p0214` `madnesss`→`madness`, `p0246` `reveberated`→`reverberated`, `p0251` `strangley`→`strangely`.
- Kept faithfully as printed after zoomed-crop verification: `p0017` `“Dear Niece,` interrupted by `(Most affectionately began this precious epistle),`; `p0108` `mal-apropos` vs `p0187` `<i>mal-àpropos</i>`; `p0165` `unset` diamonds; `p0241` `repossessed`; period/dialect forms (`mimicing`, `tressels`, `beaufet`, `argumentive`, `awoid`, `mollyested`, `salwation`); and printed proper-name variants (`Glamoy` `p0064`, `Eastace` `p0074`, `Doring` `p0224`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-15 | Gemini Pro | 255 (`p0005`–`p0259`) | 255/255 direct Pro (0 recitation blocks, 0 missing); `normalize.py` updated 137 files; 35/35 chapters (`I`–`XXXV`), 0 folio/continuity/header/`〓` issues |
| Second pass | 2026-12-15 | Gemini Flash | 255 (`p0005`–`p0259`) | 4 corrections applied (`p0062`, `p0124`, `p0182`, `p0236`), 0 skipped; 2 unjudged markup items verified on scans (`p0062` `[[cont]]` removal confirmed; `p0182` printed turned quote); 2 spots to judge |
| Blind judge | 2026-12-15 | Gemini Pro | 2 (2 spots) | 2 verified (`p0124` `awoid`, `p0236` `argumentive`), 0 draft, 0 report items |
| Stage 4 checks | 2026-12-15 | Gemini Pro + tools | 255 | `worddiff.py` + clean diff: 0 dropped words across ~107k words; corpus vocab & proper-name sweep + 24 zoomed crops confirmed 17 printer’s errors (`[[corr]]`), all 16 hyphen joins (all single words), title page `p0005` line-by-line, all 35 chapter openings & verse blocks, and rendered HTML (`index.html`, `01.html`, `02.html`, `36.html`) via headless Chrome screenshots |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-15 | `preflight PASS: lillias-davenant-stewart v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, quote-balance 1, accents 1, rare-forms 2, serial-commas 1 — tools@0cfcff698 2026-12-15` | — (corpus sampled audits) | First publication (164th novel; 255 pp., 105,011 reading words, 36 reading divisions, 17 `[[corr]]` marks, title-page cover & carousel) |
