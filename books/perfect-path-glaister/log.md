# The Perfect Path — Elizabeth Glaister (1884)

IA: `perfectpathnovel01glai` (Vol. I, 306 leaves; IA `imagecount` 304), `perfectpathnovel02glai` (Vol. II, 288 leaves; IA `imagecount` 284) — University of Illinois Urbana-Champaign, 500 ppi (594 total archive leaves).
Eligibility: checked 2026-12-07 (queue) and confirmed on scans 2026-12-08: complete 2-volume 1884 London Smith, Elder, & Co. first edition (`VOL. I.` and `VOL. II.` verified on title pages `p0009` and `p1009`); original English novel; no free digital reading edition elsewhere; only POD scan reprints (Hansebooks) after 1914; author Elizabeth Glaister (1839–1892, ODNB).

## Status
Published v1 (`books/perfect-path-glaister`, 2026-12-08) — 94th published novel (`carousel.py add --kind title`).

## Page map
- **Vol. I (`p0000`–`p0305`, printed pp. [1]–281, Chapters I–XV):**
  - `p0000`: dark scan (IA `Delete`, hidden)
  - `p0001`: front cover (dark forest-green cloth with black-stamped `THE PERFECT PATH`)
  - `p0002`–`p0006`: inside front board (UIUC bookplate `823 / G45p / v.1`), blank endpapers and flyleaves
  - `p0007`: half-title (`THE PERFECT PATH / VOL. I.`)
  - `p0008`: blank verso
  - `p0009`: title page (`THE PERFECT PATH / A NOVEL / BY / ELIZABETH GLAISTER / ... / IN TWO VOLUMES / VOL. I. / LONDON / SMITH, ELDER, & CO., 15 WATERLOO PLACE / 1884 / [All rights reserved]`)
  - `p0010`: blank verso (tagged `Copyright` in IA scandata, visually blank)
  - `p0011`: Contents of the First Volume (Chapters I–XV, pp. 1–262; pencil call no. `823 / G45p / v.1` in upper left)
  - `p0012`: blank verso
  - `p0013`–`p0293`: body text, printed pp. [1]–281 (281 leaves; continuous throughout; note printer’s folio transposition on `p0055` opening Chapter III, printed `34` instead of `43`, sitting cleanly between `p0054` [p. 42] and `p0056` [p. 44]; `p0225`–`p0293` verified continuous pp. 213–281; `p0293` ends with `END OF THE FIRST VOLUME.` and Spottiswoode & Co. colophon)
  - `p0294`: blank verso of p. 281
  - `p0295`–`p0296`: publisher’s advertisements (Smith, Elder, & Co.: W. M. Thackeray 24-vol. edition; Miss Thackeray, Brontë sisters, Mrs. Gaskell)
  - `p0297`–`p0300`: blank rear flyleaves, rear pastedown, rear cloth cover (UIUC barcode)
  - `p0301`–`p0305`: `Delete`, Color Cards, White Cards (hidden)
  - IA `hidden_leaves`: `[0, 301, 302, 303, 304, 305]`
- **Vol. II (`p1000`–`p1287`, printed pp. [1]–264, Chapters XVI–XXIX):**
  - `p1000`: dark scan (IA `Delete`, hidden)
  - `p1001`: front cover (dark forest-green cloth with black-stamped `THE PERFECT PATH`)
  - `p1002`–`p1006`: inside front board (UIUC bookplate `823 / G45p / v.2`), blank endpapers and flyleaves
  - `p1007`: half-title (`THE PERFECT PATH / VOL. II.`)
  - `p1008`: blank verso
  - `p1009`: title page (`VOL. II.`, matching Vol. I imprint)
  - `p1010`: blank verso
  - `p1011`: Contents of the Second Volume (Chapters XVI–XXIX, pp. 1–243; pencil call no. `823 / G45p / v.2`)
  - `p1012`: blank verso
  - `p1013`–`p1079`: body text, printed pp. [1]–67 (67 leaves)
  - `p1080`–`p1081`: **EXCLUDED** — IA `Delete` uncropped duplicate re-shoots of printed pp. 66–67 (`p1078`–`p1079`)
  - `p1082`–`p1278`: body text, printed pp. 68–264 (197 leaves; exact textual continuity from `p1079` [p. 67, “the difficulty”] to `p1082` [p. 68, “is admittedly immense”]; note printer’s folio typo on `p1204`, printed `180` instead of `190`, sitting cleanly between `p1203` [p. 189] and `p1205` [p. 191]; `p1278` ends with `THE END.` and Spottiswoode & Co. colophon)
  - `p1279`–`p1282`: blank rear flyleaves, rear pastedown, rear cloth cover (UIUC barcode)
  - `p1283`–`p1287`: `Delete`, Color Cards, White Cards (hidden)
  - IA `hidden_leaves`: `[0, 80, 81, 283, 284, 285, 286, 287]`
- **Active transcription range (`--pages`):** `p0007-p0296,p1007-p1079,p1082-p1278` (560 leaves: 553 printed pages + 7 blank versos `p0008`, `p0010`, `p0012`, `p0294`, `p1008`, `p1010`, `p1012`).
- **Scan check (2026-12-08):** All 15 contact sheets (`sheet-01.jpg`–`sheet-15.jpg`) visually inspected; PIL pixel-extent height/width and dark-corner check run across all 594 leaves (0 corrupt images, 0 torn/clipped/missing active leaves; only dark-corner body hits are excluded `Delete` duplicates `p1080`–`p1081`; all 8 short text-height pages are normal chapter endings); 26 full-size leaves visually inspected in Stage 1, plus 38 magnified scan crops and 9 additional full-page spot-reads in Stage 4.

