# The Stage Coach: Containing the Character of Mr. Manly, and the History of His Fellow Travellers — Susan Smythies (1791)

IA: `stagecoachcontai01bany` (Vol. I, 256 leaves), `stagecoachcontai02bany` (Vol. II, 260 leaves), `stagecoachcontai03bany` (Vol. III, 248 leaves) — Boston Public Library (650 ppi, 764 leaves total).
Eligibility: re-checked 2026-11-30 — original English novel first published in 1753 (London: T. Osborne, 2 vols.), here in the 1791 London “New Edition, in Three Vols.” (Printed for Thomas Jones, Westminster; “By a Lady of Colchester” = Susan Smythies, 1720–before 1799). Complete 650 ppi BPL scans with `_jp2.zip` for all three volumes; no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, Celebration of Women Writers, VWWP, or Online Books Page; no post-1914 trade/scholarly print edition (only Forgotten Books POD replicas).

## Status
Stage reached: Published v1 (2026-11-30).

## Page map
- **Vol. I (`p0000`–`p0255`, 256 leaves; `hidden_leaves: [0, 255]`):**
  - `p0000` colour card · `p0001` plain cloth front cover (BPL label, no title) · `p0002` pastedown/bookplate · `p0003`–`p0006` blank front endpapers/flyleaves
  - `p0007` Vol. I title page (signed `Eliza Binyon / 1799.`) · `p0008` blank verso (library pencil notes)
  - `p0009`–`p0248` text, printed pp. [1]–240 (`Chap. I.`–`Chap. XXI.`, ends `END OF THE FIRST VOL.`)
  - `p0249`–`p0253` blank rear flyleaves/pastedown · `p0254` back cover · `p0255` rear colour card
- **Vol. II (`p1000`–`p1259`, 260 leaves; `hidden_leaves: [0, 259]`):**
  - `p1000` colour card · `p1001` plain cloth front cover · `p1002` pastedown/bookplate · `p1003`–`p1008` blank front leaves & IA digitization card (`p1006`)
  - `p1009` Vol. II title page (tight fore-edge trim clips `at` after `Bookseller,`) · `p1010` blank verso
  - `p1011`–`p1250` text, printed pp. [1]–240 (`Chap. I.`–`Chap. XXIII.`, with `Chap. IV.` skipped in print between pp. 41–42; ends `End of the Second VOL.`)
  - `p1251`–`p1257` blank rear flyleaves/pastedown · `p1258` back cover · `p1259` rear colour card
- **Vol. III (`p2000`–`p2247`, 248 leaves; `hidden_leaves: [0, 247]`):**
  - `p2000` colour card · `p2001` plain scuffed cover · `p2002` pastedown/bookplate · `p2003`–`p2004` blank front endpaper
  - `p2005` Vol. III title page (perforated BPL stamp) · `p2006` verso publisher’s advertisement list (`BOOKS. PRINTED FOR THOMAS JONES, BRIDGE STREET, Westminster.`, 23 items)
  - `p2007`–`p2240` text, printed pp. [1]–234 (`Chap. I.`–`Chap. XXI.`, with `Chap. XIV.` skipped and three consecutive chapters printed `Chap. XV.` on pp. 154, 164, 174; p. 195 `p2201` misprinted `197` and hand-corrected; ends `FINIS.`)
  - `p2241`–`p2245` blank rear flyleaves/pastedown · `p2246` back cover · `p2247` rear colour card

Transcribed leaf set (720 leaves total: 714 text pages + 3 title pages + 2 blank versos + 1 verso advertisement list):
- Vol. I: `p0007`–`p0248` (242 leaves)
- Vol. II: `p1009`–`p1250` (242 leaves)
- Vol. III: `p2005`–`p2240` (236 leaves)

Fallback pages (67 leaves drafted via `ocr_fallback.py` — local Tesseract OCR + Gemini Pro JSONL corrections, 0 skipped patches — then proofread by Gemini Flash): `p0077`–`p0081`, `p0087`, `p0097`–`p0106`, `p0122`–`p0132`, `p0200`–`p0231`, `p0242`, `p1015`–`p1016`, `p1054`, `p1056`, `p1062`, `p1087`, `p1131`.

Scan check: all 20 contact sheets (`sheet-01.jpg`–`sheet-20.jpg`) and 177 full-size leaves visually verified 2026-11-30; zero missing leaves, zero duplicate captures, zero pagination gaps.

## Decisions
- Outer covers are plain cloth/leather without title lettering; Vol. I title page (`p0007`) is cropped in colour for `images/cover.jpg` (566×1000 px).
- Long `ſ` → `s`; bottom-right catchwords, running heads (`THE STAGE COACH.`), drop-head running titles above `Chap. I.` (`p0009`, `p1011`, `p2007`), and printer’s signatures omitted.
- Drop-cap openings use full capitals for the rest of the opening word (`MR. MANLY`, etc.), not `<sc>`.
- Three-volume novel combined into a single digital volume (`Volume I`, `Volume II`, `Volume III` parts via `book.json` `parts`); Vol. II–III title pages and Vol. III verso ad list retained in JSON only (`reading: false`).
- `keep_hyphens: ["p1194"]` preserves compound `fly-flap`.
- Two uninked margin letters on `p2180` (`sh`, `tha`) marked `[[supplied she]]` / `[[supplied that]]`.
- 73 unmistakable 1791 compositor errors marked `[[corr printed|corrected]]` (all visually verified on scans).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Scan inspection | 2026-11-30 | Gemini Pro | 764 (20 sheets + 177 full leaves) | Complete collation verified; 720 leaves to transcribe |
| Draft | 2026-11-30 | Gemini Pro + `ocr_fallback.py` | 720 (653 direct + 67 fallback) | 29 batches + 4 fallback tasks; 0 skipped fallback patches |
| Verify (2nd pass) | 2026-11-30 | Gemini Flash | 720 | 83 corrections applied (`18` words, `17` punctuation, `48` markup), 2 already-present skipped |
| Blind judge | 2026-11-30 | Gemini Pro | 35 spots on 32 pp. | 11 draft / 24 verified; 14 items in `report.txt` |
| Scan-crop & `_djvu.txt` checks | 2026-11-30 | Gemini Pro | 14 judge spots, 4 catchwords, 5 hyphen-joins, 82 rare-forms/typos, 6 special pp., 9 subtitles | Overturned 2 judge catchword spots (`p2123`, `p2124`), removed 2 more kept catchwords (`p2032`, `p2195`), fixed 6 `Jeffson`→`Jesson` long-s misreads in Batch 29, fixed 6 `## Chap.`→`# Chap.` headings, marked 73 `[[corr]]` + 2 `[[supplied]]`; full `_djvu.txt` diff 0 dropped lines across 102,809 words |
| Blind sampled audit | 2026-11-30 | Gemini Pro | 6 (`p0195`, `p0209` [fallback], `p1029`, `p1166`, `p2042`, `p2191`) | `29/29` planted errors caught (`100%`), `0` candidates, `0` real errors (`--min-chars 450`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-11-30 | `preflight PASS: stage-coach-smythies v1 — 0 to fix, 0 waived; to look at: hyphen-joins 18, folios 3, quote-balance 66, rare-forms 16, lowercase-after-stop 12, catchwords 1 — tools@eab33ce 2026-11-30` | 6 pp. (incl. fallback `p0209`), `29/29` (`100%`), `0` real errors | First publication (15th published novel; 1791 3-vol London edition combined into 1 volume) |
