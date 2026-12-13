# Bread and Wine: A Story of Graubünden — Maude Egerton King (1902)

IA: `breadwinestoryof00king` (Boston Public Library; 500 ppi; 220 leaves).
Eligibility: re-checked 2026-12-13: original English novel by Maude Egerton King (1867–1927), published 1902 (Boston and New York: Houghton, Mifflin and Company / The Riverside Press, 1 vol., first ed.). Complete 500 ppi Boston Public Library scan on IA (`_jp2.zip` present, 220 leaves, continuous pagination pp. [vii]–x, [1]–191). No free digital reading edition on Project Gutenberg (only her Rosegger translations/appreciation in *The Forest Farm*), Standard Ebooks, Wikisource, Faded Page, or A Celebration of Women Writers; no post-1914 reset print edition (only Kessinger/Read Books POD scan reprints). Rule 5 met (published 1902; author died 1927).

## Status
Stage reached: Published v1 (2026-12-13) | Next step: none (periodic corpus quality audit in rotation)

## Page map
- `p0000`: colour card (hidden)
- `p0001`–`p0002`: front dust jacket (top-left corner chipped) and blank verso
- `p0003`–`p0004`: ribbed cloth front cover with colour mountain/chalet illustration (used for `images/cover.jpg`) and blank inside board
- `p0005`–`p0008`: front endpapers (BPL Archive Collection stamp on `p0005`, IA 2024 digitization notice on `p0007`)
- `p0009`: title page (`BREAD AND WINE / A Story of Graubunden / BY / MAUDE EGERTON KING / [Riverside Press woodcut device -> images/p0009-1.jpg] / BOSTON AND NEW YORK / HOUGHTON, MIFFLIN AND COMPANY / The Riverside Press, Cambridge / 1902`)
- `p0010`: copyright page (`COPYRIGHT, 1902, BY MAUDE EGERTON KING / ALL RIGHTS RESERVED / Published May, 1902`)
- `p0011`–`p0012`: dedication (`TO MY HUSBAND`) and blank verso
- `p0013`–`p0014`: printed Contents (Chapters I–XV, pp. 1–172) and blank verso
- `p0015`–`p0018`: Introduction (pp. [vii]–x)
- `p0019`–`p0209`: novel text, Chapters I–XV (pp. [1]–191; exact offset `page = leaf - 18`)
  - Ch. I (`p0019`, p. 1), Ch. II (`p0041`, p. 23), Ch. III (`p0055`, p. 37), Ch. IV (`p0065`, p. 47), Ch. V (`p0079`, p. 61), Ch. VI (`p0097`, p. 79), Ch. VII (`p0111`, p. 93), Ch. VIII (`p0124`, p. 106), Ch. IX (`p0131`, p. 113), Ch. X (`p0147`, p. 129), Ch. XI (`p0155`, p. 137), Ch. XII (`p0161`, p. 143), Ch. XIII (`p0175`, p. 157), Ch. XIV (`p0183`, p. 165), Ch. XV (`p0190`, p. 172)
- `p0210`: Riverside Press colophon (`The Riverside Press / Electrotyped and printed by H. O. Houghton & Co. / Cambridge, Mass., U. S. A.`)
- `p0211`–`p0217`: blank rear endpapers / BPL barcode (`p0214`) / back inside cover
- `p0218`: torn rear dust jacket advertisement (`NEW FICTION`)
- `p0219`: rear colour card (hidden)

Scan check: all 6 contact sheets, automated pixel-extent/corner-brightness scan across all 220 leaves (uniform width 1122–1129 px, all corner means >190 across text leaves, zero scandata mismatches), and 18 full-size leaves (`p0001`, `p0003`, `p0009`, `p0010`, `p0013`, `p0015`, `p0019`, `p0041`, `p0055`, `p0079`, `p0097`, `p0118`, `p0147`, `p0162`, `p0190`, `p0209`, `p0210`, `p0218`) checked 2026-12-13; problems: none.

