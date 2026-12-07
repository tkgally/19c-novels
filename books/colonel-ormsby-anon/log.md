# Colonel Ormsby; or, The Genuine History of an Irish Nobleman, in the French Service — Anonymous (1781)

IA: `bim_eighteenth-century_colonel-ormsby-or-the-g_1781_1` (Vol. I, 185 leaves) and `bim_eighteenth-century_colonel-ormsby-or-the-g_1781_2` (Vol. II, 218 leaves) — Internet Archive Eighteenth-Century microfilm scans of the Harvard College Library copy (403 leaves total; `hidden_leaves: []` in both volumes).
Drive cache: folder `colonel-ormsby-anon` (`1_RckudtYmuFhUUnbHWQ807_6OTmiFV0t`), 11 zip parts (82.4 MB); folder ID and all 11 part IDs verified exact match against `gdrive readonly ls`.
Eligibility: Checked 2026-12-07 (`data/queue.json`): complete 2-volume IA Eighteenth-Century scans (403 images, `_jp2.zip`, `_scandata.xml`, `_djvu.txt`, 0 gaps, 0 hidden leaves); original 1781 English epistolary novel; no free digital reading edition elsewhere; no post-1914 non-POD print edition.

## Status
Stage reached: Published v1 (2026-12-07) | Next step: —

## Page map
- **Volume I (`p0000`–`p0184`, 185 leaves):**
  - `p0000`: Title page (`COLONEL ORMSBY; OR THE GENUINE HISTORY OF AN IRISH NOBLEMAN, IN THE FRENCH SERVICE.`, epigraph from Dr. Watts, `VOL. I.`, `LONDON: Printed for J. MACGOWAN, No. 27, Pater-noster-Row. 1781.`).
  - `p0001`: Blank verso (Harvard College Library stamp, June 30, 1932, and call number in pencil).
  - `p0002`: Unnumbered p. [1], drop-head `COLONEL ORMSBY.` beneath plain printer’s rule, opening of `LETTER I. Colonel Ormsby to Mr. Neville.`.
  - `p0003`–`p0184`: Printed pp. 2–183 continuous (Letters I–XLIII, interspersed with unnumbered `The Answer.`, `Billet from …`, `Another Billet.`, `A Billet,`). Footnote on `p0174` (p. 173). Ends on `p0184` (p. 183) with `End of the First Volume.`.
- **Volume II (`p1000`–`p1217`, 218 leaves):**
  - `p1000`: Title page (`VOL. II.`, identical imprint).
  - `p1001`: Blank verso (Harvard College Library stamp).
  - `p1002`: Unnumbered p. [1], drop-head `COLONEL ORMSBY.` beneath plain printer’s rule, opening of `LETTER XLIV. Lady Beaumont to Colonel Ormsby.`.
  - `p1003`–`p1212`: Printed pp. 2–211 continuous (Letters XLIV–XCIV, interspersed with `The Answer.`, `Billet from …`, `Billet of Answer.`; editorial note `⁂` above Letter XCIV on `p1210` [p. 209]). Ends on `p1212` (p. 211) with `FINIS.`.
  - `p1213`: Blank verso of p. 211.
  - `p1214`–`p1217`: 4 unnumbered pages of publisher’s advertisements (`BOOKS printed for J. MACGOWAN, No. 27, Pater-noster-Row.`, Items I–VII).
