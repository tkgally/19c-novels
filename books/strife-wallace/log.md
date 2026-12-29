# *Strife: A Romance of Germany and Italy* — Mrs. E. D. Wallace (1872)

Slug: `strife-wallace`  
IA item: `striferomanceofg00wall` (The Library of Congress, 344 leaves, 300 ppi)  
Drive cache folder: `1tVYzizWshAisKnznc6XCOBKYRQkhZekn` (8 parts, 60.7 MB)

## Eligibility re-check (2026-12-29)
- Original English novel; copyright 1871 by E. D. Wallace, published 1872 (Second Edition) by Claxton, Remsen & Haffelfinger, Philadelphia.
- Complete Library of Congress IA scan (`_jp2.zip`, `_scandata.xml`, `_djvu.txt`).
- No free digital reading edition found on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Google search.
- Only facsimile/POD scan reprints after 1914 (no real modern print edition).
- Pre-1914 satisfies Rule 5.

## Physical & contact-sheet inspection
- All 9 contact sheets (`sheet-01.jpg` through `sheet-09.jpg`) inspected visually.
- Full-size leaves inspected: `p0001`, `p0007`, `p0008`, `p0011`, `p0013`, `p0014`, `p0015`, `p0056`, `p0080`, `p0120`, `p0160`, `p0207`, `p0294`, `p0337`, `p0338`, `p0339`, `p0340`.
- `_scandata.xml` page-number continuity: 0 gaps (pp. 9–339 across leaves 11–341).
- Dimension check: median 992×1800 px; only the 4 hidden leaves (`p0000`, `p0009`, `p0010`, `p0343`, 1200×1800 px) exceed ±8%.
- Body ink-extent check (`p0015`–`p0337`, <65% height): all 23 short pages correspond to chapter endings or the final page (`p0337`, `THE END.`). No torn corners or truncated body pages.

## Leaf / page map
- `p0000`: Color card (`hidden_leaves`, IA `addToAccessFormats="false"`)
- `p0001`: Plain untitled cloth front cover (skip)
- `p0002`–`p0006`: Endpapers and flyleaves (skip)
- `p0007`: Title page (transcribe; `kind: "titlepage"`; full-color `images/cover.jpg`, 551×1000 px, 61 KB; cropped scroll vignette `images/p0007-1.jpg`, 400×285 px)
- `p0008`: Copyright page (1871, J. Fagan & Son, Stereotypers, Philad'a.) (transcribe; `kind: "front"`, `reading: false`)
- `p0009`–`p0010`: Tissue (`hidden_leaves`, IA `addToAccessFormats="false"`)
- `p0011`: Dedication (printed folio `ix`) (transcribe; `kind: "dedication"`)
- `p0012`: Blank verso (`[[page ?]]\n\n[[blank]]`)
- `p0013`–`p0014`: Contents (printed folios `xi`–`xii`, Ch. I–XXXII + Adieu) (transcribe; `kind: "contents"`)
- `p0015`–`p0337`: Novel body (printed pp. 13–335, Ch. I–XXXII + Adieu, ends `THE END.`) — 323 leaves
- `p0338`: Blank leaf stamped `765` (skip)
- `p0339`: Blank leaf (skip)
- `p0340`: Library of Congress Bookkeeper endpaper (skip)
- `p0341`: Blank/endpaper (skip)
- `p0342`: Back cover (skip)
- `p0343`: Color card (`hidden_leaves`, IA `addToAccessFormats="false"`)

`hidden_leaves`: `[0, 9, 10, 343]` (strictly matching IA `_scandata.xml` `addToAccessFormats="false"`).

## Images
- `images/cover.jpg`: Full-color resize of title page `p0007` (551×1000 px, 61 KB), visually verified — crisp, readable title, no clipped borders. Suggested carousel kind: `title`.
- `images/p0007-1.jpg`: Grayscale crop of the `SPES.` scroll vignette from title page `p0007` (400×285 px), visually verified — crisp, clean, no stray text.

## Transcription, verification, & judging
- **Draft (Gemini Pro):** 329 leaf files (`p0007`, `p0008`, `p0011`–`p0337`).
  - 9 direct Gemini Pro drafts (`p0007`, `p0008`, `p0011`, `p0013`–`p0018`).
  - 1 blank verso (`p0012`, `[[page ?]]\n\n[[blank]]`).
  - 319 OCR fallback pages (`p0019`–`p0337`), parallel `OMP_THREAD_LIMIT=1` Tesseract `.raw.txt` + 8 Gemini Pro JSONL correction tasks (0 blocked, 0 skipped patches).
- **Second pass (Gemini Flash):** 14 verify batches (`batch-01.md`–`batch-14.md`), 329/329 pages complete; 41 corrections applied (4 words, 8 punctuation, 29 markup), 0 skipped, 0 length outliers.
- **Unjudged markup & `[[cont]]` checks:** checked against full-page scans:
  - `p0206`: restored `<i>grateful</i>` (Flash wrongly removed italics).
  - `p0208`: restored roman `Cornelia` (Flash wrongly added italics).
  - `p0258`: confirmed roman `Katie’s` (Flash right).
  - `p0279`: confirmed indented paragraph, removed `[[cont]]` (Flash right).
  - `p0286`: confirmed roman quotes outside `<i>…</i>` (Flash right).
  - `p0336`: confirmed `<i>almost her idol</i>` (Flash right).
- **Blind Pro judge:** 12 spots on 12 pages (`{'draft': 3, 'verified': 8, 'neither': 1}`). All 5 report items and printed-typo spots checked on scans:
  - `p0012`: `[[page ?]]\n\n[[blank]]` (for `markup` check).
  - `p0083`: kept `‘converting` (opening single quote printed on scan).
  - `p0092`: kept `pass-word` (matches `p0094` `pass-word`).
  - `p0015`: omitted redundant centered drop-head title `STRIFE.` above `# Chapter I.`.
- **`[[corr]]` printer’s errors (5 total, all verified on scans):**
  - `p0135` (p. 133): `[[corr dedided|decided]]`
  - `p0162` (p. 160): `[[corr vigilantly..|vigilantly.]]`
  - `p0168` (p. 166): `[[corr moman’s|woman’s]]`
  - `p0179` (p. 177): `[[corr suposed|supposed]]`
  - `p0328` (p. 326): `[[corr home.!|home!]]`
- **Observe-list scan checks:** `p0023` (`Màhren`), `p0046` (`Leon`), `p0236` (`Leoni`) all confirmed printed as transcribed; `missing-stop` (3) are reverential `He`/`His`; `serial-commas` (2) are false positives (commas present); `contents` (3) are minor printed-TOC vs. heading title differences.
- **Worddiff vs. IA `_djvu.txt`:** `worddiff (all): djvu=79006 ours=77620 flagged=5` — all 5 hunks are front/contents/LC endpaper OCR noise (`p0007`, `p0013`, `p0337` Bookkeeper label); **0 dropped body lines**.

## Preflight stamp
```
preflight PASS: strife-wallace v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, quote-balance 11, contents 3, verse-joins 2, accents 4, serial-commas 2, missing-stop 3 — tools@1fe9c8e00 2026-12-29
```
(EPUBCheck 0/0/0, LibreOffice ODT conversion OK.)
