# Ernest Grey; or, The Sins of Society — Maria Maxwell (1855)

IA: `ernestgreyorsins00maxwiala` (University of California Libraries / UCLA, 400 ppi; 370 leaves: `p0001`–`p0366`, `p0368`–`p0371`).
Eligibility: re-checked 2026-12-28: original English-language novel published 1855 in New York by T. W. Strong (1 vol., 335 pp., 6 wood engravings by John McLenan, Wright II 1685). Complete 400 ppi UCLA/CDL scan with `_jp2.zip`. Confirmed absent from Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, and A Celebration of Women Writers; no post-1914 non-POD print edition found (only Forgotten Books / Palala POD scan replicas). Author and illustrator assumed died >70 years ago (<1914).

## Status
Stage reached: **published** v1 (2026-12-28; 337th novel; carousel `site/carousel/ernest-grey-maxwell.jpg` 300×428 `--kind title`).

## Page map
- `p0001`: front cover (blind-stamped cloth board, no readable title)
- `p0002`: front pastedown (UCLA library bookplate/stamp)
- `p0003`: front flyleaf (owner’s stamp)
- `p0004`–`p0007`: blank endpapers/flyleaves
- `p0008`: frontispiece plate (“Drawing a bowie knife from his belt he plunged it into his side.”, M’Lenan / D.C.H.)
- `p0009`–`p0010`: blank (verso of frontispiece; blank recto)
- `p0011`: illustrated engraved title page (“Ernest Grey; or The Sins of Society. A Tale of New York Life. By Maria Maxwell.”, M’Lenan / D.C.H.) — also used for `images/cover.jpg`
- `p0012`: blank verso of engraved title
- `p0013`: printed title page (`ERNEST GREY; OR, THE SINS OF SOCIETY. A Story of New York Life. BY MARIA MAXWELL. WITH SIX FINE ILLUSTRATIONS, BY M'LENAN. NEW YORK: PUBLISHED BY T. W. STRONG, 98 NASSAU STREET. 1855.`)
- `p0014`: copyright verso (Entered 1855 by Thomas W. Strong; Vincent L. Dill, Stereotyper; Adee, Printer)
- `p0015`–`p0016`: Contents (pp. `[iii]`–iv; Introduction p. 7, Chapters I–XXXV pp. 9–335)
- `p0017`–`p0019`: Introduction (pp. `[v]`–vii; note Contents lists p. 7, printed folio on `p0018` is `vi` and `p0019` is `vii`)
- `p0020`: blank verso (`[viii]`)
- `p0021`–`p0084`: Chapters I–VIII (pp. `[9]`–72; `leaf - 12 = page`)
- `p0085`: inserted plate facing p. 72/73 (““My wife and child are starving,” he added apologetically, “and I can do nothing for them.””)
- `p0086`: blank verso of plate
- `p0087`–`p0158`: Chapters VIII–XVII (pp. 73–144; `leaf - 14 = page`)
- `p0159`: inserted plate facing p. 144/145 (“She raised herself in the bed, flung her arms wildly upward, and exclaimed in accents that thrilled the hearts of her listeners, “Oh, Ernest! Ernest!””)
- `p0160`: blank verso of plate
- `p0161`–`p0232`: Chapters XVII–XXIV (pp. 145–216; `leaf - 16 = page`)
- `p0233`: inserted plate facing p. 216/217 (“He had been thrust into the common prison, where men and boys of every age had been grouped together,”)
- `p0234`: blank verso of plate
- `p0235`–`p0306`: Chapters XXIV–XXXI (pp. 217–288; `leaf - 18 = page`)
- `p0307`: inserted plate facing p. 288/289 (“In sleep, his life lay spread before him like a map.”)
- `p0308`: blank verso of plate
- `p0309`–`p0355`: Chapters XXXI–XXXV (pp. 289–335; `leaf - 20 = page`; ends `THE END.` on p. 335)
- `p0356`–`p0365`: blank rear endpapers (UCLA barcode on `p0365`)
- `p0366`: back cover
- `p0368`–`p0371`: colour cards and blank rear scans (`p0367` absent from IA JP2 archive)

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`), PIL pixel-extent height scan across all 370 leaves, and 14 full-size leaves (`p0008`, `p0011`, `p0013`, `p0014`, `p0015`, `p0017`, `p0021`, `p0085`, `p0159`, `p0161`, `p0233`, `p0250`, `p0307`, `p0355`) checked 2026-12-28; problems: none (all 335 text pages and all 6 M’Lenan plates present, sharp, unclipped, continuous pagination; minor light pencil marks on `p0013` title page border do not obscure text; `p0011` illustrated engraved title page is clean and used for `images/cover.jpg`).
Drive cache: 11 zip parts (84.1 MB) uploaded to `19C Novels/ernest-grey-maxwell` (`1t1LNmEKYWFjscQrxxvd2twDj1ZVY-gMy`).

## Decisions
- Transcription range: `p0008`–`p0355` (348 leaves: frontispiece, illustrated title, printed title, copyright, contents, introduction, Chapters I–XXXV + 4 interior plates; omitting outer boards/endpapers `p0001`–`p0007` and `p0356`–`p0371`).
- Cover image: `images/cover.jpg` cropped from full-size `p0011` (clean M’Lenan illustrated engraved title page with clearly readable title and author; cloth board `p0001` has no title and `p0013` printed title has pencil border scribbles). Carousel `--kind title`.
- All 6 M’Lenan wood engravings cropped from full-size leaves into `images/` (`p0008-1.jpg`, `p0011-1.jpg`, `p0085-1.jpg`, `p0159-1.jpg`, `p0233-1.jpg`, `p0307-1.jpg`) and visually verified with `view_file`.
- Recitation filter: direct Pro drafting succeeded on 9 leaves (`p0008`–`p0015`, `p0063`) and hit recitation blocks on body text (`p0016`–`p0017`, `p0058`–`p0062`, `p0064`–`p0065`); the remaining 339 leaves (`p0016`–`p0062`, `p0064`–`p0355`) were drafted via `ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + Pro JSONL corrections, 0 skipped patches).
- Stage 3 review & crop verification: inspected all 16 unjudged Flash markup/`[[cont]]` changes on magnified scan crops (reverted 15 Flash false-positive italic/`[[cont]]` edits; kept `p0063` `A<sc>s</sc>`). Blind Pro judge resolved 40 spots on 38 pages (`33 draft / 7 verified`); inspected every `judge/report.txt` item, every `preflight.py` observe item, and all 5 `@verifier` spots on magnified scan crops: fixed `p0112` `nours` -> `hours` (worn `h` ascender) and `p0220` `so.low` -> `so low` (paper speck); confirmed `p0350` `of an affecting` is a faint-topped `n` with flat bottom serifs (not `au`); removed invalid `[[cont]]` after `<verse>` on `p0082` and `p0113`; added `keep_hyphens: ["p0168"]` (`back-ground`); marked 42 scan-confirmed original printer’s errors with `[[corr printed|corrected]]`.
- Worddiff check against `ernestgreyorsins00maxwiala_djvu.txt`: 0 dropped lines/sentences (all 15 flagged items were running heads, library stamp, or plate OCR noise).
- Preview HTML visual check: rendered to `/tmp/novels/ernest-grey-maxwell/preview` and visually verified headless Chrome screenshots of `index.html`, title page + frontispiece + engraved title (`01.html`), Chapter I (`03.html`), and Chapter VIII (`10.html`), plus verified all 6 `<figure>` tags.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-28 | Gemini Pro | 9 (`p0008`–`p0015`, `p0063`) | Fast-bailed after 2 consecutive recitation blocks on body text |
| Draft (fallback) | 2026-12-28 | Tesseract + Gemini Pro JSONL | 339 (`p0016`–`p0062`, `p0064`–`p0355`) | 7 batches (`fb-01`–`fb-07`), 0 skipped patches; 348/348 complete |
| Verify | 2026-12-28 | Gemini Flash (`gemini-3.8-flash-tiered`) | 348 (`p0008`–`p0355`) | 14 batches in 5-page groups, 61 corrections applied, 0 skipped |
| Judge | 2026-12-28 | Gemini Pro (blind) | 38 (40 spots) | 33 draft / 7 verified; all report items + 16 unjudged markup items + preflight observe items verified on magnified crops |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-28 | `preflight PASS: ernest-grey-maxwell v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, joins 1, quote-balance 7, contents 11, accents 1, rare-forms 1, serial-commas 7, missing-stop 1, catchwords 1 — tools@da1eb5df6 2026-12-28` | pending periodic corpus audit | Published v1 (337th novel); 69,128 reading words (69,511 total), 37 reading divisions (Title Page + Introduction + Ch. I–XXXV), 6 M’Lenan wood engravings, 42 `[[corr]]` printer’s errors; `epubcheck` 0/0/0, LibreOffice ODT OK |