- **Scan check:** Inspected all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`, 403 leaves), 26 full-size leaves across both volumes (`p0000`, `p0001`, `p0002`, `p0003`, `p0030`, `p0060`, `p0100`, `p0150`, `p0174`, `p0180`, `p0184`, `p1000`, `p1002`, `p1010`, `p1025`, `p1033`, `p1053`, `p1054`, `p1108`, `p1196`, `p1207`, `p1210`, `p1212`, `p1213`, `p1214`, `p1217`), `scandata.xml` pagination, and a full-volume Python pixel-extent/torn-corner/duplicate scan on 2026-12-07. Verdict: **CLEAN PASS** — 0 missing pages, 0 duplicates, 0 torn corners, 0 clipped lines, 0 hidden leaves.

## Decisions
- `images/cover.jpg`: cropped from full-size Vol. I title page `p0000` (`560×1000`, JPEG q75, visually verified). No plates, illustrations, or decorative ornaments (the opening bars on `p0002` and `p1002` are plain printer’s rules).
- **Multi-volume structure:** Combined into a single digital volume with `parts` (`Volume I` before `p0002`, `Volume II` before `p1002`), Vol. I title page `p0000` (`kind: "titlepage"`), Vol. II title page `p1000` (`kind: "front", reading: false`), and Vol. II publisher’s ads `p1214`–`p1217` (`kind: "advertisements", reading: false`). Compiles cleanly to **131 divisions** (`129` reading, `2` JSON-only).
- **Heading consistency & spot-read fixes:**
  - Normalized all unnumbered replies/billets (`p0092` `# <i>The Answer.</i>`, `p0156`, `p0161`, `p0167`, `p0170`, `p0174`) to top-level `# ` headings matching all other unnumbered replies/billets; kept `p0035` `## <i>The History of Lady Beaumont.</i>` as a sub-heading inside Letter IX.
  - Spot-read title pages (`p0000`, `p1000`), openings (`p0002`, `p1002`), verse (`p0084`–`p0085`, `p0142`, `p0145`, `p0152`, `p1044`, `p1053`–`p1054`, `p1056`, `p1067`, `p1072`), notes (`p0174`, `p1210`), endings (`p0184`, `p1212`), and ads (`p1214`–`p1217`): restored `Pater-noster-Row.` (`p0000`, `p1000`), moved period outside `</sc>` on `p0184` (`V<sc>olume</sc>.`), and restored printed colon `Farsi più vive io sento:` on `p1067`.
- **Judge & Flash verification (all 30 judged spots + 1 unjudged `p0039` checked on 3×–4× zoomed crops):**
  - Confirmed unjudged Flash edit `p0039` (`Paris incognito`, roman on scan).
  - **7 judge overturns:** `p0051` (`D<sc>ubois</sc>.` → `DUBOIS.`, uniform spaced caps), `p0126` (`into——heavens!` → `into—heavens!`, 3-hyphen em dash), `p1047` (`E<sc>loisa</sc> B<sc>eaumont</sc>.` → `ELOISA BEAUMONT.`, uniform caps), `p1054` (`passér` → `[[corr passër|passer]]`, wrong-sort diaeresis `ë` rather than acute `é`), `p1103` (`king—I` → `king——I`, 4-hyphen 2-em dash), `p1208` (`hand—Great` → `hand——Great`, double em dash), `p1214` (`L<sc>ife of</sc> J<sc>oseph</sc>,` → `LIFE OF JOSEPH,`, uniform caps).
- **35 unmistakable 1781 printer’s errors marked `[[corr printed|corrected]]` (all confirmed on 3×–4× zoomed crops):**
  - Wrong-sort `f`/`ff` for long `ſ`/`ſſ` (7): `p0099` (`neceffary`→`necessary`), `p0145` (`fire`→`sire`), `p0155` (`faviour`→`saviour`), `p1053` (`neceffario`→`necessario`), `p1174` (`fought`→`sought`), `p1176` (`fake`→`sake`), `p1178` (`fight`→`sight`).
  - Wrong/turned/transposed/dropped/doubled letters & wrong-sort accents (17): `p0034` (`Thiss`→`This`), `p0040` (`Floisa`→`Eloisa`), `p0079` (`annhiliate`→`annihilate`), `p0081` (`l dy`→`lady`), `p0082` (`streer`→`street`), `p0119` (`Adieu l`→`Adieu!`), `p0124` (`grievè`→`grieve`), `p0157` (`fiy`→`fly`), `p0180` (`tnat`→`that`), `p1054` (`L’antre`→`L’autre`, `codamne`→`condamne`, `passër`→`passer`), `p1103` (`Lettré`→`Lettre`), `p1113` (`udfortunates`→`unfortunates`), `p1147` (`Thereba`→`Theresa`), `p1149` (`whlch`→`which`), `p1150` (`atrachment`→`attachment`), `p1173` (`listnessness`→`listlessness`).
  - Punctuation & quotation marks (11): `p0034` (`..`→`.`), `p0086` (`..`→`.`), `p0101` (`”TIS`→`’TIS`), `p1008` (`”TIS`→`’TIS`), `p1012` (`..`→`.`), `p1088` (`[[corr |“]]I know`), `p1148` (`friend.[[corr |”]]`), `p1203` (`.!`→`!`), `p1214` (`5s:`→`5s.`), `p1216` (`’Assertions`→`Assertions`).
