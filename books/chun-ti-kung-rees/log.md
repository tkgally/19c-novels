# Chun Ti-kung: His Life and Adventures — Claude A. Rees (1896)

IA: `chuntikunghislif00rees` (The Library of Congress; 300 ppi; 270 leaves).
Eligibility: re-checked 2026-12-09: qualifies under all five rules (1896 Dodd, Mead and Company New York edition, `1700 <= 1896 <= 1913`; complete 300 ppi Library of Congress `_jp2.zip` scan; no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, or Google search; no post-1914 trade or scholarly print edition — only 1896/1897 originals and HardPress/Palala/etc. POD scan replicas; published before 1914, Rule 5 met).

## Status
Stage reached: Stage 4 (magnified crop QA, worddiff completeness check, book.json, HTML preview, and pure-Python preflight complete; 0 to fix) | Next step: Stage 5 (full preflight with epubcheck/LibreOffice and publication by coordinator).

## Page map
- `p0000` colour card (`hidden_leaves: [0, 269]`)
- `p0001` front cover (plain dark cloth library rebinding, no lettering; not transcribed)
- `p0002` Library of Congress bookplate (`LIBRARY OF CONGRESS. ...`) (not transcribed)
- `p0003`–`p0004` blank flyleaf and verso (not transcribed)
- `p0005` half-title (`Chun Ti-kung`)
- `p0006` blank verso (`[[blank]]`)
- `p0007` title page (`Chun Ti-kung / His Life and Adventures / A Novel / By / Claude A. Rees / NEW YORK / DODD, MEAD AND COMPANY / 1896`; LC copyright stamp `NOV 9 1896` and shelfmark `61106-B2-1` in lower right -> cropped for `images/cover.jpg`)
- `p0008` copyright verso (`COPYRIGHT, 1896, / BY / DODD, MEAD AND COMPANY.`; pencil LC call number `PZ3 / .R256C`)
- `p0009`–`p0010` `CONTENTS` (pp. `[v]`–`vi`: `PART I`, Chapters I–XVII pp. 3–130; `PART II`, Chapters I–XII pp. 139–252)
- `p0011` Part I half-title (`PART I`, unnumbered p. `[1]`)
- `p0012` blank verso (`[[blank]]`, unnumbered p. `[2]`)
- `p0013`–`p0145` Part I, Chapters I–XVII (pp. `3`–`135`, continuous with zero gaps; `p0013` prints `PART I / CHAPTER I / THE ANCESTRAL COFFIN-SHOP` with bottom folio `3`)
- `p0146` blank verso (`[[blank]]`, unnumbered p. `[136]`)
- `p0147` Part II half-title (`PART II`, unnumbered p. `[137]`)
- `p0148` blank verso (`[[blank]]`, unnumbered p. `[138]`)
- `p0149`–`p0264` Part II, Chapters I–XII (pp. `139`–`254`, continuous with zero gaps; `p0149` prints `PART II / CHAPTER I / AN ENGLISH MAID` with bottom folio `139`; `p0264` p. 254 ends cleanly with `THE END.`)
- `p0265`–`p0267` blank rear flyleaves (not transcribed)
- `p0268` rear cover / endpaper with Library of Congress barcode `00022883781` (not transcribed)
- `p0269` rear colour card (`hidden_leaves: [0, 269]`)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), 23 full-size leaves (`p0001`, `p0005`, `p0007`–`p0011`, `p0013`, `p0034`, `p0035`, `p0037`, `p0038`, `p0050`, `p0067`, `p0068`, `p0100`, `p0142`, `p0145`, `p0147`, `p0149`, `p0172`, `p0189`, `p0200`, `p0205`, `p0263`, `p0264`, `p0268`), and a PIL pixel-extent / text-height scan across all 249 printed body leaves (`p0013`–`p0264` excl. `p0146`–`p0148`) inspected 2026-12-09. `scandata.xml` confirms continuous pagination pp. `3`–`254` (`p0013`–`p0264`, offset `printed_page = leaf_num - 10`, zero gaps, zero duplicates, zero internal Delete leaves). All 25 short-bottom flags correspond exactly to chapter endings, end of Part I (`p0145`), and `THE END.` (`p0264`); all 29 chapter openings match printed Contents (`p0009`–`p0010`) to the exact page number; zero narrow-width or clipped leaves. Problems: none.

Drive cache: 9 zip parts (62.8 MB) uploaded 2026-12-09 into subfolder `chun-ti-kung-rees` (`1MqTyDAEK4IIk4yrMMUh74vS_rLYyUyUn`) inside “19C Novels”; all 9 `drive_id`s saved in `wip/chun-ti-kung-rees/source.json`.

