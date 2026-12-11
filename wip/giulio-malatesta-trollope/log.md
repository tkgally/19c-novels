# Giulio Malatesta: A Novel — Thomas Adolphus Trollope (1863)

- **Slug:** `giulio-malatesta-trollope`
- **Author:** Thomas Adolphus Trollope (1810–1892)
- **Edition:** London: Chapman and Hall, 193, Piccadilly, 1863, Second Edition, in three volumes
- **IA items (note IA catalogue Vol. I / Vol. III swap, verified visually on all 3 title pages):**
  - **Volume I:** `giuliomalatestan03trol` (University of Illinois Urbana-Champaign; 346 leaves, `p0000`–`p0345`; title page prints `VOL. I.`, ends `END OF BOOK II. AND OF VOL. I.`)
  - **Volume II:** `giuliomalatestan02trol` (University of Illinois Urbana-Champaign; 330 leaves, `p1000`–`p1329`; title page prints `VOL. II.`, ends `END OF VOL. II.`)
  - **Volume III:** `giuliomalatestan01trol` (University of Illinois Urbana-Champaign; 344 leaves, `p2000`–`p2343`; title page prints `VOL. III.`, ends `THE END.`)
- **Eligibility:** Re-checked 2026-12-11 — all 5 rules pass: (1) complete, razor-sharp 500 ppi UIUC scans with `_jp2.zip` across all 3 volumes; (2) original English historical novel, 1863; (3) no free digital reading edition on Project Gutenberg (only *A Siren*), Standard Ebooks, Wikisource, Faded Page, or The Online Books Page; (4) no real post-1914 print edition (only 19th-century editions and POD scan replicas by BiblioLife, British Library Historical Print Editions, Forgotten Books, and Hansebooks); (5) Thomas Adolphus Trollope (1810–1892) died over 70 years ago.

## Status

- **Stage 1 (Get, Inspect, Cache, Prep Draft Batches):** complete (2026-12-11).
  - All 1,020 working greyscale leaves prepared into `/tmp/novels/giulio-malatesta-trollope/pages` (Vol. I offset `0`, Vol. II `--offset 1000`, Vol. III `--offset 2000`).
  - **Scan check:** All 26 contact sheets (`sheet-01.jpg`–`sheet-26.jpg`), full 1,020-leaf PIL pixel-extent width/height/ink-bbox scan (all 24 dimension outliers are the 24 hidden `Delete`/colour/white cards; zero torn, clipped, missing, or obscured body leaves), `_scandata.xml` pagination continuity check (0 gaps/duplicates in all 3 volumes), and 44 full-size leaves across all 3 volumes visually inspected. All 3 Vol. III internal `Delete` retake pairs (`p2036`–`p2037`, `p2158`–`p2159`, `p2164`–`p2165`) visually verified as uncropped hand-on-page camera retakes immediately following clean scans of pp. 26–27, 146–147, and 150–151.
  - **Drive cache:** 22 zip parts (171.2 MB, 1,021 files incl. `leaves.json`) uploaded to per-book Drive subfolder `giulio-malatesta-trollope` (`1EAq6UV9XTXbVb0S5Y0PqIOhiOf8yc0KC`), recorded in `source.json`.
  - **Cover & ornaments:** `images/cover.jpg` cropped from full-resolution RGB Vol. I title page (`p0005`, `574×1000`, JPEG quality 75, `within_limits` OK, visually verified; front cloth cover `p0001` is plain blind-stamped dark cloth with no lettering). Zero internal illustrations or decorative ornaments across all 3 volumes (Vol. III p. 39 `p2049` prints a small inline circle `○` in “*locus* ○ *sigilli*”, set as Unicode U+25CB; Book VI Ch. VI “Giulio’s Diagram” is comedic dialogue, not a printed diagram).
  - **Draft batches:** 39 batches (`batch-01.md`–`batch-39.md`, `--batch-size 25`) prepared in `wip/giulio-malatesta-trollope/draft/batches/` for 972 leaves.
- **Next step:** Stage 2 Gemini Pro drafting waves on `wip/giulio-malatesta-trollope/draft/batches/batch-01.md`..`batch-39.md`.

## Page map

