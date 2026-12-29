# The House of Graydon: A Novel — W. P. Needham (1888)

IA: `houseofgraydonno00need` (Library of Congress, 300 ppi; 288 leaves).
Eligibility: re-checked 2026-12-28 (see `data/queue.json`): original English novel published in 1888 (Richmond, Indiana: M. Cullaton & Co., Printers and Binders, 1 vol., 270 pp.). Complete LC scan with `_jp2.zip`, zero missing/duplicated/torn leaves, zero internal blank versos, ending on p. 270 (`p0276`) with “It’s time to quit.” / “The End.” No free digital reading edition elsewhere; no post-1914 print edition. Pre-1914 publication satisfies Rule 5.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, `worddiff` clean, observe lists verified on magnified crops) | Next step: `@verifier` review and `@publisher` publication.

## Page map
- `p0000`: colour card (`addToAccessFormats="false"` -> `hidden_leaves`)
- `p0001`: front cover (gold-stamped black cloth, extracted `--full` colour and cropped to `images/cover.jpg`, 650×1000)
- `p0002`: inside front cover with LC copyright deposit bookplate
- `p0003`–`p0006`: blank endpapers/flyleaves
- `p0007`: title page (*The House of Graydon. / A NOVEL. / By W. P. NEEDHAM, / AUTHOR OF / Phantasmagorian Theology, Etc. / RICHMOND, INDIANA: / M. CULLATON & CO., PRINTERS AND BINDERS. / 1888.*)
- `p0008`: copyright verso (`reading: false` in JSON only)
- `p0009`: dedication (*To my Darlings, CARL AND BESSIE...*)
- `p0010`: contents (Chapters I–XXIV, pp. 5–270)
- `p0011`–`p0276`: body text, printed pp. 5–270 (266 leaves; `p0276` ends “It’s time to quit.” / “The End.”)
- `p0277`–`p0285`: blank flyleaves/endpapers
- `p0286`: back cover
- `p0287`: colour card (`addToAccessFormats="false"` -> `hidden_leaves`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`) and full-size leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0010`, `p0011`, `p0050`, `p0100`, `p0150`, `p0231`, `p0276`) checked 2026-12-28; width range 1062–1150 px (0 outliers >80 px), height 1800 px; problems: none. Printer’s signature `-2-` on `p0011` omitted. Zero illustrations or ornaments.

## Decisions
- `source.hidden_leaves`: `[0, 287]` (strictly IA `_scandata.xml` `addToAccessFormats="false"` leaves).
- Drive cache subfolder `house-of-graydon-needham`: `1yeu67hQ_ib7ILVlvFyokrqdWhyKCPXrP` (9 zip parts, 64.2 MB, uploaded 2026-12-28).
- `images/cover.jpg`: cropped from full-size colour `p0001.jpg` (front cover, gold lettering clearly legible on pebbled black cloth).
- No internal blank versos; 270 text leaves (`p0007`–`p0276`).
- Inline markup review on unjudged Flash edits: reverted `p0042` (`<i>Creme de la Creme</i>`) and `p0054` (`<i>Three</i> Graces`) to match scan italics; kept `[[cont]]` removals on `p0034` (after `<verse>`) and `p0231` (verse start).
- `keep_hyphens`: `["p0201", "p0217"]` (`absent-minded`, `black-eyed`).
- Ten genuine printer’s errors verified on magnified crops and marked `[[corr printed|corrected]]`:
  - `p0055` (p. 49): `outsde` → `outside`
  - `p0060` (p. 54): `undivded` → `undivided`
  - `p0067` (p. 61): `familar` → `familiar`
  - `p0092` (p. 86): `facinating` → `fascinating`
  - `p0112` (p. 106): `accidentaily` → `accidentally`
  - `p0118` (p. 112): `heronie` → `heroine`
  - `p0121` (p. 115): `uot` → `not`
  - `p0254` (p. 248): `hand` → `hand.` (missing period before `He arose`)
  - `p0262` (p. 256): `saloou` → `saloon`
  - `p0270` (p. 264): `aud` → `and`
- Dialect spellings (`ubside`, `dinks`, `eef`, `fadder`, `’ternity`, `pervents`, `’alves`, `scriptur’`, `’dentify`) and `posie` verified on magnified crops and kept unmarked as printed.
- `missing-stop` observe items (`p0141` ×2, `p0253`, `p0260`, `p0261`) are all capitalized `His` referring to God.
- `worddiff` against IA `_djvu.txt`: `djvu=96678 ours=93844 flagged=15` — all 15 flagged items are LC stamp, running-head, or hyphen-split OCR noise; zero dropped lines or sentences.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-28 | Pro (`gemini-helium-medium` helpers `needham-draft-a`/`b`) | 270 (`p0007`–`p0276`) | 270/270 complete, 0 recitation fallbacks |
| Second pass | 2026-12-28 | Flash (`gemini-3.8-flash-tiered` helpers `needham-ver-a`/`b`) | 270 (`p0007`–`p0276`) | 47 corrections applied (28 words, 7 punct, 12 markup), 0 skipped |
| Blind judge | 2026-12-28 | Pro (`gemini-helium-medium` helper `needham-judge`) | 30 (35 spots) | `draft`: 27, `verified`: 8; rejected 8 bogus speck-accent edits; 7 medium-sure, 0 low-sure |
| Crop review | 2026-12-28 | main session on magnified crops | 18 rare/misprint + 3 unjudged + 3 judge spots | 10 `[[corr]]` marked, 9 dialect + `posie` kept, 2 italics reverted |
| Worddiff | 2026-12-28 | `tools/worddiff.py` | 270 | `djvu=96678 ours=93844 flagged=15` (all stamp/header noise, 0 dropped lines) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-28 | `preflight PASS: house-of-graydon-needham v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 4, verse-joins 2, rare-forms 10, serial-commas 1, missing-stop 5 — tools@dcf8b5b4d 2026-12-29` | corpus audit | Removed drop-head `# The House of Graydon.` on `p0011` per verifier review |
