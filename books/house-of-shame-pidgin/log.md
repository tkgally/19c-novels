# The House of Shame — Charles Felton Pidgin (1912)

IA: `houseofshamenove00pidg` (The Library of Congress; 258 leaves, 300 ppi `_jp2.zip`).
Eligibility: re-checked 2026-12-23: original English novel published in 1912 (New York: The Cosmopolitan Press; Charles Felton Pidgin, 1844–1923, died >70 years ago). Complete LoC scan with `_jp2.zip`. Not in Project Gutenberg, Standard Ebooks, English Wikisource, or Faded Page; no post-1914 print edition found.

## Status
Stage reached: Stage 4 complete — READY TO PUBLISH (preflight PASS, 0 to fix, 0 waived; worddiff 0 dropped; HTML preview inspected) | Next step: `@coordinator` publication (`publish.py`, `carousel.py add house-of-shame-pidgin --kind cover`).

## Page map
- `p0000` colour card (`hidden_leaves`)
- `p0001` front cover (burgundy cloth with gold stamped title and author; extracted `--full` colour and cropped to `images/cover.jpg`)
- `p0002` front pastedown with Library of Congress bookplate
- `p0003`–`p0004` blank front flyleaf
- `p0005` half-title (`THE HOUSE OF SHAME`)
- `p0006` blank verso
- `p0007` title page (`The House of Shame / A NOVEL / … / BY CHARLES FELTON PIDGIN / NEW YORK / THE COSMOPOLITAN PRESS / 1912`)
- `p0008` copyright verso (`Copyright, 1912, by The Cosmopolitan Press`, library pencil/stamp omitted)
- `p0009` dedication (to the memory of Harriett Beecher Stowe, quoting *Uncle Tom’s Cabin*, signed `Chas. Felton Pidgin`)
- `p0010` blank verso
- `p0011`–`p0014` Preface (4 unnumbered pages, ending with `PROPOSED AMENDMENT` signed `C. F. P.` / `Winthrop, Mass.,`)
- `p0015`–`p0016` Contents (Chapters I–XXXIII, pp. 11–242)
- `p0017`–`p0250` body text, printed pp. 11–244 (offset: `leaf - 6 = printed page`), 33 chapters:
  - Ch. I `p0017` (11), Ch. II `p0028` (22), Ch. III `p0036` (30), Ch. IV `p0048` (42), Ch. V `p0055` (49), Ch. VI `p0060` (54), Ch. VII `p0067` (61), Ch. VIII `p0073` (67), Ch. IX `p0079` (73), Ch. X `p0090` (84), Ch. XI `p0095` (89), Ch. XII `p0102` (96), Ch. XIII `p0112` (106), Ch. XIV `p0122` (116), Ch. XV `p0127` (121), Ch. XVI `p0135` (129), Ch. XVII `p0142` (136), Ch. XVIII `p0150` (144), Ch. XIX `p0155` (149), Ch. XX `p0164` (158), Ch. XXI `p0175` (169), Ch. XXII `p0180` (174), Ch. XXIII `p0190` (184), Ch. XXIV `p0198` (192), Ch. XXV `p0203` (197), Ch. XXVI `p0210` (204), Ch. XXVII `p0215` (209), Ch. XXVIII `p0219` (213), Ch. XXIX `p0230` (224), Ch. XXX `p0236` (230), Ch. XXXI `p0239` (233), Ch. XXXII `p0243` (237), Ch. XXXIII `p0248` (242), ending cleanly on `p0250` (244) with `THE END`.
- `p0251`–`p0255` blank rear flyleaves (`p0252` has LoC `DEC 28 1912` receipt stamp)
- `p0256` rear pastedown with LoC barcode
- `p0257` rear cover with colour card (`hidden_leaves`)

Scan check: all 7 contact sheets (`sheet-01.jpg`..`sheet-07.jpg`), full-volume pixel-extent/margin/brightness scan, `_scandata.xml` pagination check (0 jumps, 0 missing/duplicated leaves), and 17 full-size leaves (`p0001`, `p0007`–`p0009`, `p0011`, `p0014`–`p0017`, `p0036`, `p0064`, `p0136`, `p0163`, `p0180`, `p0199`, `p0248`, `p0250`) checked 2026-12-23; problems: none.

Drive cache: uploaded 7 zip parts (`pages-001.zip`..`pages-007.zip`, 51.9 MB) to Drive folder `house-of-shame-pidgin` (`1N6FcLIMpwpEKrIEfBZ14tV3uV4Pniu4k`).