- **Volume I (`giuliomalatestan03trol`, `p0000`–`p0345`, 346 leaves; hidden `[0, 341, 342, 343, 344, 345]`):**
  - `p0000`: platen/spine edge (`Delete`, hidden)
  - `p0001`: plain blind-stamped dark cloth front cover (unlettered)
  - `p0002`–`p0004`: UIUC bookplate pastedown, date-due slip, flyleaf with library stamp/call number (`823 T746g 1863 v.1`)
  - `p0005`: Vol. I title page (`GIULIO MALATESTA / A Novel. / BY T. ADOLPHUS TROLLOPE, ... IN THREE VOLUMES. / VOL. I. / SECOND EDITION. / LONDON: CHAPMAN AND HALL, 193, PICCADILLY. / 1863. / [The Right of Translation reserved.]`) — used for `images/cover.jpg`
  - `p0006`: blank title verso (`[[blank]]`)
  - `p0007`–`p0008`: `CONTENTS OF VOL. I.` (pp. [iii]–iv)
  - `p0009`–`p0010`: Book I half-title (`GIULIO MALATESTA. / BOOK I. / AT BOLOGNA IN 1828. / VOL. I.`, p. [1], sig. B) and blank verso with IA watermark (`p0010`, p. [2], `[[blank]]`)
  - `p0011`–`p0198`: Book I, Ch. I–VIII (pp. [3]–190; leaf = page + 8; p. 190 ends `END OF BOOK I.`)
  - `p0199`–`p0200`: Book II half-title (`BOOK II. / THE CARNIVAL AT FLORENCE IN 1848.`, p. [191]) and blank verso (`p0200`, p. [192], `[[blank]]`)
  - `p0201`–`p0335`: Book II, Ch. I–VIII (pp. [193]–327; leaf = page + 8; p. 327 ends `END OF BOOK II. AND OF VOL. I.`)
  - `p0336`: printer’s colophon (`C. WHITING, BEAUFORT HOUSE, STRAND.`, p. [328])
  - `p0337`–`p0339`: blank rear flyleaves
  - `p0340`: plain back cover with UIUC barcode
  - `p0341`–`p0345`: `Delete` (341), `Color Card` (342–343), `White Card` (344–345) — hidden
- **Volume II (`giuliomalatestan02trol`, `p1000`–`p1329`, 330 leaves; hidden `[0, 325, 326, 327, 328, 329]`):**
  - `p1000`: platen/spine edge (`Delete`, hidden)
  - `p1001`: plain blind-stamped dark cloth front cover
  - `p1002`–`p1004`: UIUC bookplate, date-due slip, flyleaf with call number (`v.2`)
  - `p1005`: Vol. II title page (`VOL. II.`)
  - `p1006`: blank title verso with IA watermark (`[[blank]]`)
  - `p1007`–`p1008`: `CONTENTS OF VOL. II.` (pp. [iii]–iv)
  - `p1009`–`p1010`: Book III half-title (`GIULIO MALATESTA. / BOOK III. / CURTATONE. / VOL. II.`, p. [1], sig. B) and blank verso (`p1010`, p. [2], `[[blank]]`)
  - `p1011`–`p1191`: Book III, Ch. I–VIII (pp. [3]–183; leaf = page + 1008; p. 183 ends `END OF BOOK III.`)
  - `p1192`: blank verso (p. [184], `[[blank]]`)
  - `p1193`–`p1194`: Book IV half-title (`BOOK IV. / THE URSULINES AT MONTEPULCIANO.`, p. [185]) and blank verso (`p1194`, p. [186], `[[blank]]`)
  - `p1195`–`p1320`: Book IV, Ch. I–V (pp. [187]–312; leaf = page + 1008; p. 312 ends `END OF VOL. II.` + colophon `C. WHITING, BEAUFORT HOUSE, STRAND.`)
  - `p1321`–`p1323`: blank rear flyleaves (foxed)
  - `p1324`: plain back cover with UIUC barcode
  - `p1325`–`p1329`: `Delete` (325), `Color Card` (326–327), `White Card` (328–329) — hidden
