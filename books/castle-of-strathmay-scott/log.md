# The Castle of Strathmay — Honoria Scott (1814)

IA: `castleofstrathm01scot` (Vol. I, 216 leaves) and `castleofstrathma02scot` (Vol. II, 200 leaves), Robarts - University of Toronto; 416 leaves total.
Drive cache: folder `122wt1Y9U3v9rmTixnyqKioE5E92V0GIy` (9 parts, 65.5 MB).
Eligibility: checked 2026-12-18 in `data/queue.json`; title pages verified on scan 2026-12-18 (Vol. I `p0007` and Vol. II `p1007`: *The Castle of Strathmay; or, Scenes in the North: Illustrative of Scottish Manners and Society, A Tale, In Two Volumes. By the Author of “A Winter in Edinburgh,” &c.* The Second Edition, London: Printed for Thomas Tegg, No. 111, Cheapside; W. Allason, No. 31, Bond Street; and J. Dick, No. 142, High Street, Edinburgh, 1814).

## Status
Published v2 (2026-12-31): marked 16 additional scan-verified printer’s errors and noted 1813 first appearance; `preflight.py` PASS (`0` to fix, `0` waived).

## Page map
- **Volume I (`castleofstrathm01scot`, `p0000`–`p0215`, 216 leaves):**
  - `p0000` Delete (`addToAccessFormats=false`) · `p0001` plain dark cloth front cover · `p0002` inside front cover (U of T bookplate) · `p0003` IA digitization notice · `p0004` blank · `p0005`–`p0006` flyleaf (1846 handwritten owner signature) and blank verso
  - `p0007` **Vol. I title page** (transcribe; also used for `images/cover.jpg`) · `p0008` `[[blank]]` verso (library pencil call number)
  - `p0009`–`p0161` **Vol. I text, pp. 5–157** (153 leaves; Chapters I–XI)
  - `p0162`–`p0163` **EXCLUDE**: uncropped duplicate retakes of pp. 158–159 (`scandata.xml` `Delete`, `addToAccessFormats=false`)
  - `p0164`–`p0203` **Vol. I text, pp. 158–197** (40 leaves; Chapters XI–XIV, ending `END OF VOL. FIRST.`)
  - `p0204`–`p0208` blank endpapers · `p0209` inside back cover (library pocket) · `p0210` plain dark cloth back cover · `p0211`–`p0215` Delete, Color Cards, White Cards (`addToAccessFormats=false`)
- **Volume II (`castleofstrathma02scot`, `p1000`–`p1199`, 200 leaves):**
  - `p1000` Delete (`addToAccessFormats=false`) · `p1001` plain dark cloth front cover · `p1002` inside front cover (U of T bookplate) · `p1003` IA digitization notice · `p1004` blank · `p1005`–`p1006` flyleaf (1846 handwritten owner signature) and blank verso
  - `p1007` **Vol. II title page** (transcribe; JSON only, `reading: false`) · `p1008` `[[blank]]` verso (library pencil call number)
  - `p1009`–`p1181` **Vol. II text, pp. 3–175** (173 leaves; Chapters XV–XXIII, ending `FINIS.`)
  - `p1182`–`p1189` publisher’s advertisements (“New and Valuable Publications, Now publishing by Thomas Tegg, London; and J. Dick…”, pp. [1]–7; 8 leaves) — omitted
  - `p1190`–`p1192` blank endpapers · `p1193` inside back cover (library pocket) · `p1194` plain dark cloth back cover · `p1195`–`p1199` Delete, Color Cards, White Cards (`addToAccessFormats=false`)

Total leaves transcribed: **368** text leaves (194 in Vol. I + 174 in Vol. II) plus 2 `[[blank]]` title-page versos (`p0008`, `p1008`) = **370** page files; **48,692** reading words across 28 reading divisions (29 total divisions including Vol. II front matter in JSON only).
`--pages`: `7,9-161,164-203,1007,1009-1181` (15 draft batches of ≤25 leaves).

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), PIL pixel-extent height/width outlier scan across all 416 leaves, and 14 full-size leaves (`p0007`, `p0009`, `p0010`, `p0161`–`p0165`, `p0203`, `p1007`, `p1009`, `p1160`, `p1181`, `p1182`) inspected 2026-12-18; problems: none (verified `p0162`–`p0163` as exact uncropped duplicate retakes of `p0164`–`p0165`, cleanly excluded; zero torn corners, zero clipped pages, zero missing pages).

