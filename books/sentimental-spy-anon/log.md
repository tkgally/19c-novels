# The Sentimental Spy: A Novel — Anonymous (1773)

IA: `bim_eighteenth-century_the-sentimental-spy-a-n_1773_1` (Vol. I, 243 leaves), `bim_eighteenth-century_the-sentimental-spy-a-n_1773_2` (Vol. II, 263 leaves) (British Library 800 ppi microfilm scans; 506 total leaves).
Eligibility: re-checked 2026-12-06: Rule 1 complete 2-vol 800 ppi BL microfilm scans on IA (`_jp2.zip` in both vols., zero missing/torn/clipped leaves); Rule 2 original English novel, 1773 (1700–1913); Rule 3 no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, Online Books Page, or Google Search (only subscription ECCO); Rule 4 no post-1914 non-POD print edition (only 1773 T. Lowndes and Gale ECCO POD scan reprints; distinct from Alice Chetwynd Ley’s 1977 Regency romance); Rule 5 published 1773 (< 1914).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, HTML preview verified) | Next step: publish (`tools/publish.py sentimental-spy-anon`, `tools/carousel.py add sentimental-spy-anon --kind title`).

## Page map
- **Volume I (`p0000`–`p0242`, 243 leaves):**
  - `p0000` title page (*The Sentimental Spy: A Novel. In Two Volumes. Vol. I.* London: Printed for T. Lowndes, No 77, in Fleet-street. MDCCLXXIII.; foliate woodcut ornament `p0000-1.jpg`) · `p0001` blank verso
  - `p0002`–`p0020` pp. [1]–19 (`p0002` drop-head *The Adventures of a Footman.* / Chap. I; `p0014` p. 13 Chap. II)
  - `p0021`–`p0022` **omitted (waived)** — verified duplicate microfilm retake spread of pp. 18–19 (`p0019`–`p0020` kept)
  - `p0023`–`p0241` pp. 20–238 (`p0051` p. 48 Chap. III; `p0068` p. 65 Chap. IV; `p0093` p. 90 Chap. V; `p0110` p. 107 Chap. VI; `p0144` p. 141 Chap. VII; `p0185` p. 182 Chap. VIII; `p0218` p. 215 Chap. IX; `p0241` p. 238 ends `END OF THE FIRST VOLUME.` + BL date stamp `4 DE 58`)
  - `p0242` **omitted** — blank endpaper/flyleaf
- **Volume II (`p1000`–`p1262`, 263 leaves):**
  - `p1000` title page (*Vol. II.*; foliate woodcut ornament `p1000-1.jpg`, JSON-only) · `p1001` blank verso
  - `p1002`–`p1224` pp. [1]–223 (`p1002` drop-head *The Adventures of a Footman.* / Chap. X; `p1042` p. 41 Chap. XI; `p1047` p. 46 Chap. XII; `p1074` p. 73 printed `CHAP. XIV.` [compositor skipped XIII]; `p1110` p. 109 printed `CHAP. XIV.`; `p1185` p. 184 printed `CHAP. XIV.` [three consecutive chapters numbered XIV]; `p1224` p. 223 Chap. XVI)
  - `p1225`–`p1226` **omitted (waived)** — verified duplicate microfilm retake spread of pp. 222–223 (`p1223`–`p1224` kept)
  - `p1227`–`p1260` pp. 224–257 (`p1260` p. 257 ends `FINIS.`)
  - `p1261` T. Lowndes play catalogue (`PLAYS, 8vo. lately printed, 1s. 6d. each.`, JSON-only `advertisements`; BL date stamp `4 DE 58` omitted)
  - `p1262` **omitted** — blank endpaper/flyleaf

Scan check: all 13 contact sheets, PIL pixel-extent height/aspect scan across all 506 leaves, and 23 full-size leaves inspected 2026-12-06; problems: none (2 verified duplicate retake spreads `p0021`–`p0022` and `p1225`–`p1226` omitted and waived in `book.json`; Vol. II compositor chapter misnumbering XIV/XIV/XIV preserved and noted in `notes_on_text`).