- **Preserved genuine 1781 spellings & proper-name variants unmarked:** `couped`, `awkard`, `brillient`, `chivering`, `analagous`, `fansy`, `poinards`, `loaths`, `wofully`, `tranquility`, `shew`, `inchantment`, `heighth`, `extacy`/`ecstacy`, `unlockt`/`lockt`/`slipt`, `Dutchess`, `Melastasio`, `Gluch`, `Troix Etoiles`, `Dialogeans`, `boudoir`/`boudoïr`, `eclat`/`éclat`.
- **Completeness (`worddiff.py` & page-join audit):** Checked both volumes (`p0` ours=15,909 vs noisy long-`ſ` djvu; `p1` ours=19,170 vs noisy long-`ſ` djvu) plus full page-continuation / line-end audit across all 403 leaves: **0 dropped lines or words**.
- **Hyphen joins:** All 64 page-break hyphens verified plain syllabic word-breaks (`keep_hyphens` not needed).
- **Preflight (`--skip-epubcheck --skip-odt`):** `0 to fix, 0 waived` (`tools@2ddaa83c 2026-12-07`); remaining `observe` items (`hyphen-joins 12`, `folios 1` [Vol. II restart at p. 2], `note-tail 1` [false positive on `[[fnref *]]` starting with `[[fn`], `openings 13` [salutations in small caps], `accents 4` [Italian/French `à`/`è`/`boudoïr`/`éclat`], `rare-forms 4` [`couped`, `awkard`, `effets`, `loaths`], `serial-commas 3` [non-list clauses in `notes_on_text`]) all verified benign.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (ingest & scan check) | 2026-12-07 | worker (`ormsby`) | 403 (`p0000`–`p0184`, `p1000`–`p1217`) | Clean pass; 11 Drive parts cached; cover cropped; 17 draft batches prepared |
| Stage 2 (draft) | 2026-12-07 | `gemini-pro` | 403/403 (0 blocks) | 17 batches direct Pro transcription |
| Stage 3 (verify + judge) | 2026-12-07 | `gemini-flash` + `gemini-pro` | 403 | Flash verify: 31 changes, 0 skipped; blind Pro judge: 30 spots on 29 pp. (18 draft, 12 verified, 0 neither) |
| Stage 4 (review, spot-reads, preflight) | 2026-12-07 | worker (`ormsby`) | 403 (35,642 words) | All 30 judged + 1 unjudged + full `f↔s`/OOV sweep verified on 3×–4× crops; 7 judge overturns; 35 `[[corr]]`; 0 dropped lines; `preflight --skip-epubcheck --skip-odt`: `0 to fix, 0 waived` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-07 | `preflight PASS: colonel-ormsby-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 12, folios 1, note-tail 1, openings 13, accents 4, rare-forms 4, serial-commas 3 — tools@a6a2e6c6 2026-12-07` | Corpus sampled audits (`data/audits.json`) | First publication (88th novel); HTML visual check passed across `index.html`, `01.html`, `03.html`, `129.html`. |