## Decisions
- Cover image (`images/cover.jpg`) cropped from full-colour title page `p0007` because the front cover (`p0001`) is a plain untitled library cloth binding.
- No illustrations, frontispiece, headpieces, tailpieces, or printer’s ornaments appear anywhere in the volume.
- Transcription range: `p0005`–`p0264` (260 leaves: 256 printed leaves + 4 blank versos `p0006`, `p0012`, `p0146`, `p0148`).
- Typography notes for drafting: chapter openings use true small capitals with a full-cap initial (indented, no drop cap; e.g., `C<sc>hun</sc> T<sc>i-kung’s</sc>`, `J<sc>ohn</sc> S<sc>carth</sc>`, `T<sc>he</sc>`; Part II Ch. XI `p0253` prints roman `As`, preserved as printed); bottom-centered folios on chapter-opening pages (`3`, `12`, …, `252`), top running heads (`CHUN TI-KUNG` on versos, chapter title on rectos) on all other body pages; embedded verse (`p0034`, all roman), an itemized `$35` bill (`p0037`), footnotes (`p0065`, `p0068`, `p0189`), set-off letters (`p0167`–`p0168`), and British spellings (`honour`, `favour`, `colour`, `travelling`, `whilst`, `to-morrow`, `almanack`, `filagree`) plus romanized Chinese and pidgin terms (`Tao-tai`, `fengshuy`, `samshu`, `amahs`, `Pa-li Kiao`, `bunding`, `taels`, `shamping`, `Iseng`).
- Recitation fallback: 249 printed body leaves (`p0013`–`p0145`, `p0149`–`p0264`) drafted via `tools/ocr_fallback.py` (local `tesseract` + Gemini Pro visual JSONL corrections); 11 front/blank/part leaves (`p0005`–`p0012`, `p0146`–`p0148`) drafted directly.
- Stage 4 magnified 3x crop verification resolved all 8 judged spots and unjudged edits:
  - Fixed 3 blind-judge misreads: `p0008` `DODD.` → `DODD,` (matches comma glyph in `COPYRIGHT, 1896,`); `p0055` `prompttitude` → `promptitude` (single `t` on 3x crop); `p0059` `Dy` → `by` (damaged-ascender lowercase `b`, not capital `D`).
  - Omitted repeated drop-head `PART I` above `# Chapter I` on `p0013` (matching `p0149`) so it does not leak into the `Part I` divider page.
  - Confirmed on crops: `p0056` `disturbance.` (period), `p0057` `[[cont]]` removal (indented new paragraph), `p0069` paragraph break before `As after events proved`, `p0153` `hand-shake` (line-end break matching book’s compound hyphenation), `p0202` `silk.` (period).
  - Reverted erroneous Flash italic additions on `p0034` (`He replied—` and third verse are roman on scan); fixed `L<sc>ady</sc>` → `lady` inside `<sc>` on `p0167` (`M<sc>ost gracious lady</sc> N<sc>ellie</sc>`); removed 6 stray leader-dot periods on printed Contents (`p0009`–`p0010`); standardized title-case subtitles on `p0059` (`A Son to Worship at His Grave`) and `p0071` (`The Tao-tai Tells Tales`).
  - Marked 4 confirmed 1896 printer’s errors with `[[corr]]`: `p0025` `[[corr destination,|destination.]]` (comma before new indented paragraph on `p0026`), `p0110` `[[corr new|few]]`, `p0114` `[[corr relace|replace]]`, `p0256` `[[corr delirum|delirium]]`. Preserved proper name `Iseng` (`p0045`), `ladrâo` (`p0068` fn 1), `bunding` (`p0073`), `pièces de resistance` (`p0074`), `taels` (`p0127`), `th` (`p0155`), `tête-à-tête` (`p0160`), and `sub-prefect` (`p0185`) verbatim per `notes/style.md`.
  - Added `"keep_hyphens": ["p0025", "p0097", "p0264"]` (`well-directed`, `Tao-tai`, `blue-painted`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (Fetch & check) | 2026-12-09 | main | 270 leaves | IA `chuntikunghislif00rees`; Drive cache 9 parts; `cover.jpg` cropped from `p0007` |
| Stage 2 (Draft) | 2026-12-09 | gemini-pro + `ocr_fallback.py` | 260 (`p0005`–`p0264`) | 11 direct + 249 `ocr_fallback.py` (`p0013`–`p0145`, `p0149`–`p0264`); normalized |
| Stage 3 (Verify & judge) | 2026-12-09 | gemini-flash / gemini-pro | 260 / 8 spots | 13 draft-vs-verify diffs (8 judged spots: 1 draft, 7 verified; 5 unjudged markup/spacing/paragraph edits) |
| Stage 4 (QA & preview) | 2026-12-09 | qa-chunti | 260 | 3x crops checked on all 8 judged spots + unjudged edits + observe lists; `worddiff.py` 0 dropped lines/words (even at `--min-net 3`); 4 `[[corr]]`; HTML preview built & verified; `preflight.py --skip-epubcheck --skip-odt`: `0 to fix` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-09 | preflight PASS: chun-ti-kung-rees v1 — 0 to fix, 0 waived — tools@8e0c5483 2026-12-09 | corpus audits | First publication (114th novel; China & England) |