- **Volume III (`giuliomalatestan01trol`, `p2000`–`p2343`, 344 leaves; hidden `[0, 36, 37, 158, 159, 164, 165, 339, 340, 341, 342, 343]`):**
  - `p2000`: platen/spine edge (`Delete`, hidden)
  - `p2001`: plain blind-stamped dark cloth front cover
  - `p2002`–`p2004`: UIUC bookplate, date-due slip, flyleaf with call number (`v.3`)
  - `p2005`: Vol. III title page (`VOL. III.`)
  - `p2006`: blank title verso with IA watermark (`[[blank]]`)
  - `p2007`–`p2008`: `CONTENTS OF VOL. III.` (pp. [iii]–iv)
  - `p2009`–`p2010`: Book IV (continued) half-title (`GIULIO MALATESTA. / BOOK IV. / (CONTINUED.) / THE URSULINES AT MONTEPULCIANO. / VOL. III.`, p. [1], sig. B) and blank verso (`p2010`, p. [2], `[[blank]]`)
  - `p2011`–`p2035`: Book IV, Ch. VI–VII opening (pp. [3]–27; leaf = page + 2008)
  - `p2036`–`p2037`: **omitted** (`Delete` camera-retake pair of pp. 26–27 with operator’s hand)
  - `p2038`–`p2050`: Book IV, Ch. VII cont. (pp. 28–40; leaf = page + 2010; p. 40 ends `END OF BOOK IV.`)
  - `p2051`–`p2052`: Book V half-title (`BOOK V. / SANTA CROCE`, p. [41]) and blank verso (`p2052`, p. [42], `[[blank]]`)
  - `p2053`–`p2157`: Book V, Ch. I–V (pp. [43]–147; leaf = page + 2010)
  - `p2158`–`p2159`: **omitted** (`Delete` camera-retake pair of pp. 146–147 with operator’s hand)
  - `p2160`–`p2163`: Book V, Ch. V cont. (pp. 148–151; leaf = page + 2012)
  - `p2164`–`p2165`: **omitted** (`Delete` camera-retake pair of pp. 150–151 with operator’s hand)
  - `p2166`–`p2195`: Book V, Ch. V–VI (pp. 152–181; leaf = page + 2014; p. 181 ends `END OF BOOK V.`)
  - `p2196`: blank verso (p. [182], `[[blank]]`)
  - `p2197`–`p2198`: Book VI half-title (`BOOK VI. / THE MARCHESE MALATESTA.`, p. [183]) and blank verso (`p2198`, p. [184], `[[blank]]`)
  - `p2199`–`p2333`: Book VI, Ch. I–VII (pp. [185]–319; leaf = page + 2014; p. 319 ends `THE END.`)
  - `p2334`: printer’s colophon (`C. WHITING, BEAUFORT HOUSE, STRAND.`, p. [320])
  - `p2335`–`p2337`: blank rear flyleaves
  - `p2338`: plain back cover with UIUC barcode
  - `p2339`–`p2343`: `Delete` (339), `Color Card` (340–341), `White Card` (342–343) — hidden

- **Transcription `--pages` range (972 leaves, 39 batches of 25):**
  `p0005-p0336,p1005-p1320,p2005-p2035,p2038-p2157,p2160-p2163,p2166-p2334`
  (Vol. I: 332 leaves; Vol. II: 316 leaves; Vol. III: 324 leaves; omits the 6 `Delete` camera-retake leaves in Vol. III.)

## Decisions

- **IA volume swap:** Confirmed on all three title pages (`giuliomalatestan03trol` = Vol. I, `giuliomalatestan02trol` = Vol. II, `giuliomalatestan01trol` = Vol. III).
- **Volumes & Books structure:** All 3 volumes open with printed Volume+Book half-title leaves (`p0009` Book I / Vol. I, `p1009` Book III / Vol. II, `p2009` Book IV cont. / Vol. III), and Books II, IV, V, and VI also have printed half-title leaves (`p0199`, `p1193`, `p2051`, `p2197`). Configured directly as `kind: "part"` divisions in `book.json` (per `notes/style.md` §Multi-volume novels, avoiding empty nested `parts` before printed half-title leaves; Stage 4 should confirm `#` headings on the 7 half-title leaves and colophon handling on `p0336`/`p2334`).
- **Typography notes for drafting/verification:** Chapter openings use initial capital + small caps (`T<sc>HOSE</sc>`, `T<sc>HE</sc>`, `I<sc>T</sc>`, `A<sc>NOTHER</sc>`), NOT drop-cap all-caps. Numerous authorial footnotes (`*`, `†`) and frequent Italian, French, and Latin phrases occur throughout all three volumes; Vol. III p. 39 (`p2049`) prints an inline circle symbol (`○`) in *locus ○ sigilli*. Vol. III p. 151 (`p2163`) was noticed during scan check to print `A stil` (printer’s error for `still`) and p. 147 (`p2157`) prints `recal` (period spelling — keep as printed).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, inspect, Drive cache, cover, draft batches) | 2026-12-11 | — | 1,020 prepared / 972 to transcribe | All 26 contact sheets, 1,020-leaf pixel-extent scan, 44 full-size leaves verified; 22 Drive parts (`1EAq6UV9XTXbVb0S5Y0PqIOhiOf8yc0KC`); `cover.jpg` 574×1000; 39 draft batches ready. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
