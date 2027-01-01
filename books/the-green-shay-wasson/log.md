# The Green Shay — George S. Wasson (1905)

IA: `greenshay00wass` (Boston Public Library; 360 ppi; 338 leaves, `p0000`–`p0337`).
Drive cache: folder `1Wp5ZJ1DxudrN8CB_7YYYR3DCoZixxS1a` (9 parts, 63.9 MB, uploaded 2027-01-01).
Eligibility: re-checked 2027-01-01: English maritime novel by George S. Wasson (1855–1932), published October 1905 by Houghton, Mifflin and Company (Boston and New York; The Riverside Press, Cambridge). Complete 360 ppi BPL scan with `_jp2.zip`. `check_duplicate.py` PASS: 0 matches >= 10.0% across 431 published novels (highest: `henderson-young`, 0.02%, 8/32130 shared 8-word sequences).

## Status
Stage reached: Stage 4 complete | Next step: Publish (`tools/publish.py`)

## Page map
- `p0000` colour card (`addToAccessFormats=false`, hidden)
- `p0001` front cover (cropped to `images/cover.jpg`)
- `p0002` blank pastedown / flyleaf
- `p0003` BPL bookplate
- `p0004` IA digitization notice
- `p0005`–`p0007` blank leaves
- `p0008` publisher list (“By George S. Wasson”)
- `p0009` half-title (“THE GREEN SHAY”) — `reading: false`
- `p0010`–`p0011` blank leaves (`[[blank]]` written directly)
- `p0012` frontispiece (“THERE WAS A SMOTHERED CRASH”, by G. S. Wasson; cropped to `images/p0012-1.jpg`)
- `p0013`–`p0014` tissue guards (`addToAccessFormats=false`, hidden)
- `p0015` title page (Riverside Press device cropped to `images/p0015-1.jpg`)
- `p0016` copyright (“COPYRIGHT 1905 BY GEORGE S. WASSON / Published October 1905”) — `reading: false`
- `p0017` Contents (14 chapters, pp. 1–288 + note on prior serial appearance in *The Youth’s Companion* and *The Outlook*) — `reading: false`
- `p0018` blank verso of Contents (`[[blank]]` written directly)
- `p0019`–`p0323` body text, printed pp. 1–[305] (Chapter I opening `p0019` = p. 1 through Chapter XIV end `p0323` = unnumbered p. 305)
- `p0324` Riverside Press colophon — `reading: false`
- `p0325`–`p0330` publisher’s advertisements (skipped)
- `p0331`–`p0334` blank leaves (skipped)
- `p0335` rear barcode pastedown (skipped)
- `p0336` back cover (skipped)
- `p0337` colour card (`addToAccessFormats=false`, hidden)

`hidden_leaves`: `[0, 13, 14, 337]` (strictly matching IA `_scandata.xml` `addToAccessFormats="false"`).

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) and 15 full-size leaves inspected 2027-01-01. Continuous printed pagination in `_scandata.xml` with zero gaps and zero duplicates. PIL ink-extent scan across `p0019`–`p0322` (median 1392 px of 1800 px) flagged only 6 genuine short chapter-ending pages (`p0107`, `p0153`, `p0211`, `p0244`, `p0277`, `p0305`). Problems: none.

## Decisions
- Front cover `p0001` used as `images/cover.jpg` (591×1000, crisp gilt lettering and coloured illustration of a green shay boat; small BPL spine-wrap label on left edge does not obscure title/author).
- Frontispiece `p0012` renamed to `images/p0012-1.jpg` (666×1000, `--gray`, framed plate by G. S. Wasson).
- Title-page Riverside Press device renamed to `images/p0015-1.jpg` (471×600, `--gray`).
- Blank leaves `p0010.txt`, `p0011.txt`, and `p0018.txt` written with `[[page ?]]` + `[[blank]]`.
- Repeated drop-head title `[[center]] THE GREEN SHAY` removed above `# I` on `p0019.txt`.
- Judge/inline markup scan checks (2027-01-01):
  - `p0231`: judge confirmed `come aboard of us chock aft` (kept `of`).
  - `p0211`: removed erroneous Flash-added `[[cont]]` (`p0210` ends complete sentence/paragraph).
  - `p0097`, `p0101`: removed erroneous Flash-added `<i>…</i>` on footnotes (all footnotes in the book are printed roman).
  - `p0311`: restored printed `<i>done</i>` erroneously stripped by Flash.
  - `p0157`: kept `<i>him</i>!` with roman exclamation point.
  - `p0212`: omitted stray baseline printer’s period/speck between `W<sc>ith</sc>` and `most` (verified on magnified crop).
  - `p0169`: marked printed missing closing quote as `[[corr over.|over.”]]`.
  - `p0227`: magnified crop confirmed genuine printed acute accent in `yoú!` (kept as printed).
  - `p0030`: verified printed triple opening quote in Captain Trunnel’s paper readout (`“Average… “Bigness… “Bigness…`), kept as printed.
  - `p0062` (`bedide`), `p0069` (`dredful`, `cal’lating`), `p0223` (`beaft`), `p0057` (`skift`), `p0077` (`sprits’l`), `p0202` (`lowery`), `p0246` (`et al. helped`): all verified genuine dialect/nautical spellings or abbreviations as printed.
- `keep_hyphens`: `["p0074", "p0241", "p0280", "p0293"]` (`gurry-pens`, `fast-driving`, `road-tax`, `long-legged`).
- `worddiff.py`: `djvu=74013 ours=71703 flagged=12` — 0 dropped body text; all 12 flags are front-matter/woodcut/running-head OCR noise or omitted back-matter ads (`p0324`+).
- 256 fallback pages (`p0024–p0063, p0089–p0113, p0119–p0138, p0154–p0324`) recorded in `book.json` `notes_on_text`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2027-01-01 | — | 338 leaves (311 drafted) | IA fetch, greyscale prep, 9 contact sheets, Drive cache (9 parts), 3 images cropped, 13 draft batches |
| Draft | 2027-01-01 | Gemini Pro + `ocr_fallback.py` (Tesseract + Pro JSONL) | 311 | 55 Pro direct + 256 `ocr_fallback.py` (0 blocks) |
| Verify | 2027-01-01 | Gemini Flash | 311 | 13 corrections (caught & fixed skipped patches on `p0100`, `p0273`, `p0285`) |
| Judge | 2027-01-01 | Gemini Pro (blind) | 4 (5 spots) | `{'verified': 4, 'draft': 1}`; `p0231` kept draft `of` |
| Stage 4 | 2027-01-01 | — | 314 page files | `book.json` finalized, scan spot checks, `worddiff.py` OK, `preflight.py` PASS |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: the-green-shay-wasson v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, quote-balance 1, contents 2, accents 1, rare-forms 20, serial-commas 1, lowercase-after-stop 1 — tools@69bc8052c 2027-01-01` | — | Ready for publish |
