# Bluegrass and Wattle; or, The Man from Australia — Mary Addams Bayne (1909)

IA: `bluegrasswattleo00bayn` (The Library of Congress; 338 leaves, 300 ppi).
Eligibility: re-checked 2026-12-06: Rule 1: complete single-volume Library of Congress scan on IA (`_jp2.zip`; 338 leaves; The Standard Publishing Company, Cincinnati, O., 1909; illustrated by O. A. Stemler); continuous pagination pp. 1–305 ending cleanly with “THE END.” on p. 305, all 4 plates present, 0 missing/torn/clipped pages. Rule 2: original English novel, published 1909 (`1700 <= 1909 <= 1913`). Rule 3: no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, CWW, or web search. Rule 4: no post-1914 non-POD print edition found. Rule 5: published 1909 (< 1914).

## Status
Stage reached: Stage 4 complete — READY TO PUBLISH (`preflight.py` `PASS`, `worddiff.py` 0 dropped lines, HTML preview verified).

## Page map
- `p0000` colour card (hidden, `addToAccessFormats: false`)
- `p0001` front cover (`BLUEGRASS AND WATTLE / MARY ADDAMS BAYNE` — clearly readable; used for `images/cover.jpg`)
- `p0002` front pastedown (Library of Congress bookplate)
- `p0003`–`p0007` blank front flyleaves (5 leaves)
- `p0008` frontispiece (O. A. Stemler, landscape rotated 90° CCW; caption: “Let this sunshine, this tender bloom of field and woods, plead for me.”)
- `p0009` title page (with printer’s star ornament above LC perforation)
- `p0010` copyright page (`COPYRIGHT, 1909, BY THE STANDARD PUBLISHING CO., CINCINNATI, O.`)
- `p0011` Dedication (to James C. Bayne, with `MAB` monogram ornament)
- `p0012`–`p0013` Contents (Chapters I–XXXVI, pp. 1–299)
- `p0014` List of Illustrations (4 plates)
- `p0015` Epigraph (Hjalmar Hjorth Boyesen, with grass/wattle tuft ornament) · `p0016` blank
- `p0017` Explanation of the Title · `p0018` blank
- `p0019`–`p0132` Chapters I–XV (pp. 1–114); `p0065` (p. 47) has inline musical notation; `p0048` (p. 30) has boxed hotel signboard with manicule
- `p0133` Plate 2 facing p. 114 (O. A. Stemler, landscape rotated 90° CW; caption: “Yes, suh, dat wuz de way ob it.”) · `p0134` blank verso
- `p0135`–`p0230` Chapters XV–XXIV (pp. 115–210); `p0193` (p. 173) has inline cancelled-letter love-oracle graphic
- `p0231` Plate 3 facing p. 210 (O. A. Stemler, landscape rotated 90° CW; caption: “Not so!” thundered Peter Henson.) · `p0232` blank verso
- `p0233`–`p0298` Chapters XXIV–XXXII (pp. 211–276)
- `p0299` Plate 4 facing p. 276 (O. A. Stemler, upright; caption: “I have told you that I love you. Do you know what that means?”) · `p0300` blank verso
- `p0301`–`p0329` Chapters XXXII–XXXVI (pp. 277–305, ends with `THE END.`); `p0323` (p. 299) has boxed flour-mill signboard
- `p0330`–`p0335` blank rear flyleaves & pastedown (LC date stamps `NOV 5 1909` on `p0334`–`p0335`)
- `p0336` rear cover (plain with LC barcode sticker)
- `p0337` rear colour card (hidden, `addToAccessFormats: false`)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), automated PIL bounding-box/ink-extent scan across all 338 leaves, and 18 full-size leaves (`p0001`, `p0008`–`p0015`, `p0017`, `p0019`, `p0048`, `p0065`, `p0100`, `p0133`, `p0193`, `p0231`, `p0260`, `p0299`, `p0323`, `p0329`) checked 2026-12-06; problems: none.

