# The Stoner Family — Samuel Fulton (1901)

IA: `stonerfamilyanov00fult` (The Library of Congress; 284 leaves, 300 ppi).
Eligibility: re-checked 2026-12-13 (`data/queue.json`, `ia.py meta`, Google Search): original English novel published in 1901 (New York, London, and Montreal: The Abbey Press, 1 vol., first ed.; copyright May 16, 1901). Complete 300 ppi Library of Congress scan (`_jp2.zip` present, 284 leaves, continuous printed pagination pp. 5–275 ending `THE END.`), no free digital reading edition elsewhere (Gutenberg, Standard Ebooks, Wikisource, Faded Page, Penn Online Books Page), no post-1914 print edition (1978 microfilm only), published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 4 complete (`preflight --skip-epubcheck --skip-odt`: `0 to fix, 0 waived`, `worddiff`: 0 dropped lines) | Next step: Ready for coordinator final preflight (epubcheck + ODT) + HTML visual check + publish (`tools/publish.py stoner-family-fulton` + `tools/carousel.py add stoner-family-fulton --kind cover`).

## Page map
- `p0000`: colour card (`hidden` in scandata)
- `p0001`: front cover (blue-grey ribbed cloth, gilt-stamped `THE / STONER·FAMILY / BY / SAMUEL FULTON`)
- `p0002`: Library of Congress bookplate (`Class PZ3 / Book F9613 / Copyright N°`)
- `p0003`–`p0004`: blank flyleaves
- `p0005`: title page (`THE / STONER FAMILY / BY / SAMUEL FULTON / THE / Abbey Press / PUBLISHERS / 114 / FIFTH AVENUE / London NEW YORK Montreal`; rubricated red and black, with Library of Congress perforation stamp)
- `p0006`: copyright verso (`Copyright, 1901, / by / THE / Abbey Press`, plus Library of Congress `TWO COPIES RECEIVED MAY. 16 1901` stamp and pencil call number — library marks omitted)
- `p0007`–`p0277`: novel text, Chapters I–XXII, printed pp. 5–275 (271 leaves, continuous 1-to-1 `page = leaf - 2`, zero gaps, zero blanks, zero duplicates, ending `THE END.` on `p0277`):
  - `p0007` (p. 5): `I.` (drop-head title `THE STONER FAMILY.` + rule above `I.` omitted; page number `5` at foot)
  - `p0022` (p. 20): `II.`
  - `p0028` (p. 26): `III.`
  - `p0041` (p. 39): `IV.`
  - `p0049` (p. 47): `V.`
  - `p0062` (p. 60): `VI.` (running head misprints `The dtoner Family.`)
  - `p0072` (p. 70): `VII.`
  - `p0080` (p. 78): `VII.` (printer’s misnumbering for `VIII.`, marked `# [[corr VII.|VIII.]]`)
  - `p0087` (p. 85): `IX.`
  - `p0098` (p. 96): `X.`
  - `p0111` (p. 109): `XI.`
  - `p0120` (p. 118): `XII.`
  - `p0129` (p. 127): `XIII.`
  - `p0141` (p. 139): `CHAPTER XIV.` (`# Chapter XIV.`, only chapter printed with the word `CHAPTER`)
  - `p0151` (p. 149): `XV.`
  - `p0167` (p. 165): `XVI.`
  - `p0183` (p. 181): `XVII.`
  - `p0202` (p. 200): `XVIII.`
  - `p0214` (p. 212): `XIX.`
  - `p0231` (p. 229): `XX.`
  - `p0247` (p. 245): `XXI.`
  - `p0260` (p. 258): `XXII.`
