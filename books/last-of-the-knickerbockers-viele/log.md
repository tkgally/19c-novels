# The Last of the Knickerbockers — Herman Knickerbocker Vielé (1901)

IA: `lastofknickerboc00viel` (Fisher - University of Toronto; 2024 scan; 378 leaves; `hidden_leaves`: `[0, 377]`).
Drive cache: folder `1Tz4Eg4cjpVwErYO49dLXEto_ZH8iF1jp` (9 zip parts, 67.8 MB; all 9 part IDs verified against Drive).
Eligibility: checked 2026-12-07 (Rule 1: complete 1-vol. scan with `_jp2.zip`, 0 pagination gaps, 0 physical defects; Rule 2: original American novel in English, 1901; Rule 3: no free digital reading edition; Rule 4: no post-1914 non-POD print edition; Rule 5: author 1856–1908, died >70 years ago).

## Status
Stage reached: Published v1 | Next step: —

## Page map
- `p0000`: colour card (`hidden`)
- `p0001`: front cloth cover (`images/cover.jpg`)
- `p0002`: front paste-down with Thomas Fisher Rare Book Library bookplate
- `p0003`–`p0004`: blank front free endpapers
- `p0005`: Internet Archive 2024 digitization notice
- `p0006`–`p0008`: blank flyleaves
- `p0009`: half-title (*The Last of the Knickerbockers*)
- `p0010`: blank verso
- `p0011`: title page (McLeod & Allen, 37 Melinda Street, Toronto, MDCCCCI; Herbert S. Stone & Co. vermilion emblem `images/p0011-1.jpg`)
- `p0012`: copyright verso (`COPYRIGHT, 1901, BY HERBERT S. STONE & CO.`)
- `p0013`: dedication (`à / F. V. G. / fraternellement et confraternellment / H. K. V. / Narragansett Pier, 1901`)
- `p0014`: blank verso
- `p0015`: contents (Chapters I–XXIII, pp. 1–339)
- `p0016`: blank verso
- `p0017`–`p0370`: body text, printed pp. 1–354 (exact formula `leaf = page + 16`):
  - Ch. I Silhouettes: `p0017` (p. 1)
  - Ch. II In Borderland: `p0032` (p. 16)
  - Ch. III A Dish of Olives: `p0047` (p. 31)
  - Ch. IV At the Top of the Stairs: `p0068` (p. 52)
  - Ch. V The End of a Century: `p0085` (p. 69)
  - Ch. VI Reddens Laudes Domino: `p0106` (p. 90)
  - Ch. VII The Yellow Sleigh: `p0127` (p. 111)
  - Ch. VIII In Bowerie Lane: `p0144` (p. 128)
  - Ch. IX Sterilized Milk: `p0158` (p. 142)
  - Ch. X The Black Sleigh: `p0169` (p. 153)
  - Ch. XI The Mark of the Dollar: `p0181` (p. 165)
  - Ch. XII Muffins and Alligators: `p0198` (p. 182)
  - Ch. XIII K. O. K.: `p0213` (p. 197)
  - Ch. XIV A Little Ladle: `p0224` (p. 208)
  - Ch. XV Feeding the Octopus: `p0237` (p. 221)
  - Ch. XVI Green Mint: `p0250` (p. 234)
  - Ch. XVII An Instruction in Fits: `p0264` (p. 248)
  - Ch. XVIII The Burden of Nineveh: `p0277` (p. 261)
  - Ch. XIX Mr. Nobody of Nowhere: `p0295` (p. 279)
  - Ch. XX The Generosity of Anthony (Contents prints *The Generosities of Anthony*): `p0315` (p. 299)
  - Ch. XXI At the Tomb of a Bishop: `p0325` (p. 309)
  - Ch. XXII The Market Closes Strong: `p0339` (p. 323)
  - Ch. XXIII The Last: `p0355` (p. 339) – `p0370` (p. 354)
