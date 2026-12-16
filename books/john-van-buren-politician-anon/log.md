# John Van Buren, Politician: A Novel of To-day — Anonymous (1905)

IA: `johnvanburenpoli00newy` (University of California Libraries / UCLA; 310 raw leaves in `_jp2.zip`, 304 non-hidden leaves).
Eligibility: re-checked 2026-12-16: Rule 1: complete 500 ppi UC/CDL (UCLA) scan on IA with `_jp2.zip` (310 raw leaves, continuous printed pp. 1–288 + unnumbered p. 289 ending `THE END`, 0 gaps, 0 defects; `_scandata.xml` hides outer cover/endpaper Deletes 0 and 305 plus Color/White Cards 306–309). Rule 2: original English political novel published March 1905 (New York & London: Harper & Brothers, 1 vol.). Rule 3: no free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books Page. Rule 4: no post-1914 print edition found. Rule 5: published before 1914.

## Status
Stage reached: Stage 4 complete (structure, scan-crop checks, `worddiff.py`, `book.json`, and `preflight.py --skip-epubcheck --skip-odt` with `0 to fix, 0 waived`) | Next step: full `preflight.py` (with `epubcheck` and LibreOffice ODT), HTML visual check, and publish (`@coordinator`).

## Page map
- `p0000` Delete (hidden)
- `p0001` front cover (olive-gold cloth, `JOHN VAN BUREN / POLITICIAN` + ballot-box & laurel emblem; cropped as `images/cover.jpg`)
- `p0002` UCLA library bookplate (paste-down)
- `p0003`–`p0006` blank endpapers/flyleaves
- `p0007` title page (`John Van Buren / Politician / A Novel of To-day / [Harper & Brothers device, cropped as images/p0007-1.jpg] / Harper & Brothers Publishers / New York and London / 1905`)
- `p0008` copyright page (`Copyright, 1904, 1905, by HARPER & BROTHERS. / All rights reserved. / Published March, 1905.`)
- `p0009` fly-title (`John Van Buren, Politician`; pencil call number & stamped accession number `743484` omitted)
- `p0010` blank verso of fly-title
- `p0011`–`p0299` novel text, Chapters I–XXXIII (printed pp. 1–288 on `p0011`–`p0298`, unnumbered p. 289 on `p0299` ending `THE END`)
  - Chapter openings (33 chapters, Roman numerals I–XXXIII, decorative boxed drop-caps): `p0011` (I), `p0018` (II), `p0026` (III), `p0043` (IV), `p0050` (V), `p0059` (VI), `p0068` (VII), `p0078` (VIII), `p0086` (IX), `p0096` (X), `p0106` (XI), `p0112` (XII), `p0120` (XIII), `p0128` (XIV), `p0136` (XV), `p0149` (XVI), `p0158` (XVII), `p0164` (XVIII), `p0183` (XIX), `p0192` (XX), `p0201` (XXI), `p0213` (XXII), `p0222` (XXIII), `p0230` (XXIV), `p0239` (XXV), `p0245` (XXVI), `p0253` (XXVII), `p0259` (XXVIII), `p0267` (XXIX), `p0273` (XXX), `p0280` (XXXI), `p0289` (XXXII), `p0293` (XXXIII)
