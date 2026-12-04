# Strathmay: or, Scenes in the North — Honoria Scott (1813)

IA: `castleofstrathma01scot` (Vol. I, 212 leaves) and `castleofstrathma02sco` (Vol. II, 204 leaves) (University of Illinois Urbana-Champaign; 416 leaves total).
Eligibility: re-checked 2026-12-04: complete 500 ppi UIUC scans on IA with `_jp2.zip` in both volumes; original English novel published 1813 (reissued 1814 as *The Castle of Strathmay*); no free digital reading edition elsewhere (PG, Standard Ebooks, Wikisource, Faded Page, Online Books Page, Celebration of Women Writers) and no post-1914 non-POD print edition.

## Status
Stage reached: Published v1 (56th novel; preflight PASS, blind audit 30/30 recall / 0 real errors, HTML preview verified) | Next step: None

## Page map

### Volume I (`castleofstrathma01scot`, `p0000`–`p0211`, 212 leaves)
- `p0000` Delete (blank black) · `p0001` front board (untitled grey paper) · `p0002` inside front cover (UIUC bookplate) · `p0003`–`p0004` blank front endpapers
- `p0005` half-title (`STRATHMAY, / A TALE. / VOLUME I.`) · `p0006` verso publisher’s notice (“New Popular Novels just Published… by Honoria Scott”)
- `p0007` title page (`STRATHMAY: / OR / SCENES IN THE NORTH, / ILLUSTRATIVE OF / SCOTTISH MANNERS, &c. / A TALE. … Edinburgh: … 1813.`) · `p0008` blank title-page verso (IA watermark)
- `p0009`–`p0201` body text, pp. [5]–197 (Chapters I–XIV: Ch. I `p0009` [5], Ch. II `p0025` [21], Ch. III `p0046` [42], Ch. IV `p0054` [50], Ch. V `p0063` [59], Ch. VI `p0089` [85], Ch. VII `p0101` [97], Ch. VIII `p0115` [111], Ch. IX `p0131` [127], Ch. X `p0143` [139], Ch. XI `p0155` [151], Ch. XII `p0165` [161], Ch. XIII `p0176` [172], Ch. XIV `p0190` [186]; ends p. 197 `END OF VOL. FIRST.`)
- `p0202`–`p0205` blank rear endpapers · `p0206` back board · `p0207`–`p0211` Delete + colour/white cards

