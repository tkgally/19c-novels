# A Banker of Bankersville — Maurice Thompson (1886)

IA: `bankerofbankersv00thom` (The Library of Congress; 330 leaves, 300 ppi).
Eligibility: re-checked 2026-12-27 (vetted 2026-12-26 in `data/queue.json`): 1886 original English novel by Maurice Thompson (1844–1901), complete 300 ppi Library of Congress scan with `_jp2.zip`, no free digital reading edition elsewhere (PG, Standard Ebooks, Wikisource, Faded Page, Penn OBP checked), no post-1914 print edition.

## Status
Stage reached: Published v1 (book #326) | Next step: complete

## Page map
- `p0000` colour card & plain library front cover (hidden)
- `p0001`–`p0004` front endpaper, LC bookplate (`PZ3 / T376B`), blank flyleaves
- `p0005` title page (`A` / `BANKER OF BANKERSVILLE` / `A NOVEL` / `BY` / `MAURICE THOMPSON` ... `CASSELL & COMPANY, LIMITED` / `739 & 741 BROADWAY, NEW YORK`)
- `p0006` copyright & printer verso (`Copyright, 1886, By O. M. Dunham.` / `Press of W. L. Mershon & Co., Rahway, N. J.`)
- `p0007` dedication (to Honorable D. W. Voorhees)
- `p0008` blank verso
- `p0009` Chapter I (p. [9], drop-head `A BANKER OF BANKERSVILLE.`)
- `p0022` Chapter II · `p0042` Chapter III · `p0057` Chapter IV · `p0068` Chapter V · `p0087` Chapter VI · `p0106` Chapter VII · `p0121` Chapter VIII · `p0132` Chapter IX · `p0144` Chapter X · `p0157` Chapter XI · `p0173` Chapter XII · `p0186` Chapter XIII · `p0199` Chapter XIV · `p0213` Chapter XV · `p0228` Chapter XVI · `p0243` Chapter XVII · `p0261` Chapter XVIII · `p0275` Chapter XIX · `p0288` Chapter XX · `p0303` Chapter XXI · `p0314` Chapter XXII
- `p0323` final text page (p. 323, `THE END.`)
- `p0324`–`p0327` blank rear flyleaves (faint LC stamp on `p0324`)
- `p0328` rear pastedown (LC barcode) · `p0329` rear library cover & colour card (hidden)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), automated Pillow width/ink-extent scan across all 330 leaves, and 14 full-size leaves (`p0005`, `p0006`, `p0007`, `p0009`, `p0057`, `p0121`, `p0175`, `p0213`, `p0227`, `p0251`, `p0275`, `p0314`, `p0323`, plus full-colour `p0005`) checked 2026-12-27; problems: none. Leaf numbers match printed page numbers 1-to-1 from p. 9 (`p0009`) to p. 323 (`p0323`), zero gaps, zero clipped text, zero torn corners, zero illustrations or ornaments.

