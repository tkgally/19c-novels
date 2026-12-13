# Bread and Wine: A Story of Graubünden — Maude Egerton King (1902)

IA: `breadwinestoryof00king` (Boston Public Library; 500 ppi; 220 leaves).
Eligibility: re-checked 2026-12-13: original English novel by Maude Egerton King (1867–1927), published 1902 (Boston and New York: Houghton, Mifflin and Company / The Riverside Press, 1 vol., first ed.). Complete 500 ppi Boston Public Library scan on IA (`_jp2.zip` present, 220 leaves, continuous pagination pp. [vii]–x, [1]–191). No free digital reading edition on Project Gutenberg (only her Rosegger translations/appreciation in *The Forest Farm*), Standard Ebooks, Wikisource, Faded Page, or A Celebration of Women Writers; no post-1914 reset print edition (only Kessinger/Read Books POD scan reprints). Rule 5 met (published 1902; author died 1927).

## Status
Stage reached: Stage 2 complete (202/202 drafted & normalized: 11 direct Pro + 191 ocr_fallback Pro JSONL with 0 skipped patches) | Next step: Stage 3 (independent Flash verification & blind Pro judge)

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
- Cover image: `images/cover.jpg` cropped from full-colour ribbed cloth front board (`p0003`) rather than chipped paper dust jacket (`p0001`); title, author, and chalet/mountain illustration are intact and clearly legible.
- Title-page ornament: Riverside Press woodcut device on `p0009` cropped to `images/p0009-1.jpg` (`--max 600 --gray`) and listed in `book.json` `ornaments`.
- Drafting scope: `p0009-p0210` (202 leaves: title page through colophon, excluding outer dust jacket, cloth boards, blank/library endpapers, colour cards, and torn back dust jacket).
- Recitation fallback: direct Pro drafting succeeded on 11 leaves (`p0009`–`p0014`, `p0034`–`p0038`) and hit consecutive recitation blocks on `p0015`–`p0016` and `p0039`–`p0044`; remaining 191 leaves (`p0015`–`p0033`, `p0039`–`p0210`) were processed via `tools/ocr_fallback.py` (local `tesseract` + 8 Pro JSONL correction batches, 0 skipped patches).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch & prep | 2026-12-13 | — | 220 leaves | IA `breadwinestoryof00king` (500 ppi BPL), 6 contact sheets, Drive cached |
| Draft (direct + fallback) | 2026-12-13 | Gemini Pro (`gemini-4-neon-high`) | 202 leaves (`p0009`–`p0210`) | 11 direct (`p0009`–`p0014`, `p0034`–`p0038`) + 191 `ocr_fallback.py` (0 skipped patches); `check-draft` 202/202, normalized |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