## Decisions
- Cover image (`images/cover.jpg`, 586×1000) cropped from full-size Vol. I title page (`p0000`); use `--kind title` for `carousel.py`.
- Title-page foliate woodcut ornaments cropped from full-size `p0000` (`images/p0000-1.jpg`, 598×600) and `p1000` (`images/p1000-1.jpg`, 600×587), listed in `book.json` `ornaments`.
- Omitted blank flyleaves (`p0242`, `p1262`) and verified duplicate retake spreads (`p0021`–`p0022` repeating pp. 18–19; `p1225`–`p1226` repeating pp. 222–223, waived under `leaves`), leaving 500 transcribed leaves (`p0000`–`p0020`, `p0023`–`p0241`, `p1000`–`p1224`, `p1227`–`p1261`).
- Added `"keep_hyphens": ["p0015", "p0176"]` (`pack-horse`, `heart-breaking`).
- Applied modern multi-paragraph quotation-mark opening (`“With`) on `p1084` (Vol. II p. 83) where Rhimer’s speech continues across a paragraph break from `p1083` to `p1086`, noted in `notes_on_text`.
- Crop-verified all 8 blind-judge spots, all 8 draft `[[corr]]` tags, all 18 `quote-balance` spots, all 11 `rare-forms`, and a full corpus-based OOV + 2-letter + `f↔s` long-`ſ` sweep across all 500 pages: marked **44** crop-verified `[[corr]]` printer’s errors (4 wrong-sort `f`/`ff` prints `efteemed`, `felf`, `fake`, `neceffary`; 10 letter/word misprints `avaricous`, `marrrying`, `iourney`, `autagonist`, `paneygric`, `stilb`, `stcck`, `efficacey`, `cf`, `ro`, `ocasionally`, `nieghbour`, `Disdressed`, `Robin--Hood`, plus 4 missing word spaces `couldbe`, `pretensionsto`, `wasof`, `asgreatan`; and 22 plainly missing/stray quotation marks), while keeping genuine 1773 spellings and dialect (`galantry`, `galant`, `aked`, `splounce`, `sobboth`, `parjuries`, `tooths`, `Worshippess`, `Mrs. Goff`, `F——y`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-06 | Gemini Pro (`pro`) | 500 | 20 batches of 25 (`p0000`–`p0020`, `p0023`–`p0241`, `p1000`–`p1224`, `p1227`–`p1261`); 0 recitation blocks; `check-draft` 500/500; `normalize.py` changed 45 files |
| Verify | 2026-12-06 | Gemini Flash (`flash`) | 500 | 20 batches of 25; `apply-verify` 500/500, 9 corrections applied, 0 skipped, 0 `[[cont]]` changes, 0 length outliers; reverted 1 spurious italic edit (`p1191` `impertinent` confirmed roman on scan); 8 spots on 7 pages queued for blind Pro judge |
| Judge | 2026-12-06 | Gemini Pro (`pro`) | 7 (8 spots) | `draft: 4, verified: 4`; all 8 spots + 4 `judge/report.txt` items verified on 2× scan crops (`efteemed`, `felf`, `fake`, `neceffary` confirmed wrong-sort `f`/`ff` and marked `[[corr]]`; `mutilated, statue` comma and dash lengths confirmed) |
| QA & Preflight | 2026-12-06 | Main worker (`spy`) | 500 | `worddiff.py` vs. `_djvu.txt` across both vols.: 0 dropped lines/words; full `f↔s` long-`ſ`, 2-letter, and corpus OOV sweeps + zoomed crops; 44 crop-verified `[[corr]]`; HTML preview (`index.html`, `01.html`–`19.html`) visually verified; 58,952 reading words (59,212 total), 21 divisions (19 reading) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-06 | `preflight PASS: sentimental-spy-anon v1 — 0 to fix, 4 waived; to look at: hyphen-joins 18, folios 1, accents 1, rare-forms 6, lowercase-after-stop 1 — tools@e01adb14 2026-12-06` | Corpus periodic (`quality_audit.py`) | First publication ready (`wip/sentimental-spy-anon/preflight.txt`) |
