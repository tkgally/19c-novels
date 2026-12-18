# The Death Trust — Ada L. Halstead (1889)

IA: `deathtrustnovel00halsrich` (University of California Libraries / Bancroft Library; 342 leaves: `p0001`–`p0338`, `p0340`–`p0343`).
Eligibility: Checked 2026-12-16: Rule 1: complete 500 ppi UC Libraries scan on IA with `_jp2.zip` (342 images, continuous pp. 1–318, ending cleanly on p. 318 with Chapter XXXVIII “Light Through Night”). Rule 2: original English novel published 1889 (Boston and San Francisco: Published by the Author, 1 vol.). Rule 3: no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, Penn Online Books, or ACWW. Rule 4: only POD facsimile reprints (Hansebooks, Kessinger); no post-1914 trade or scholarly reprint. Rule 5: published before 1914.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, 0 to fix, 0 waived; HTML preview verified; worddiff verified) | Next step: Stage 5 (`publish.py` + `carousel.py` by `@coordinator`).

## Page map
Formula for body pages: `printed_page = leaf_num - 14`.
- `p0001` front cover (plain dark cloth, no readable title)
- `p0002` inside front cover (Bancroft Library bookplate)
- `p0003`–`p0006` blank front endpapers/flyleaves (`p0003` has pencil “California 100”)
- `p0007` title page (`THE DEATH TRUST / A NOVEL / BY / ADA L HALSTEAD / OF CALIFORNIA / Author of THE SERPENT BRACELET / PUBLISHED BY THE AUTHOR / BOSTON AND SAN FRANCISCO / 1889`, with librarian pencil note identifying Laura Eugenia Newhall)
- `p0008` imprint (`ELECTROTYPED AND PRINTED BY / CASHMAN KEATING & CO 597 WASHINGTON ST / BOSTON MASS`)
- `p0009` dedication (`TO / MY LOVING HUSBAND / J O N` in blackletter initials; Bancroft Library Taylor Col. stamp in margin)
- `p0010` `COPYRIGHT SECURED / ALL RIGHTS RESERVED`
- `p0011`–`p0012` `CONTENTS` (Chapters 1–18 on `p0011`, Chapters 19–38 on `p0012`)
- `p0013` half-title (`THE DEATH TRUST`)
- `p0014` epigraph (Byron, *Bride of Abydos*)
- `p0015`–`p0332` body text, pp. (1)–318, Chapters I–XXXVIII (38 chapters, zero gaps, ends cleanly on p. 318 / `p0332`)
- `p0333`–`p0338` blank rear flyleaves and endpapers
- `p0340`–`p0341` colour cards
- `p0342`–`p0343` blank

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), PIL pixel-extent height scan across all 342 leaves, and 14 full-size leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0011`, `p0014`, `p0015`, `p0031`, `p0075`, `p0161`, `p0186`, `p0259`, `p0325`, `p0332`) checked 2026-12-17; problems: none. Slight ink spot on `p0186` (“as they arose from table”) is completely legible; Bancroft Library stamp on `p0325` falls in blank space between paragraphs; pencil reader notes on `p0007`, `p0064`, `p0113`, `p0161` do not obscure text.

## Decisions
- Cover image (`images/cover.jpg`): cropped from colour `p0007` (title page, 592×1000 px) because the cloth front cover (`p0001`) has no readable title. Carousel `--kind`: `title`.
- No illustrations, decorative ornaments, or publisher advertisements in this volume.
- `source.hidden_leaves`: `[0]` (IA JP2 archive begins at `_0001.jp2`, so `n6` = `p0007`, `n305` = `p0306`).
- Divisions: `titlepage` (`p0007`), `front` `reading: false` (`p0008` Imprint, `p0010` Rights, `p0013` Half-title), `dedication` (`p0009`), `contents` (`p0011`), `front` `reading: true` (`p0014` Epigraph), followed by 38 chapters (`p0015`–`p0332`).
- Judge spot review (5 spots on zoomed scan crops): kept `p0044` (`grief;` verified); reverted 4 ink/paper specks misread as periods (`p0121` `How I. should`, `p0128` `forward. and`, `p0143` `telegram,. were`, `p0310` `dignity?.”`). Also reverted 1 ink speck `[[corr bent.|bent]]` on `p0179` and confirmed unjudged `[[break]]` on `p0161`.
- Verified `[[corr]]` marks (8 total, every printed glyph confirmed on zoomed scan crops):
  1. `p0162`: `Sixteen Years Ago[[corr ,|.]]` (printed comma on Chapter XVII subtitle)
  2. `p0168`: `unrevealed cause.[[corr ”|]]` (stray closing quote on narration paragraph)
  3. `p0170`: `[[corr |“]]It can not be!` (missing opening quote on continued monologue paragraph)
  4. `p0216`: `type![[corr ’|”]]` (printed single closing quote for double)
  5. `p0241`: `her [[corr eheek|cheek]].` (wrong-sort `e` for `c`)
  6. `p0301`: `except that [[corr 1|I]] dragged` (wrong-sort numeral `1` for `I`)
  7. `p0306`: `# Chapter [[corr XXXV.|XXXVI.]]` (duplicate chapter number; Contents lists `36 DEVERÉLL HALL 292`)
  8. `p0326`: `dogged tone. [[corr I|“I]] can’t live` (missing opening quote)
- Preflight `observe` items checked on zoomed crops: `rare-forms` (`p0084` `hansome`, `p0131` `wite`, `p0180` `’fession`, `p0194` `cannel`, `p0208` `mou’ful` — all intentional dialect or real words), `accents` (`p0016` `tête-à-tête`, `p0201` `seemèd` — both as printed), `hyphen-joins` (`interpreta-|tion`, `country-|man` — both single words), `catchwords` (`p0031`→`p0032`, `p0245`→`p0246` — both genuine text).
- Full-volume `worddiff.py` against `deathtrustnovel00halsrich_djvu.txt`: 2 flagged items, both running heads (`p0197` `a sis tee s leg a c y`, `p0296` `the dea th tr us t`); 0 dropped lines or words.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, inspect, Drive cache, prepare-draft) | 2026-12-17 | book2 | p0007–p0332 (326 leaves) | Clean 342-leaf scan; zero defects |
| Stage 2 (draft) | 2026-12-17 | Gemini Pro | p0007–p0332 (326 leaves, 14 batches) | Normalized |
| Stage 3 (verify + blind judge) | 2026-12-17 | Gemini Flash + Gemini Pro | 326 leaves; 5 judged spots | Normalized and copied to `pages/` |
| Stage 4 (spot crops, worddiff, structure, preflight) | 2026-12-18 | book2 | 326 leaves; 41 reading divisions | 8 verified `[[corr]]`; 0 worddiff drops; HTML preview checked; `preflight PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-17 | `preflight PASS: death-trust-halstead v1 — 0 to fix, 0 waived; to look at: hyphen-joins 1, contents 38, accents 2, rare-forms 5, serial-commas 2, catchwords 2 — tools@2262c4d5f 2026-12-18` | pending | 67,349 reading words (70,674 worddiff tokens); 8 `[[corr]]` |