- `p0371`: Lakeside Press colophon (`PRINTED BY R. R. DONNELLEY AND SONS COMPANY, AT THE LAKESIDE PRESS, CHICAGO, ILL.`)
- `p0372`–`p0375`: blank rear flyleaves
- `p0376`: rear cloth cover
- `p0377`: colour card (`hidden`)

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`), 23 full-size leaves (`p0001`, `p0009`–`p0018`, `p0032`, `p0035`, `p0063`, `p0115`, `p0222`, `p0275`, `p0304`, `p0352`, `p0355`, `p0367`, `p0370`, `p0371`), `scandata.xml` pagination audit, and full-volume pixel-extent/corner-darkness/duplicate scan completed 2026-12-07. Problems: none. Pagination runs continuously pp. 1–354 across `p0017`–`p0370` with 0 gaps, 0 duplicates, 0 torn corners, and 0 clipped lines.

## Decisions
- Transcription range: `p0009`–`p0371` (363 leaves, including blank versos `p0010`, `p0014`, `p0016` and Lakeside Press colophon `p0371`).
- Cover image: `images/cover.jpg` cropped from full-colour front cloth board `p0001` (600×1000, title and author clearly readable; visually re-verified in Stage 4).
- Ornament: `images/p0011-1.jpg` cropped in colour from title page `p0011` (470×589, vermilion Herbert S. Stone & Co. triangular publisher emblem; `"ornaments": ["p0011-1"]`; visually re-verified in Stage 4). No other illustrations or ornaments in the volume.
- OCR fallback: 355 leaves (`p0016`–`p0033`, `p0035`–`p0371`) hit automated recitation filtering during direct Pro drafting and were drafted via `tools/ocr_fallback.py` (Tesseract + Gemini Pro JSONL corrections against the scan, 0 skipped patches); 8 leaves (`p0009`–`p0015`, `p0034`) were drafted directly with Pro. All 355 fallback leaves are named in `book.json` `notes_on_text`.
- Judge review (11 spots on 9 pages, all 11 high): 10 confirmed on 4× crops (`p0031`, `p0083`, `p0322`, `p0364` single opening quotes; `p0111` #1–#3 uniform small caps in chimes; `p0165` printed `Judge Gansyourdt`; `p0172` 2-em dash `at——”`; `p0215` period after `he said.`); 1 overturned on 4× crop (`p0012` #1: scan prints uniform small caps `<sc>copyright, 1901, by</sc>` / `<sc>herbert s. stone & co.</sc>` with no taller initials).
- Unjudged Flash markup edits (5 checked on 3×–4× crops): 2 confirmed (`p0084` flush-left `[[cont]]`; `p0127` `[[subtitle]] <i>The</i> Yellow Sleigh`); 3 reverted (`p0089` upright roman `amusing?`; `p0315` `[[subtitle]] <i>The</i> Generosity <i>of</i> Anthony`; `p0357` italic `<i>Sun’s</i>`).
- Chapter subtitles montage (all 23 chapters checked on scan): Chs. I–IV print all-roman capitals; Chs. V–XXIII italicize articles/prepositions/conjunctions. Fixed 3 remaining subtitle italic errors (`p0085` `<i>The</i> End <i>of a</i> Century`, `p0277` `<i>The</i> Burden <i>of</i> Nineveh`, `p0325` `<i>At the</i> Tomb <i>of a</i> Bishop`). Added `book.json` division title override for `p0213` (`"Chapter XIII. K. O. K."`) so the final period is preserved in TOC.
- Printer’s errors marked `[[corr printed|corrected]]` (5 total, all verified on 4× crops):
  - `p0013`: `[[corr confraternellment|confraternellement]]` (French dedication)
  - `p0221`: `[[corr particulary|particularly]]` (line break `par- / ticulary`)
  - `p0286`: `answer.[[corr ”|]]` (stray closing double quote at end of narration)
  - `p0303`: `engagement—[[corr ”|]]` (stray closing double quote at end of indirect speech)
  - `p0360`: `like [[corr ever|every]] other day.` (caught during rendered HTML inspection, confirmed on 4× crop `p0360_ever.jpg`)
- Additional scan-verified transcription fixes in Stage 4: `p0028` removed dust-speck period in `luster of. pendant` → `luster of pendant`; `p0223` joined flush-left `Dear me! and I meant to be so tactful.` onto the preceding paragraph inside Bessie’s letter; `p0356` fixed headline small caps to `“‘W<sc>ho was the girl in gray</sc>?’”`.
- `keep_hyphens`: none (`[]` / omitted); all 17 page-break hyphens are ordinary non-compound word splits (`p0033` `dis-|creetly`, `p0042` `Caro-|line`, `p0046` `an-|swered`, `p0082` `Wande-|leer`, `p0096` `handker-|chief`, `p0117` `Ger-|man`, `p0147` `amuse-|ment`, `p0157` `grate-|ful`, `p0159` `cabi-|net`, `p0163` `ques-|tion`, `p0185` `actu-|ality`, `p0231` `gal-|lantly`, `p0248` `sug-|gesting`, `p0299` `diver-|sion`, `p0322` `over-|coat`, `p0335` `hard-|est`, `p0359` `atten-|tion`).
- `worddiff.py` completeness check (`--prefix p0`, default and `--min-net 2`): `djvu=75963`, `ours=73907`, `flagged=42` (default) / `312` (`--min-net 2`); every flagged diff inspected against `_djvu.txt` and scans — 0 real drops (all are running headers, front/back OCR noise, hyphen splits, or DjVu duplicated-line OCR artifacts on `p0272`/`p0288`/`p0310`).
- Spot-reads completed against full page scans: front matter `p0009`, `p0011`, `p0012`, `p0013`, `p0015`; all verse pages (`p0022`, `p0035`, `p0036`, `p0037`, `p0063`, `p0111`, `p0148`, `p0150`, `p0152`, `p0163`, `p0247`, `p0370`); all chime blocks (`p0111`–`p0114`, `p0117`, `p0119`); both letters (`p0221`–`p0223`, `p0274`); newsboy/headline pages (`p0347`, `p0349`, `p0356`); ending and colophon (`p0369`–`p0371`).
- Retained period/authorial spellings verified on scan: `Judge Gansyourdt` (`p0165`), `entre’acte` (`p0303`), `fob` (`p0063`), `retie` (`p0129`), `’andful` (`p0254`), `à` (`p0013`, `p0315`, `p0316`, `p0321`), and `The Generosities of Anthony` (`p0015` Contents) vs `The Generosity of Anthony` (`p0315` Ch. XX heading).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (prep, scan check, Drive cache, crops, batch prep) | 2026-12-07 | knickerbockers | p0000–p0377 (378 leaves) | Clean scan; 9 Drive parts (`1Tz4Eg4cjpVwErYO49dLXEto_ZH8iF1jp`); 15 draft batches (`p0009`–`p0371`, 363 leaves) |
| Stage 2 (Pro draft + OCR fallback) | 2026-12-07 | Gemini Pro + `ocr_fallback.py` | p0009–p0371 (363 leaves) | 8 pp. direct Pro (`p0009`–`p0015`, `p0034`); 355 pp. `ocr_fallback.py` (`p0016`–`p0033`, `p0035`–`p0371`), 0 skipped patches |
| Stage 3 (Flash verify + blind Pro judge) | 2026-12-07 | Gemini Flash + Gemini Pro | p0009–p0371 (363 leaves) | 19 Flash changes (0 skipped); 11 spots judged on 9 pp. (2 draft, 9 verified; all 11 high) |
| Stage 4 (crop inspection, worddiff, book.json, spot-reads, preflight) | 2026-12-07 | knickerbockers2 + coordinator | p0009–p0371 (363 leaves) | 1 judge overturn (`p0012`), 3 Flash markup reverts (`p0089`, `p0315`, `p0357`), 3 subtitle italic fixes (`p0085`, `p0277`, `p0325`), 3 other scan fixes (`p0028`, `p0223`, `p0356`), 5 `[[corr]]` marks (`p0013`, `p0221`, `p0286`, `p0303`, `p0360`); `worddiff` 0 real drops; full `preflight.py`: `PASS` (`0 to fix, 0 waived`, W3C `epubcheck` 0/0/0, LibreOffice ODT ok); rendered HTML (`index.html`, `01.html`, `02.html`, `03.html`, `08.html`, `25.html`) visually checked |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-07 | `preflight PASS: last-of-the-knickerbockers-viele v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, joins 1, contents 1, accents 1, rare-forms 3 — tools@0650db47 2026-12-07` | Corpus sampled audits (`data/audits.json`) | First publication (91st novel) |