- `p0278`–`p0281`: blank endpapers/flyleaves (`p0280` has `MAY 16 1901` library stamp in top-left corner)
- `p0282`: back cover with Library of Congress barcode sticker (`00014778433`)
- `p0283`: back colour card (`hidden` in scandata)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), pure-PIL pixel-extent height scan across all 284 leaves (every height outlier is a blank/endpaper or genuine chapter-ending short page; zero torn corners, zero clipped lines), `scandata.xml` pagination continuity check (0 gaps across pp. 5–275), and 19 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0022`, `p0060`, `p0062`, `p0072`, `p0080`, `p0101`, `p0141`, `p0183`, `p0229`, `p0255`, `p0257`, `p0259`, `p0260`, `p0274`, `p0277`) inspected 2026-12-13; problems: none.

## Decisions
- `images/cover.jpg`: full-colour front cloth cover (`p0001`, 661×1000, gilt-stamped title and author clearly readable, no library stamps or perforations; left hinge edge trimmed). No illustrations or ornaments in the volume.
- Exact transcription range: `p0005-p0277` (273 leaves: title page, copyright verso, and 271 narrative pages pp. 5–275). Non-text leaves (`p0000`–`p0004`, `p0278`–`p0283`) excluded.
- All 3 unjudged Flash markup edits (`p0015` paragraph break before `“What a woman`, `p0033` `[[cont]]`, `p0054` `[[cont]]`) verified on full-size scans and kept.
- All 6 blind-judge spots verified on magnified scan crops: `p0018` (`blankets—yes——”` 2-em dash confirmed), `p0189` (`cld` confirmed literal `c` sort → `[[corr cld|old]]`), `p0199` (`cf` confirmed literal `c` sort → `[[corr cf|of]]`), `p0218` (`company.` missing closing quote confirmed → `[[corr company.|company.”]]`), `p0227` (`might not look well.` confirmed), `p0270` (`all well.` faint printed period confirmed on 2.5× zoom; kept unmarked).
- Confirmed 25 unmistakable printer’s errors on magnified scan crops and marked with `[[corr printed|corrected]]`:
  - Dropped/doubled/wrong-sort letters (14): `p0012` `confidetial`→`confidential`, `p0015` `cb’t`→`ob’t`, `p0074` `burried`→`buried`, `p0083` `acount`→`account` and `cff`→`off`, `p0084` `restain`→`restrain`, `p0133` `th`→`the`, `p0156` `sccret`→`secret`, `p0177` `were were`→`we were`, `p0189` `cld`→`old`, `p0193` `mesage`→`message`, `p0199` `cf`→`of`, `p0241` `breakfas`→`breakfast`, `p0277` `reconcilliation`→`reconciliation`.
  - Missing/stray quotation marks (6): `p0017` `ready cash;`→`ready cash;”`, `p0045` `right.”`→`right.`, `p0150` `I’ve`→`“I’ve`, `p0218` `company.`→`company.”`, `p0221` `might.”`→`might.`, `p0224` `It’s`→`“It’s`.
  - Line-end periods set for commas before lowercase continuations (4): `p0048` `say.`→`say,`, `p0089` `them.`→`them,`, `p0243` `alone.`→`alone,`, `p0261` `side.`→`side,`.
  - Chapter misnumbering (1): `p0080` `# VII.`→`# [[corr VII.|VIII.]]`.
- All 9 remaining `rare-forms` (`chargin’`, `alles`, `spoilin’`, `stoppin’`, `practisin’`, `perseverin’`, `savin’`, `mentionin’`, `conteract`) verified on crops as intentional rural dialect and left unmarked; both remaining `lowercase-after-stop` items on `p0015` (`fav. even`, `Mo. ob’t`) verified as intentional telegraphic business abbreviations.
- All 11 page-break hyphen joins (`compas-sion`, `mis-chief`, `Ed-ward`, `fool-ishest`, `de-frauded`, `de-grees`, `some-thing`, `fool-ish`, `ex-ertion`, `cal-culating`, `ab-sent`) verified as single non-compound words.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (scan & cache) | 2026-12-13 | — | 284 | Drive folder `15r3UdFL6JJZv2D4K6dx4YM8EsOQPUkKP` (8 parts, 58.0 MB); `cover.jpg` verified; 11 draft batches prepared (`p0005-p0277`) |
| Stage 2 (draft) | 2026-12-13 | Pro (`Model: "pro"`) | 273 | 273/273 complete, 0 recitation blocks, 100 normalized, 0 folio issues, 0 `〓`, all 22 chapter headings intact; 11 verify batches prepared |
| Stage 3 (verify + blind judge) | 2026-12-13 | Flash (`Model: "flash"`) + Pro judge | 273 | 9 Flash corr applied (0 skipped, 0 length outliers); all 3 unjudged markup edits (`p0015`, `p0033`, `p0054`) verified on scans and kept; 6 spots on 6 pages judged (`draft: 3, verified: 3`) |
| Stage 4 (preflight + worddiff + crops) | 2026-12-13 | — | 273 | `worddiff.py`: 70,331 words vs 72,058 `_djvu.txt`, 10 flagged (all library stamps/running headers/asterisk noise; `p0269` scan-checked), 0 dropped lines; all judge/observe items checked on 2.5× crops (25 `[[corr]]` added); `preflight --skip-epubcheck --skip-odt`: `0 to fix, 0 waived`; title page, copyright, all 22 chapter openings, letters (`p0015`, `p0022`, `p0105`, `p0240`–`p0241`, `p0267`), and Coleridge verse (`p0255`) spot-checked |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-13 | `preflight PASS: stoner-family-fulton v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, rare-forms 9, serial-commas 2, lowercase-after-stop 2 — tools@6d465ef32 2026-12-13` | periodic corpus audit | First publication (144th novel); 70,331 words, 25 `[[corr]]`, carousel cover added, HTML preview verified |