## Decisions
- **Cover image:** Front cloth board (`p0001`, dark forest green with black-stamped lettering) has very low contrast even in full colour, so Volume I’s crisp title page (`p0009`) is used for `images/cover.jpg` (597×1000 px, 39.5 KB, visually verified).
- **Ornaments / illustrations:** None. No plates or illustrations; the small generic Spottiswoode diamond-rule dividers on Contents (`p0011`, `p1011`) and drop-head openings (`p0013`, `p1013`) are omitted as standard printer’s rules.
- **Judge crop verification (all 8 judge spots + 3 unjudged Flash `<sc>` edits verified on 2.5× crops):**
  - Confirmed 3/8 judge decisions (`p0147` `!’”` -> marked `[[corr !’”|!”’]]`; `p1013` `Philòsophy` -> marked `[[corr Philòsophy|Philosophy]]`; `p1054` `Lettice`) and all 3 Flash `<sc>` edits on `p0295` (`G<sc>eorge du</sc> M<sc>aurier</sc>`).
  - Overrode **5/8 judge decisions** on 2.5× crops where Flash/judge mistook nicked/damaged type or an ink speck for different punctuation/letters: `p0069` (`understand this—your`, single nicked em-dash), `p0236` (`fell`, chipped `l` with intact top/bottom serifs, not `fel!`), `p0295` (`R.A.,`, stubby comma after `R.A.`, not `R.A..`), `p1099` (`again as she went`, stray ink speck in normal word space, not `as.`), `p1120` (`on the way—only`, single nicked em-dash).
  - Also verified `p1023` (`tried on the hat`) on 2.5× crop: broken arch of `h` with intact `h` width and horizontal foot-serif, fixed from `tl.e` to `the`.
- **Printer’s errors corrected (`22` `[[corr]]` marks, all confirmed on 2.5× crops):** `p0061` (`plain|plain.`), `p0075` (`know.|know.’`), `p0081` (`everything.|everything.’`), `p0147` (`!’”|!”’`), `p0148` (`moralise.”|moralise.’`), `p0153` (`life!|life!’`), `p0160` (`Mrs|Mrs.`), `p0180` (`Mrs|Mrs.`), `p0277` (`Vicar.’|Vicar.`), `p1013` (`Philòsophy|Philosophy`), `p1043` (`difference!|difference!’`), `p1117` (`after all?|after all?’`), `p1138` (`out’|out.’`), `p1155` (`the the|the`), `p1173` (`asked|asked.`), `p1189` (`she|‘she`), `p1203` (`he that|that he`), `p1212` (`then|then.`), `p1219` (`iusecurities|insecurities`), `p1232` (`works!|works!’`), `p1250` (`quarte|quarter`), `p1263` (`her.’|her.`).
- **Authentic print features kept unmarked (confirmed on crops):** `p0045` `rebellions`, `p0102` `affectionnate` (intentional joke following Cordelia’s spelling question on pp. 62–63) & `delver`, `p0112` `riling`, `p1122` Chapter XXII opening `As` (lowercase `s` in print, unlike the other 28 chapters’ small caps), `p1148` `veut`, `p1228` `recal`, `p1231` `couvert`, `p1270` `stablished`.
- **Page-break compounds (`keep_hyphens`):** `["p0047", "p0111", "p0249", "p1112", "p1139"]` (`self-restraint`, `new-comer`, `good-to-eat`, `weak-minded`, `over-excitement`).
- **Front matter & small-caps polish:** Split 2-line `AUTHOR OF …` credit onto two `[[center]]` lines on `p0009` and `p1009`; fixed `<sc>` capitalization on `p0102` (`D<sc>earest</sc> A<sc>unt</sc> S<sc>usie</sc>` and `C<sc>ordelia</sc> A<sc>shby</sc>`).
- **Drive cache:** Uploaded 13 zip parts (95.2 MB, 594 page images + `leaves.json`) to Drive folder `perfect-path-glaister` (`1wr4banylwLVmFxkl6qxLUJLmGTfuVaNN`), recorded in `source.json`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (prep) | 2026-12-08 | — | 594 raw / 560 active | Verified complete; Drive cache `1wr4banylwLVmFxkl6qxLUJLmGTfuVaNN` (13 parts); 23 Pro draft batches prepared |
| Draft | 2026-12-08 | Gemini Pro | 560 | 560/560 direct (0 recitation blocks); normalized |
| Second pass | 2026-12-08 | Gemini Flash | 560 | 11 edits applied (0 skipped); 3 unjudged `<sc>` edits (`p0295`) verified on crop |
| Blind judge | 2026-12-08 | Gemini Pro | 8 (8 spots) | All 8 verified on 2.5× crops: 3 confirmed (`p0147`, `p1013`, `p1054`), 5 overridden (`p0069`, `p0236`, `p0295`, `p1099`, `p1120`) |
| Stage 4 QA | 2026-12-08 | — | 560 | `worddiff.py` 0 dropped lines/words across both vols. (90,725 total / 89,458 reading words); 38 crops + 9 full-page spot-reads; 22 `[[corr]]` marks; pure-Python preflight `0 to fix, 0 waived`; HTML preview inspected |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-08 | `preflight PASS: perfect-path-glaister v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, folios 5, accents 7, rare-forms 6, serial-commas 2, missing-stop 4, catchwords 1 — tools@3b534109 2026-12-08` | Corpus sampled audits (`data/audits.json`) | 94th published novel; 2 vols. combined; 560 active leaves (89,458 reading words); 22 `[[corr]]` marks; title-page carousel (`--kind title`). |