## Typography & bibliographic notes
- **No long `ſ`** (modern round `s` throughout).
- **Catchwords:** none in the novel text itself, except a single catchword `New` at bottom right of Vol. II p. 175 (`p1181`) pointing to the publisher’s ads — omitted per standard catchword rule.
- **Running titles:** none (only centered Arabic page numbers at top of non-opening text pages).
- **Signatures:** bottom-of-page signatures (`VOL. I. A`, `G 5`, `VOL. II. A`, etc.) — omitted.
- **Chapter openings:** double rule, `CHAPTER I.`, swell rule, italic chapter summary, then raised initial capital followed by **small caps** (`I<sc>t</sc>`, `D<sc>ouglas</sc>`).
- **Chapter numbering quirk in Vol. II:** Vol. II prints `CHAPTER XV.` (`p1009`), `CHAPTER XVI.` (`p1022`), `CHAPTER XVII.` (`p1061`), then repeats `CHAPTER XV.` (`p1098`, p. 92) and `CHAPTER XVII.` (`p1110`, p. 104) before continuing `CHAPTER XVIII.` (`p1117`) through `CHAPTER XXIII.` (`p1170`). Kept as printed and documented in `notes_on_text`.
- **Illustrations / cover:** no illustrations or ornaments; front covers are plain dark library cloth, so `images/cover.jpg` is cropped from Vol. I’s colour title page (`p0007`, 514×1000 px, visually verified).

## Decisions
- Excluded `p0162`–`p0163` (verified duplicate uncropped retakes of `p0164`–`p0165`, also flagged `Delete` in IA `scandata.xml`).
- Omitted the 7-page Tegg & Dick publisher’s catalogue at the end of Vol. II (`p1182`–`p1189`).
- Added `[[blank]]` page files for title-page versos `p0008` and `p1008`.
- Verified all Stage 3 judge spots, unjudged `[[cont]]` / markup edits, and preflight observe items on magnified crops / full scans: fixed `p0146` `town;`→`town,` (paper speck above comma), removed `[[cont]]` after `</verse>`/`</blockquote>` on `p1113` and `p1164`, removed stanza-boundary `[[cont]]` on `p0197`, `p1014`, `p1016`, `p1018`, `p1020`, `p1159`, `p1160` (restoring opening `“` on `p1160`), added `<i>…</i>` to 3 italic chapter subtitles (`p1144`, `p1152`, `p1161`), and marked 20 unmistakable printer’s errors with `[[corr printed|corrected]]` (`p0049` `eough`, `p0080` `childood`, `p0081` `wnose`, `p0087` `delghted`, `p0094` `mistresess`, `p0145` `herfelf`, `p0153` `béing`, `p0184` `barcelet`, `p0196` `Alred`, `p1007` `iov’d`, `p1026` `resen ment`, `p1030` `Douglás`, `p1032` `impracticble`, `p1033` `the the`, `p1034` `approaehing`, `p1095` `city.`, `p1154` `the the`, `p1160` `fouud`, `p1165` `part.`, `p1168` `extrémely`). Preserved Scots `scart` (`p1014`) and original 1814 spellings/punctuation unmarked.

- 2026-12-31 (v2): Checked 16 additional words flagged from the removed 1813 edition (`strathmay-scott`) on 2.5×–6× crops of the 1814 scan (`p0041` `mouniain`, `p0069` `alalready`, `p0092` `æstonishment`, `p0125` `actresess`, `p0137` `Euprasia’s`, `p0190` `lanquid`, `p0198` `aappearance`, `p0202` `valutedinarian`, `p1013` `vlllage`, `p1027` `D chess`, `p1042` `Duches’s`, `p1150` `vuce`, `p1166` `Jrvin`, `p1174` `Prècisely`, `p1179` `employoyer` and `instrucors`); all 16 confirmed as printer’s errors in the 1814 printing and marked `[[corr printed|corrected]]` (36 total). Updated `notes_on_text` to state that the novel first appeared in 1813 as “Strathmay; or, Scenes in the North.”

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (acquire, inspect, cache, scaffold) | 2026-12-18 | — | 368 | 11 contact sheets + 14 full-size leaves + pixel-extent check: PASS; Drive `122wt1Y9U3v9rmTixnyqKioE5E92V0GIy`; 15 draft batches ready |
| Stage 4 (structure, spot-checks, worddiff, preflight, HTML) | 2026-12-19 | — | 370 | `worddiff.py`: 0 dropped lines/words across both vols; 20 `[[corr]]` verified on crops; HTML (`index.html`, `01.html`–`28.html`) inspected; `preflight.py` PASS (0 to fix, 0 waived; epubcheck 0/0/0; ODT OK) |
| v2 revision (16 additional printer’s errors, notes, preflight, publish) | 2026-12-31 | — | 15 | All 16 spots crop-verified on 1814 scan as printer’s errors and marked `[[corr]]` (36 total); HTML inspected; `preflight.py` PASS (0 to fix, 0 waived; epubcheck 0/0/0; ODT OK) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-18 | `preflight PASS: castle-of-strathmay-scott v1 — 0 to fix, 0 waived; to look at: hyphen-joins 12, joins 1, folios 1, quote-balance 3, verse-joins 4, rare-forms 1, serial-commas 3 — tools@8f3c27a1c 2026-12-19` | — | Ready to publish (48,692 reading words, 20 `[[corr]]`) |
| 2 | 2026-12-31 | `preflight PASS: castle-of-strathmay-scott v2 — 0 to fix, 0 waived; to look at: hyphen-joins 12, joins 1, folios 1, quote-balance 3, verse-joins 4, serial-commas 3 — tools@81bb51c8e 2026-12-31` | — | Republished v2 with 16 additional scan-verified `[[corr]]` (36 total) and 1813 title note |
