# Country Quarters: A Novel — Marguerite, Countess of Blessington (1850)

IA: `countryquartersn00bles` (Vol. I, 354 leaves), `countryquartersn00bles_0` (Vol. II, 316 leaves), `countryquartersn00bles_1` (Vol. III, 390 leaves) — Harry Ransom Center, University of Texas at Austin (2025 scans, `_jp2.zip`). Total 1,060 leaves; 1,022 transcribed leaves.

Eligibility: re-checked 2027-01-01. English 3-volume novel published posthumously in 1850 (London: William Shoberl) with a Memoir by her niece, Miss Power (M. A. P.). Distinct from `grace-cassidy-blessington` and `two-friends-blessington` (and rejected `repealersnovel00bles`). `check_duplicate.py --ia countryquartersn00bles countryquartersn00bles_0 countryquartersn00bles_1`: PASS (0 matches >= 10.0% across 421 published novels; highest `grace-cassidy-blessington` at 0.01%, 15/147372 shared 8-word sequences).

## Status
Stage reached: Stage 4 complete — preflight PASS, ready to publish | Next step: `@publisher` publish `country-quarters-blessington` v1

## Page map
### Volume I (`countryquartersn00bles`, offset 0, `hidden_leaves: [0, 353]`)
- `p0000` colour card (hidden)
- `p0001` plain grey front cover with dark cloth spine (no title)
- `p0002` pastedown with Michael Sadleir bookplate and second bookplate
- `p0003` flyleaf with ink inscription
- `p0004` blank verso
- `p0005` half-title (`COUNTRY QUARTERS. / VOL. I.`)
- `p0006` copyright caution notice (`CAUTION.`)
- `p0007` IA digitization card (skip)
- `p0008` frontispiece lithograph portrait of Countess of Blessington (`images/p0008-1.jpg`)
- `p0009` title page (`images/cover.jpg`)
- `p0010` title-page verso (tiny printer’s imprint; check during draft)
- `p0011`–`p0031` Memoir of the Countess of Blessington by M. A. P. (pp. [iii]–xxiii)
- `p0032` Monumental Inscriptions (p. xxiv)
- `p0033`–`p0344` Chapters I–XIX, pp. [1]–312 (ending `END OF VOL. I.` + printer’s imprint)
- `p0345`–`p0348` Whittaker & Co. publisher’s advertisements (4 pp., omitted)
- `p0349`–`p0352` endpapers / back cover (omitted)
- `p0353` colour card (hidden)

### Volume II (`countryquartersn00bles_0`, offset 1000, `hidden_leaves: [0, 315]`)
- `p1000` colour card (hidden)
- `p1001`–`p1003` cover / bookplates / flyleaf (omitted)
- `p1004` IA digitization card (skip)
- `p1005` title page (Vol. II, JSON only)
- `p1006` title-page verso (check during draft)
- `p1007`–`p1310` Chapters I–XX, pp. [1]–304 (ending `END OF VOL. II.` + printer’s imprint)
- `p1311`–`p1314` endpapers / back cover (omitted)
- `p1315` colour card (hidden)

### Volume III (`countryquartersn00bles_1`, offset 2000, `hidden_leaves: [0, 389]`)
- `p2000` colour card (hidden)
- `p2001`–`p2003` cover / bookplates / flyleaf (omitted)
- `p2004` IA digitization card (skip)
- `p2005` title page (Vol. III, JSON only)
- `p2006` title-page verso (check during draft)
- `p2007`–`p2381` Chapters I–XXVII, pp. [1]–375 (ending `THE END.` + printer’s imprint)
- `p2382` blank (omitted)
- `p2383`–`p2384` W. Shoberl publisher’s advertisements (2 pp., omitted)
- `p2385`–`p2388` endpapers / back cover (omitted)
- `p2389` colour card (hidden)

Scan check: all 27 contact sheets (`sheet-01.jpg`–`sheet-27.jpg`) and 16 full-size leaves (`p0001`, `p0005`, `p0006`, `p0008`, `p0009`, `p0011`, `p0031`, `p0032`, `p0033`, `p0344`, `p1005`, `p1007`, `p1310`, `p2005`, `p2007`, `p2381`) checked 2027-01-01; pure-PIL pixel-extent height scan run across all 1,060 leaves. Continuous printed pagination confirmed in all three volumes (Vol. I: 2–312; Vol. II: 2–304; Vol. III: 2–375). Problems: none (every short ink-span leaf is front/back matter or a chapter-end page).

## Decisions
- `images/cover.jpg`: Volume I title page (`p0009`), since front cover `p0001` is plain grey board with no readable title.
- `images/p0008-1.jpg`: full-colour lithograph frontispiece portrait of the Countess of Blessington with facsimile signature (R. J. Hamerton).
- `p0005`, `p0006`, `p0008`–`p0344`, `p1005`–`p1310`, `p2005`–`p2381` selected for transcription (1,022 leaves total); rear publisher’s ads (`p0345`–`p0348`, `p2383`–`p2384`) omitted.
- Transcribed page-verso leaves `p0010`, `p1006`, `p2006` included in draft range so no printer’s imprint is missed.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2027-01-01 | pro | 1,022 (`p0005`–`p0006`, `p0008`–`p0344`, `p1005`–`p1310`, `p2005`–`p2381`) | 41 batches, 0 refused, 570 normalized |
| Verify | 2027-01-01 | flash | 1,022 | 41 batches, 31 applied, 1 skipped, 19 judge spots |
| Judge | 2027-01-01 | pro | 19 spots on 19 pages | `draft: 4, verified: 15`; 9 report items + 3 `[[cont]]` + 7 inline markup checked on full-size scans |
| Stage 4 | 2027-01-01 | — | 1,022 (~190,435 words) | `worddiff.py`: p0 `djvu=64102 ours=61344 flagged=4`, p1 `djvu=59528 ours=58079 flagged=6`, p2 `djvu=77985 ours=75511 flagged=5` (0 dropped lines); 15 `[[corr]]` + 1 `[[supplied de]]` (`p1189`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: country-quarters-blessington v1 — 0 to fix, 1 waived; to look at: hyphen-joins 26, folios 2, quote-balance 28, accents 5, misprints 2, rare-forms 2, serial-commas 4, missing-stop 1, catchwords 3 — tools@bfa68489f 2027-01-01` | — | First publication; `epubcheck` 0/0/0, ODT OK; 1 waiver (`leaves` `p0007` IA card) |
