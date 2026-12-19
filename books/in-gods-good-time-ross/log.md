# In God’s Good Time: A Novel — H. M. Ross (1907)

IA: `ingodsgoodtimeno00ross` (The Library of Congress; 266 leaves, 300 ppi).
Eligibility: checked 2026-12-18 (recorded in `data/queue.json`) — complete 300 ppi Library of Congress scan with `_jp2.zip`; original English novel published 1907 by Benziger Brothers (New York, Cincinnati, Chicago; title page and LoC copyright deposit stamp confirm 1907, though IA/OL catalogue lists 1913); not on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Penn Online Books Page, or A Celebration of Women Writers; no post-1914 trade or scholarly reprint; published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 4 complete (preflight `PASS`, HTML visually inspected, ready for publication) | Next step: `tools/publish.py in-gods-good-time-ross` and `tools/carousel.py add in-gods-good-time-ross --kind cover`.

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
- Stage 3/4 crop-verified fixes (4× crops):
  - `p0007`: split `<i>Author of “That Man’s Daughter,”</i>` and `<i>“Her Blind Folly,” etc.</i>` onto two centered lines matching the title page.
  - `p0009`: restored small-cap `a` in `“H<sc>e</sc> H<sc>ad a</sc> G<sc>randson</sc>, A<sc>nthony</sc>”`.
  - `p0011`: removed drop-head title `“IN GOD’S GOOD TIME.”` above `# Prologue.`.
  - `p0111`: reverted judge’s `wlrich` → `which` (4× crop shows printed `which` with tiny ink nick on `h`).
  - `p0126`: reverted judge’s `rather. no` → `rather, no` (4× crop shows broken-tailed comma).
  - `p0143`: removed stray ink speck period in `depends upon its object`.
  - `p0197`: restored period in `writing a letter. She` (4× crop shows period with faint paper smudge below).
- Printer’s errors marked `[[corr]]` (5 total, all confirmed on 4× scan crops):
  - `p0017` (p. 13): `[[corr ceased,|ceased.]]` (“his chatter ceased, After a while”)
  - `p0128` (p. 124): `[[corr face.|face,]]` (“downcast face. not understanding”)
  - `p0152` (p. 148): `[[corr Safe|“Safe]]` (missing opening quotation mark)
  - `p0159` (p. 155): `[[corr one.|one,]]` (“unfortunate one.” continued on p. 156 as “and all the strength”)
  - `p0234` (p. 230): `[[corr arrangments|arrangements]]`
- Preflight `to look at` items verified benign: `hyphen-joins` (`spontaneous`, `fulness`, `neutralized`, `homecoming`), `rare-forms` (`payer` = “good payer”), `serial-commas` (appositive `, Silas Wasdale,`), `missing-stop` (reverential `He`/`His` for God), `catchwords` (`fond of him.” | “Fond of him!”` dialogue echo; `it’s over now— | it’s over now.` intentional dying repetition).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-19 | — | 266 leaves | IA fetch, `prep_pages.py`, 7 contact sheets, full scan check, Drive cache upload (`1xdIkSYINPZYN4OlTF6vSw45x3YNz5ToV`, 7 parts, 47.6 MB), cover + ornament crops, 10 draft batches (`p0005-p0242`) |
| Stage 2 draft | 2026-12-19 | Gemini Pro | 238 leaves | 10/10 batches complete, 0 recitation blocks; `check-draft`: `238/238 complete; missing=[]; refused=[]`; `normalize.py`: 137 files changed |
| Stage 3 verify | 2026-12-19 | Gemini Flash | 238 leaves | 10/10 batches complete; `apply-verify`: 6 corrections applied (`words`: 3, `punctuation`: 3), 0 skipped; 0 unapplied / 0 `[[cont]]` / 0 markup / 0 length outliers |
| Stage 3 judge | 2026-12-19 | Gemini Pro | 6 spots / 6 pp. | `{'draft': 2, 'verified': 4}`; 2 medium spots (`p0111` `wlrich`, `p0126` `rather.`) and `p0009` small-cap `a` settled on 4× crops |
| Stage 4 preflight | 2026-12-19 | — | 238 leaves | `worddiff.py`: `djvu=51585 ours=44723 flagged=10` (0 dropped text; all 10 are LoC stamp, running headers, or excluded back catalogue); 5 `[[corr]]` marked; HTML preview visually verified (`index.html`, `01.html`, `03.html`); full `preflight.py` (incl. `epubcheck` 0/0/0 & LibreOffice ODT) `PASS` (`0 to fix, 0 waived`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-19 | `preflight PASS: in-gods-good-time-ross v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, rare-forms 1, serial-commas 1, missing-stop 2, catchwords 2 — tools@791c63cd9 2026-12-19` | — | Ready for first publication. |