## Decisions
- Omitting colour cards, covers, pastedowns, and blank outer flyleaves from transcription; drafting `p0008`–`p0329` (322 leaves).
- Rotating landscape plates `p0008` (`--rotate 270`) and `p0133`, `p0231` (`--rotate 90`) so all four O. A. Stemler illustrations display upright in reading editions; `cover.jpg` cropped from the front cover (`p0001`, gold lettering on green cloth clearly legible).
- Cropping inline musical notation (`p0065-1`), inline cancelled-letter love-oracle graphic (`p0193-1`), and front-matter ornaments (`p0009-1`, `p0011-1`, `p0015-1`).
- Preserving page-break hyphen on `p0038` (`god-of-all-gods`) via `keep_hyphens`.
- Preserving printed Ch. XXIV ending lacuna on `p0238` (p. 216: “with unready hands and an unprepared” with no final noun or stop) as printed and documenting it in `notes_on_text`.
- Crop-verified 16 unmistakable printer’s errors marked with `[[corr printed|corrected]]`: `p0033` `irregula`→`irregular`, `p0037` `dias`→`dais`, `p0039` `3a`→`3d`, `p0041` `production`→`production.`, `p0060` `preached.`→`preached.”`, `p0070` `Moreland`→`Moreland.`, `p0071` `I—J—`→`I—I—`, `p0116` `bedbugs..`→`bedbugs.`, `p0118` `‘Mr.`→`“Mr.`, `p0128` `More-ever,`→`Moreover,`, `p0157` `fauteul`→`fauteuil`, `p0166` `You`→`“You`, `p0206` `admired`→`admired.`, `p0257` `bride.`→`bride,`, `p0262` `Nig t`→`Night`, `p0288` `mornin`→`morning.`.
- Additional scan-verified fixes: `p0048` small caps `(F<sc>or</sc> M<sc>en</sc> O<sc>nly</sc>.)`, `p0065` curly quotes in image alt, `p0078` period restored (`class.”` confirmed on zoomed crop over judge’s misread speck), `p0107` added missing `[[cont]]` (flush-left continuation of `p0106` `said,`), `p0169` `Preacher-man` (line-break compound), `p0310` inline epigraph attribution `despair.—<i>President Patton.</i>`, `p0314` roman `The` in `(2) The <i>evolutionary view</i>,`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-06 | Gemini Pro | 26 (`p0008`–`p0025`, `p0027`–`p0029`, `p0033`–`p0037`) | Direct visual drafting; recitation filter hit on `p0026`, `p0030`–`p0032`, `p0038`+ |
| Draft (fallback) | 2026-12-06 | Tesseract + Gemini Pro | 293 (+ 3 confirmed blank versos `p0134`, `p0232`, `p0300`) | 6 Pro JSONL correction chunks (`ocr_fallback.py`), 0 skipped patches; 322/322 complete & normalized |
| Second pass | 2026-12-06 | Gemini Flash | 322 (13 batches) | 17 corrections applied, 0 skipped, 0 length outliers, 0 `[[cont]]` changes; all 6 unjudged inline-markup edits verified on scans (0 restorations) |
| Blind judge | 2026-12-06 | Gemini Pro | 7 spots on 7 pages | `verified: 5, draft: 2`; all 7 spots + `judge/report.txt` checked on zoomed crops (`p0078` restored `.` over judge’s speck-read `,`; `p0169` `Preacher-man`) |
| Stage 4 QA | 2026-12-06 | Main session (`bluegrass`) | 322 leaves (87,883 reading words / 88,291 total) | `worddiff.py` vs `_djvu.txt`: 0 dropped lines/words; corpus OOV + paragraph-end + quote-balance sweeps + 22 zoomed crops; all 6 footnote pages & front matter spot-read; HTML preview (`index.html`, `01.html`–`40.html`) verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-06 | `preflight PASS: bluegrass-and-wattle-bayne v1 — 0 to fix, 0 waived; to look at: hyphen-joins 10, contents 1, rare-forms 41, serial-commas 3, missing-stop 2 — tools@76bb943a 2026-12-06` | Corpus periodic audit (per-book retired 2026-12-06) | First publication; `epubcheck` 0/0/0, ODT OK; `cover.jpg` is front cover (`--kind cover`) |