- `p0300`–`p0301` blank flyleaves
- `p0302`–`p0303` UCLA library due-date slip & barcode/call number
- `p0304` back cover
- `p0305` Delete (hidden)
- `p0306`–`p0309` Color Cards / White Cards (hidden)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), pixel-dimension check across all 310 leaves (median 1114×1800, 0 outliers >10%), `leaves.json` pagination check (continuous pp. 1–288, 0 gaps), and 13 full-size leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0011`, `p0012`, `p0050`, `p0100`, `p0149`, `p0181`, `p0201`, `p0298`, `p0299`) checked 2026-12-16; problems: none.

## Decisions
- Transcribed range: `p0007`–`p0299` (293 leaves: 4 direct Pro front-matter leaves `p0007`–`p0010` and 289 OCR-fallback + Gemini Pro JSONL leaves `p0011`–`p0299`).
- Cover image: `images/cover.jpg` (648×1000) cropped from full-colour front cloth cover `p0001`; title-page Harper & Brothers device (600×567) originally cropped as `images/ornament-title.jpg` and renamed to `images/p0007-1.jpg` in Stage 4 to match `compile_book.py` / `preflight.py` naming (`[[image: Harper & Brothers publisher’s device]]` on `p0007`, `"ornaments": ["p0007-1"]` in `book.json`).
- `hidden_leaves`: `[0, 305, 306, 307, 308, 309]` matching `_scandata.xml` (`addToAccessFormats="false"` / `Delete` / Color & White Cards).
- `divisions`: `p0007` (`titlepage`), `p0008` (`front`, `reading: false`, `"Copyright and fly-title"` covering `p0008`–`p0010`), and Chapters `I`–`XXXIII` (`p0011`–`p0293`).
- `keep_hyphens`: `["p0040", "p0206"]` (`opera-house`, confirmed hyphenated in body text on `p0206`).
- Drive cache: 10 zip parts (73.2 MB) uploaded to Drive subfolder `john-van-buren-politician-anon` (`1BWETqdkgqSbIECFScbxvnP98XtBaWOyg`).
- Typography notes: crisp 1905 Harper & Brothers serif type; running head `John Van Buren, Politician` on non-opening pages; old-style centered bottom folios (`1`–`288`); decorative boxed drop-caps at all 33 chapter openings (`p0293` Ch. XXXIII prints `VAN Buren’s` with only `VAN` in capitals, confirmed on scan); American spelling (`colored`, `gray`, `laboring`, `favors`) alongside `manœuvres` (`œ` ligature) and `programme`; frequent hyphenated compounds (`law-office`, `order-book`, `street-sweeper`, `office-seekers`, `New-Year’s`); New York / Bowery (`p0180`–`p0181`) and Irish (`p0105`: `nither`, `aginst`, `pretind`) dialect passages kept verbatim; verse excerpts (`p0117`, `p0144`) and blockquotes (`p0156` ballot tally, `p0199` civil service exam) verified against scans.
- Scan-crop spot fixes and `[[corr]]` marks (13 printer’s errors on 12 pages, all verified on magnified scan crops):
  - `p0093`: judge chose `best——my`; scan prints single em-dash `best—my` -> fixed to `best—my`.
  - `p0106`: Flash erroneously joined paragraph before `One floor was fitted up` -> split restored to match scan indent.
  - `p0051`: `[[corr proudly|proudly.]]` (missing period before `“I have disposed`).
  - `p0074`: `[[corr “What|What]]` (stray opening quotation mark mid-speech after `at any rate.`).
  - `p0107`: `[[corr boss.”|boss.]]` (stray closing quotation mark after indirect speech).
  - `p0108`: `[[corr Schnectady|Schenectady]]`.
  - `p0114`: `[[corr arirved|arrived]]` and `[[corr Declaraton|Declaration]]` (line-end `Declara- / ton`).
  - `p0122`: `[[corr continouus|continuous]]`.
  - `p0152`: `[[corr enthusias mand|enthusiasm and]]` (line-end `enthusi- / as mand`).
  - `p0176`: `[[corr unanimous.|unanimous.”]]` (missing closing quotation mark).
  - `p0179`: `[[corr I’m|“I’m]]` (missing opening quotation mark).
  - `p0196`: `[[corr known|know]]` (`Let me known anything`).
  - `p0249`: `[[corr fingers|fingers.]]` (missing period before `With his eye`).
  - `p0287`: `[[corr list.|list.”]]` (missing closing quotation mark).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep & Drive cache | 2026-12-16 | vanburen | `p0000`–`p0309` (transcribing `p0007`–`p0299`) | 310 leaves, 8 sheets, 10 Drive parts (`1BWETqdkgqSbIECFScbxvnP98XtBaWOyg`), 12 draft batches prepared |
| Stage 2 Draft (direct + OCR fallback) | 2026-12-16 | Gemini Pro (`pro`) + Tesseract | 4 direct (`p0007`–`p0010`) + 289 fallback (`p0011`–`p0299`) | Recitation filter hit `p0011`–`p0299`; all 289 transcribed via `ocr_fallback.py` (Tesseract + Gemini Pro JSONL corrections); normalized |
| Stage 3 Verify & Blind Judge | 2026-12-16 | Gemini Flash (`flash`) + Gemini Pro (`pro`) | 293/293 verified; 4 judge spots (`p0072`, `p0093`, `p0121`, `p0162`) | 6 Flash corrections (4 punctuation judged -> 4/4 `verified`; 2 markup: `p0061` dash space valid, `p0106` para join reverted in Stage 4) |
| Stage 4 Structure, crops, worddiff & preflight | 2026-12-16 | Subagent (crops + checks) | 293/293 | Judge spots (`p0093` fixed to single `—`), front/end/verse/blockquote spot-reads, 19+ magnified crops, 13 `[[corr]]` marks, `worddiff.py` (`djvu=76481 ours=74285 flagged=6`, all library stamps/running heads, 0 dropped lines), `preflight.py --skip-epubcheck --skip-odt` (`0 to fix, 0 waived`, 72,295 reading words) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: john-van-buren-politician-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, rare-forms 4, serial-commas 3 — tools@3367759c2 2026-12-16` | periodic | First publication (190th novel; 72,295 reading words; 34 reading divisions; cloth cover + Harper & Brothers ornament `p0007-1` & carousel). |
