# In God’s Good Time: A Novel — H. M. Ross (1907)

IA: `ingodsgoodtimeno00ross` (The Library of Congress; 266 leaves, 300 ppi).
Eligibility: checked 2026-12-18 (recorded in `data/queue.json`) — complete 300 ppi Library of Congress scan with `_jp2.zip`; original English novel published 1907 by Benziger Brothers (New York, Cincinnati, Chicago; title page and LoC copyright deposit stamp confirm 1907, though IA/OL catalogue lists 1913); not on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Penn Online Books Page, or A Celebration of Women Writers; no post-1914 trade or scholarly reprint; published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 1 complete (scan inspected, Drive cache uploaded, images cropped, draft batches prepared) | Next step: Stage 2 Pro drafting batches (`draft/batches/batch-01.md`–`batch-10.md`).

## Page map
- `p0000` colour card (hidden in IA viewer)
- `p0001` front cover (embossed brown ribbed cloth: “IN GOD’S GOOD TIME / H.M.ROSS” — used for `images/cover.jpg`, kind `cover`)
- `p0002` inside front cover (Library of Congress bookplate)
- `p0003`–`p0004` blank front endpapers
- `p0005` half-title (“IN GOD’S GOOD TIME”)
- `p0006` “BY THE SAME AUTHOR” list (facing title page)
- `p0007` title page (“IN GOD’S GOOD TIME / A NOVEL / BY / H. M. ROSS … / NEW YORK CINCINNATI CHICAGO / BENZIGER BROTHERS / PRINTERS TO THE HOLY APOSTOLIC SEE / 1907”, with small printer’s fleuron ornament cropped as `images/p0007-1.jpg`)
- `p0008` copyright page (“COPYRIGHT, 1907, BY BENZIGER BROTHERS.” + LoC deposit stamp “MAR 13 1907”)
- `p0009`–`p0010` Contents (printed pp. 5–6; Prologue + Chapters I–XV)
- `p0011`–`p0012` Prologue (printed pp. 7–8; drop-head ““IN GOD’S GOOD TIME.” / PROLOGUE.”)
- `p0013`–`p0242` Novel body, Chapters I–XV (printed pp. 9–238; exact `leaf = page + 4` offset throughout):
  - `p0013` (p. 9) Chapter I. The Faithful Joan.
  - `p0028` (p. 24) Chapter II. “In God’s Good Time.”
  - `p0047` (p. 43) Chapter III. The Story Joan Heard.
  - `p0065` (p. 61) Chapter IV. The Wanderings of Silas Wasdale.
  - `p0081` (p. 77) Chapter V. The Coming of Helen Dacre.
  - `p0096` (p. 92) Chapter VI. Jonathan and David.
  - `p0112` (p. 108) Chapter VII. “He Had a Grandson, Anthony!”
  - `p0132` (p. 128) Chapter VIII. Jessie Nugent and Others.
  - `p0148` (p. 144) Chapter IX. The Prodigal’s Return.
  - `p0163` (p. 159) Chapter X. Roderic and His Father.
  - `p0179` (p. 175) Chapter XI. And God Disposes.
  - `p0196` (p. 192) Chapter XII. Poor Anthony!
  - `p0208` (p. 204) Chapter XIII. The Revelation.
  - `p0221` (p. 217) Chapter XIV. The Two Roderics.
  - `p0235` (p. 231) Chapter XV. The End. — ends cleanly on `p0242` (p. 238) with “PRINTED BY BENZIGER BROTHERS, NEW YORK.”
- `p0243`–`p0258` separate 16-page bound-in Benziger Brothers publisher’s catalogue (“STANDARD CATHOLIC BOOKS PUBLISHED BY BENZIGER BROTHERS”, pp. 1–15 + unnumbered back ad; excluded from transcription)
- `p0259`–`p0263` blank back endpapers (`p0262` has faint LoC date stamp “MAR 13 1907”)
- `p0264` back cover with LoC barcode sticker
- `p0265` back colour card (hidden in IA viewer)

Scan check: all 7 contact sheets, 18 full-size leaves (`p0001`, `p0005`–`p0011`, `p0013`, `p0028`, `p0029`, `p0081`, `p0148`, `p0162`, `p0208`, `p0220`, `p0242`, `p0243`), and a pixel-extent scan across all 232 body leaves (`p0011`–`p0242`) checked 2026-12-19; problems: none (crisp 300 ppi scan, continuous pagination pp. 5–238, zero missing/duplicated/clipped/torn leaves).

## Decisions
- Transcription range: `p0005-p0242` (238 leaves → 10 batches of 25). Includes half-title, “By the Same Author” leaf, title page, copyright page, printed Contents, Prologue, and Chapters I–XV; excludes colour cards, boards/endpapers, and the separate 16-page bound-in Benziger Brothers catalogue (`p0243`–`p0258`).
- `hidden_leaves`: `[0, 265]` (matching IA `_scandata.xml` / `leaves.json` colour cards).
- Cover image: front cover (`p0001`, `kind: "cover"`, 634×1000 JPEG, clearly readable embossed lettering on brown cloth).
- Ornaments: title-page printer’s fleuron cropped as `images/p0007-1.jpg` (127×180 greyscale JPEG). No illustrations in the book.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-19 | — | 266 leaves | IA fetch, `prep_pages.py`, 7 contact sheets, full scan check, Drive cache upload, cover + ornament crops, 10 draft batches (`p0005-p0242`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