## Decisions
- Cover image (`images/cover.jpg`): cropped from full-colour title page `p0005` (plain dark LC library binding on `p0000` has no readable title). Recommended carousel `--kind title`.
- Chapter openings: bare Roman numerals (`I.` through `XXII.`), with drop-cap initial followed by ALL CAPITALS (`MRS. NORA O’SLAUGHTERY,`, `MILFORD`, `IN`, `WHEN`, `THE`, etc.) — transcribed in ALL CAPITALS (not `<sc>`), per `notes/lessons.md`.
- Transcription range: `p0005-p0323` (319 leaves; `p0008` is blank; 73,522 words in page files).
- Recitation filter fallback: direct Pro drafting passed on front matter `p0005`–`p0008` (4 pages) and fast-bailed on all three tested body batches (`p0009`–`p0010`, `p0030`–`p0035`, `p0055`–`p0056`). All 315 body pages (`p0009`–`p0323`) were routed cleanly through `tools/ocr_fallback.py` (`OMP_THREAD_LIMIT=1` Tesseract + Gemini Pro JSONL corrections against scans), with 0 skipped patches.
- Stage 3 Flash markup & judge crop audit: inspected ALL unjudged Flash edits (`p0023` `[[cont]]` removal was wrong -> restored; `p0062` `<i>aplomb</i>` and `p0294` `<i>does</i>` italic removals were wrong -> restored; `p0141` `<i>News</i>,` verified right; `p0084` skipped `flat--it` already normalized to `—`). Inspected all 22 `judge/report.txt` items on 2.5×–4× crops: fixed `p0032` (`able. to` -> `able to`, faint floating ink speck); `p0009` (`impos- / possible`) and `p0079` (`piece. of`) confirmed on 2×–4× crops as genuine printed compositor errors and marked with `[[corr]]` in Stage 4.
- Stage 4 observe lists, `worddiff.py`, verifier findings, and special-page spot-reads:
  - `worddiff.py` against `bankerofbankersv00thom_djvu.txt`: 59 flagged chunks — 100% running heads (`a banker of bankersville`) or cover noise; 0 dropped lines, sentences, or words.
  - All `rare-forms`, `accents`, `lowercase-after-stop`, `missing-stop`, `verse-joins`, `hyphen-joins`, comma-ending paragraphs, single-end-quote dialogue lines, front matter (`p0005`–`p0007`), verse (`p0080`, `p0128`, `p0250`–`p0251`, `p0274`), and letters (`p0142`, `p0149`–`p0150`) verified on scans / 2.5×–4× crops.
  - Marked 17 unmistakable printed typos with `[[corr]]` after crop verification: `p0009` (`impospossible`→`impossible`, line-break stutter `impos- / possible`), `p0013` (`rallying ing`→`rallying`, line-break stutter `rallying / ing`), `p0035` (`qnite`→`quite`), `p0056` (`laugh,`→`laugh.`), `p0059` (`stàte`→`state`), `p0079` (`piece.`→`piece`, stray baseline period confirmed on 4× crop), `p0084` (`hope?’`→`hope?”` and `having.`→`having`), `p0087` (`matured-into`→`matured into`), `p0101` (`regard,”`→`regard.”`), `p0128` (`one,”`→`one.”`), `p0168` (`supposc`→`suppose`), `p0171` (`least?`→`least?”`), `p0219` (`now.’`→`now.”`), `p0232` (`just,”`→`just.”`), `p0248` (`gloomly`→`gloomy`), `p0289` (`subsides,`→`subsides.`).
  - Split `p0005` title line `A` and `BANKER OF BANKERSVILLE` onto two `[[center]]` lines per scan and `notes/lessons.md`. Restored slipped line-end comma on `p0080` (`content,`). Removed `[[cont]]` from `p0251` stanza 3 opening. Added `keep_hyphens` for `p0133` (`matter-of-fact`) and `p0149` (`free-lance`).
  - Rendered HTML preview verified cleanly (`index.html`, `01.html` Title Page, `02.html` Dedication, `03.html` Ch. I, `19.html` verse across `p0250`–`p0251`, `24.html` `THE END.`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-27 | Gemini Pro (`gemini-4-neon-high`) | 4 (`p0005`–`p0008`) | Front matter; body fast-bailed on recitation blocks (`p0009`–`p0010`, `p0030`–`p0035`, `p0055`–`p0056`). |
| Draft (fallback) | 2026-12-27 | Tesseract + Gemini Pro (`gemini-4-neon-high`) | 315 (`p0009`–`p0323`) | `ocr_fallback.py` JSONL corrections across 13 batches; 0 skipped patches, 0 leftover running heads, 22/22 chapters clean. |
| Second pass | 2026-12-27 | Gemini Flash (`gemini-3.8-flash-tiered`) | 319 (`p0005`–`p0323`) | Strict 5-page groups across 13 batches; 29 edits applied (9 words, 5 markup, 15 punctuation), 1 skipped (`p0084`), 0 length outliers. |
| Blind judge | 2026-12-27 | Gemini Pro (`gemini-4-neon-high`) | 22 (24 spots) | `draft`: 19, `verified`: 5. All 22 report items + all 4 unjudged Flash edits checked on 2.5×–4× scan crops. |
| Stage 4 & Preflight | 2026-12-27 | Main worker (`gemini-4-neon-high`) | 319 | `worddiff.py` 0 drops; all observe lists + verifier findings confirmed on crops; 17 `[[corr]]`; `preflight.py` PASS (`0 to fix`, `0 waived`, `epubcheck` 0/0/0, LibreOffice ODT OK). |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-27 | `preflight PASS: banker-of-bankersville-thompson v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, accents 1, rare-forms 11, serial-commas 6, missing-stop 1 — tools@9eb15a48c 2026-12-27` | — | Verified by `@verifier`; published as book #326; carousel `--kind title` |