## Decisions
- Cover image: `images/cover.jpg` cropped from full-colour ribbed cloth front board (`p0003`, 625×1000) rather than chipped paper dust jacket (`p0001`); title, author, and chalet/mountain illustration are intact and clearly legible.
- Title-page ornament: Riverside Press woodcut device on `p0009` cropped to `images/p0009-1.jpg` (467×600, `--max 600 --gray`) and listed in `book.json` `ornaments`.
- Drafting scope: `p0009`–`p0210` (202 leaves: title page through colophon, excluding outer dust jacket, cloth boards, blank/library endpapers, colour cards, and torn rear dust jacket). Colophon (`p0210`) marked `kind: "back", reading: false`.
- Recitation fallback: direct Pro drafting succeeded on 11 leaves (`p0009`–`p0014`, `p0034`–`p0038`) and hit consecutive recitation blocks on `p0015`–`p0016` and `p0039`–`p0044`; remaining 191 leaves (`p0015`–`p0033`, `p0039`–`p0210`) were processed via `tools/ocr_fallback.py` (local `tesseract` + 8 Pro JSONL correction batches, 0 skipped patches).
- Stage 4 scan & 500-ppi crop checks:
  - Reverted all 11 scan-verified wrong unjudged Flash edits: 1 spurious paragraph break (`p0023`), 4 false `[[cont]]` removals (`p0098`, `p0136`, `p0141`, `p0177` — all verified flush-left after full-width preceding lines), and 6 wrong italic removals/shifts (`p0090` `<i>is</i>`, `p0099` `<i>plenty</i>`, `p0189` `<i>Schnitzbrod;</i>`, `p0193` `<i>That’s</i>` and `<i>is</i>`, `p0203` `<i>Abendmahl,</i>`).
  - Inspected both blind-judged spots (`p0024` `Andrès` vs `Andres`, `p0084` `eould` vs `could`) plus `p0203` (`place.`) on 500-ppi colour crops: all three marks were tiny paper flecks/smudges (no printed accent or wrong sort), so restored `Andres` (`p0024`) and `could` (`p0084`); 0 `[[corr]]` markers needed in this clean Riverside Press edition.
  - Verified all 9 footnote pages (`p0098`, `p0103`, `p0112`, `p0118`, `p0119`, `p0162`, `p0182`, `p0188`, `p0190`), all 16 Intro/Chapter openings, all non-ASCII German/Swiss spellings, `worddiff.py` vs IA `_djvu.txt` (0 dropped lines/words; flagged `p0188` line was an IA DjVu line-order scramble present verbatim in our text), and all remaining preflight observe items (`hyphen-joins`: `received`, `somewhere`, `candlelight` matching solid `daylight`/`lamplight`/`twilight`; `accents`: title-page blackletter `Graubunden` vs text `Graubünden`; `rare-forms`: `kidling` on `p0098`; `missing-stop`: `only He` for God on `p0033`; `serial-commas`: two-item `introduction and narrative`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch & prep | 2026-12-13 | — | 220 leaves | IA `breadwinestoryof00king` (500 ppi BPL), 6 contact sheets, Drive cached (`1f05HaXXmU8v5pXGKOxT3Yvb4E4lWGFhs`, 5 parts) |
| Draft (direct + fallback) | 2026-12-13 | Gemini Pro (`gemini-4-neon-high`) | 202 leaves (`p0009`–`p0210`) | 11 direct (`p0009`–`p0014`, `p0034`–`p0038`) + 191 `ocr_fallback.py` (0 skipped patches); `check-draft` 202/202, normalized |
| Second pass | 2026-12-13 | Gemini Flash (`gemini-3.8-flash-tiered`) | 202 leaves | 5-page groups across 9 batches; `apply-verify` 13 edits applied, 0 skipped, 0 length outliers |
| Blind judge | 2026-12-13 | Gemini Pro (`gemini-4-neon-high`) | 2 spots on 2 pages | `{'verified': 2}` (`p0024`, `p0084`); both overturned to printed `Andres` / `could` after 500-ppi colour crop check |
| Stage 4 checks & preflight | 2026-12-13 | Gemini Pro (`book-bread`) | 202 leaves | Reverted 11 wrong Flash unjudged edits; verified 500-ppi crops, footnotes, openings, `worddiff.py` (0 dropped); `preflight.py --skip-epubcheck --skip-odt`: `0 to fix, 0 waived` (`tools@0492ddd00`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-13 | `preflight PASS: bread-and-wine-king v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, accents 1, rare-forms 1, serial-commas 1, missing-stop 1 — tools@0492ddd00 2026-12-13` | Corpus audit rotation | First publication (152nd novel); 202 transcribed leaves, 32,278 reading words, 0 `[[corr]]` marks; HTML visual review caught `ornaments` `.jpg` suffix -> fixed to `"p0009-1"` and verified `<figure class="ornament">` + IA links |