### Volume II (`castleofstrathma02sco`, `p1000`–`p1203`, 204 leaves)
- `p1000` Delete · `p1001` front board · `p1002` inside front cover (UIUC bookplate) · `p1003` blank front endpaper · `p1004`–`p1005` Delete (blurred/cropped retakes of Vol. II half-title; omitted) · `p1006` blank front endpaper
- `p1007` half-title (`STRATHMAY, / A TALE. / VOLUME II.`) · `p1008` blank verso · `p1009` title page (`VOL. II.`) · `p1010` blank verso (IA watermark)
- `p1011`–`p1117` body text, pp. [3]–109 (Ch. XV `p1011` [3], Ch. XVI `p1024` [16], Ch. XVII `p1063` [55], printed “Chapter XV.” `p1100` [92], printed “Chapter XVII.” `p1112` [104])
- `p1118`–`p1119` Delete (hand-obscured duplicate retakes of pp. 108–109, cleanly scanned on `p1116`–`p1117`; omitted)
- `p1120`–`p1149` body text, pp. 110–139 (Ch. XVIII `p1121` [111], Ch. XIX `p1134` [124], Ch. XX `p1148` [138])
- `p1150`–`p1151` Delete (hand-obscured duplicate retakes of pp. 138–139, cleanly scanned on `p1148`–`p1149`; omitted)
- `p1152`–`p1187` body text, pp. 140–175 (Ch. XXI `p1158` [146], Ch. XXII `p1167` [155], Ch. XXIII `p1176` [164]; ends p. 175 `FINIS.` + catchword `New`)
- `p1188`–`p1194` publisher’s catalogue (“New and Valuable Publications…”, pp. [1]–7; transcribed as `advertisements`)
- `p1195`–`p1197` blank rear endpapers · `p1198` back board · `p1199`–`p1203` Delete + colour/white cards

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`, 416 leaves) and 19 full-size leaves across both volumes (`p0001`, `p0005`–`p0009`, `p0050`, `p0100`, `p0150`, `p0200`–`p0202`, `p1009`, `p1011`, `p1017`, `p1100`, `p1112`, `p1165`, `p1187`) visually inspected 2026-12-04. Pagination is completely continuous across Vol. I (pp. [5]–197) and Vol. II (pp. [3]–175) with zero missing, clipped, or obscured text leaves; all three Vol. II scandata `Delete` pairs (`p1004`–`p1005`, `p1118`–`p1119`, `p1150`–`p1151`) confirmed to be duplicate/retake artifacts and omitted from transcription.

## Decisions
- `cover.jpg` cropped from full-size colour Vol. I title page (`p0007`, `519×1000`, JPEG q75) because the original paper boards (`p0001`) are untitled; suggested carousel `--kind title`.
- Transcribed leaf set: 381 leaves (`p0005`–`p0201` in Vol. I; `p1007`–`p1117`, `p1120`–`p1149`, `p1152`–`p1194` in Vol. II, including the 7-page Vol. II publisher’s catalogue as `advertisements`). Reading words: 51,200 (52,319 total in JSON).
- No long `ſ`, no running heads, no illustrations or decorative ornaments (only plain swelled rules). Printer’s signatures (`VOL. I. A`, `A 2`, etc.), marginal pencil notes, and catchwords (including `New` at the foot of p. 175 `p1187`) are omitted.
- Stage 3 Flash verification: discarded an initial `gemini-3-flash` batch 01–04 run after timestamps revealed bulk `NONE` rubber-stamping after `p0018`; ran all 381 pages cleanly through `gemini-3.8-flash-tiered` in strict 5-page groups (batches 01–16, 0 skipped patches).
- Scan-checked all 3 Flash `[[cont]]` removals (`p0022`, `p1013`, `p1027` — all 3 were flush-left continuations after full lines, so `[[cont]]` was restored) and all 5 Flash italic edits (`p0052`, `p0112`, `p0179`, `p1049`, `p1109` — all 5 restored to match the scans).
- Removed `[[cont]]` after mid-page `<verse>` on `p1115` and at complete-stanza page breaks (`p0195`, `p1016`, `p1018`, `p1020`, `p1022`, `p1165`, `p1166`), keeping `[[cont]]` on the 4 split stanzas (`p0189`, `p1017`, `p1019`, `p1021`).
- Verified all 19 `judge/report.txt` items, all `worddiff.py` flags (both volumes: 0 dropped lines; only IA OCR headers/garbles), all `preflight.py` observe lists, and a full A–Z corpus sweep on magnified scan crops: fixed `p0031` `iimportune` → `importune` (scan prints single `i`) and marked 50 unmistakable printer’s errors with `[[corr printed|corrected]]` (including foul-case `nèat`, `ànd`, `Clothēd`, turned/wrong letters `tbe`, `teaeh`, `approaehing`, `mcet`, `obstaele`, `fouud`, `Isabcl`, `Dcctor`, `vlllage`, `vuce`, `wnose`, `mouniain`, `Refleciions`, `lanquid`, `Jrvin`, `herfelf`, `Nnmbers`, `Self-1nstructor`, `noteo`, `or`, `Is`, `suck`, doubled/dropped/transposed letters `aappearance`, `alalready`, `metropopolis`, `employoyer`, `Alred`, `Euprasia’s`, `Duches’s`, `barcelet`, `eough`, `childood`, `delghted`, `resen ment`, `D chess`, `Thefirst`, `mistresess`, `actresess`, `instrucors`, `valutedinarian`, and stray/wrong stops `Mr,`, `city.`, `gave.`, `part.`, `of.`, `virtues,`, `girl,`). Left all period spellings and Scots dialect unmarked.
- Retained Volume II’s printed chapter misnumbering (`Chapter XV.` repeated p. 92 `p1100`, `Chapter XVII.` repeated p. 104 `p1112`) verbatim and documented it in `notes_on_text`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1. Fetch & prep | 2026-12-04 | — | 416 leaves (381 text) | IA UIUC scans cached to Drive; cover cropped from `p0007` |
| 2. Draft | 2026-12-04 | Gemini Pro (`gemini-4-neon-high`) | 381/381 (`p0005`–`p0201`, `p1007`–`p1194` excl. 6 `Delete` leaves) | 0 recitation blocks; normalized (`231` files normalized) |
| 3. Verify | 2026-12-04 | Gemini Flash (`gemini-3.8-flash-tiered`) | 381/381 (batches 01–16) | 39 corrections applied, 0 skipped; 3 `[[cont]]` and 5 italic edits checked & corrected on scans |
| 3. Blind judge | 2026-12-04 | Gemini Pro (`gemini-4-neon-high`) | 25 pp. (31 spots) | 16 draft / 14 verified / 1 neither (`p1018` `Clothēd`); all 19 report items checked on crops |
| 4. Worddiff & crops | 2026-12-04 | Gemini Pro (`gemini-4-neon-high`) | 381 pp. | `worddiff.py` clean (0 dropped lines); 74 magnified crop spots checked; 50 `[[corr]]` marked |
| 5. Blind audit | 2026-12-04 | Gemini Pro (`gemini-4-neon-high`) | 6 pp. (`p0032`, `p0093`, `p0181`, `p0192`, `p1035`, `p1037`) | 30/30 planted errors found (100% recall); 0 real errors, 0 candidates |
| 5. Preview & preflight | 2026-12-04 | — | 381 pp. | Preview HTML verified (`index.html`, `01.html`, `02.html`, `03.html`, `16.html`–`18.html`, `26.html`, `28.html`); `epubcheck` 0/0/0; ODT LibreOffice OK; `preflight.py` PASS |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-04 | `preflight PASS: strathmay-scott v1 — 0 to fix, 0 waived; to look at: hyphen-joins 12, joins 1, folios 2, quote-balance 3, verse-joins 4, rare-forms 31, serial-commas 4 — tools@818fac73 2026-12-04` | `6 pp., 30/30 recall, 0 real errors, 0 fixed` | Published v1 (56th novel); HTML preview verified (`--kind title`) |