## Decisions
- Transcribed leaf range: `5-250` (246 leaves: half-title through `THE END`; 43,322 compiled reading words / 44,816 `worddiff` tokens).
- No interior illustrations, plates, head-pieces, or tail-pieces; only `images/cover.jpg` cropped from full-size colour `p0001`.
- Chapter openings use a two-line drop cap followed by FULL CAPITALS (`MADISON BRIANT`, `FRANKLIN BRIANT`, `WHEN`, `FLORA`), not small capitals; transcribe in full capitals per `notes/lessons.md`.
- Preserve comma–em-dash (`,—`), `Harriett` on the dedication leaf (`p0009`), blackletter name as plain text, `portiere` (`p0037`) alongside `portière` (`p0186`), `Prex.` and `’postles` (`p0129`), `<i>nol. pros.</i>` (`p0233`), reverential `His` (`p0070`, `p0241`), and printed Contents entry `The Lapse of Time` (`p0015`) vs. chapter subtitle `A Lapse of Time` (`p0175`), all confirmed on magnified scan crops.
- Recitation fallback (`tools/ocr_fallback.py`, local Tesseract + Gemini Pro JSONL corrections) used on 174 leaves: `p0012`–`p0014`, `p0017`–`p0029`, `p0045`–`p0054`, `p0070`–`p0079`, `p0105`–`p0129`, `p0135`–`p0139`, `p0143`–`p0250` (0 skipped patches; documented in `book.json` `notes_on_text`).
- `keep_hyphens`: `["p0157"]` (`right-|minded`).
- Manual scan-verified edits in `pages/`:
  - `p0009`: moved `[[right]] <sc>Chas. Felton Pidgin</sc>` outside the Stowe `<blockquote>` (signature of the dedication).
  - `p0012`: removed duplicate `# Preface` (running head on Preface p. 2, verified against `p0011`–`p0014`).
  - `p0197`: restored `<i>her</i>` erroneously stripped by Flash (verified on `p0197.jpg`).
  - Two unmistakable printer’s errors marked with `[[corr]]` after magnified crop inspection: `p0046` `[[corr surorundings|surroundings]]` and `p0221` `[[corr him?”|him?]]`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Prep & Scan QA | 2026-12-23 | — | 0–257 (258 leaves) | Clean LoC scan, 7 Drive parts uploaded, 10 draft batches prepared for `5-250` |
| Draft (direct) | 2026-12-23 | Gemini Pro | 72 leaves (`p0005`–`p0011`, `p0015`–`p0016`, `p0030`–`p0044`, `p0055`–`p0069`, `p0080`–`p0104`, `p0130`–`p0134`, `p0140`–`p0142`) | Remaining 174 leaves hit recitation filter / fast-bailed |
| Draft (OCR fallback) | 2026-12-23 | Tesseract + Gemini Pro | 174 leaves (`p0012`–`p0014`, `p0017`–`p0029`, `p0045`–`p0054`, `p0070`–`p0079`, `p0105`–`p0129`, `p0135`–`p0139`, `p0143`–`p0250`) | `ocr_fallback.py apply`: 174/174 applied with 0 skipped patches; `check-draft`: 246/246 complete; `normalize.py`: 15 files updated; 0 folio mismatches |
| Second pass | 2026-12-23 | Gemini Flash | 246 leaves (`p0005`–`p0250`) | `apply-verify`: 246/246 written, 4 edits applied (1 words, 3 markup), 0 skipped; `p0121` `[[cont]]` & `p0203` subtitle confirmed on scan, `p0197` false italic removal reverted |
| Blind judge | 2026-12-23 | Gemini Pro | 1 spot (`p0012`) | 1/1 draft (blind judge did not see `p0011`–`p0014`; verified `PREFACE` on `p0012` is a running head and removed in `pages/p0012.txt`) |
| Verification & Preflight | 2026-12-23 | — | 246 leaves | `worddiff`: 0 dropped words/lines (`djvu=46002 ours=44816`, 4 flagged items all running heads); 9 magnified crops + 12 special-page scans checked; 2 `[[corr]]`; `keep_hyphens: ["p0157"]`; HTML preview inspected; `preflight.py` PASS (`0 to fix, 0 waived`, epubcheck 0/0/0, ODT PDF OK) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | `preflight PASS: house-of-shame-pidgin v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, contents 1, accents 1, rare-forms 1, missing-stop 2, lowercase-after-stop 2, catchwords 1 — tools@f7b57e96c 2026-12-23` | — | First publication (ready) |
