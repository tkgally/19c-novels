# Under the Cactus Flag — Nora Archibald Smith (1899)

IA: `undercactusflags00smit` (Boston Public Library; 320 leaves, 500 ppi).
Eligibility: re-checked 2026-12-29: complete BPL scan (`_jp2.zip`, `_scandata.xml`); original English novel (1899, Nora Archibald Smith, 1859–1934); not already in `books/` or `wip/`; tracked as `in progress` in `data/queue.json` (commit `c1571d01d`).

## Status
Stage reached: Preflight `PASS` (`tools@edb65a137 2026-12-30`) | Next step: `@verifier` pre-publication verification.

## Page map
- `p0000` color card (`hidden_leaves`)
- `p0001` front cover (crimson cloth, green wreath, gold eagle-on-cactus flag, legible title and author; cropped as `images/cover.jpg`)
- `p0002`–`p0003` Houghton Mifflin Reference Library label & Archive Collection stamp
- `p0004`–`p0005` blank
- `p0006` publisher’s ad box (“By Miss Nora A. Smith”)
- `p0007` blank (`[[blank]]`)
- `p0008` frontispiece plate (`PEONES AT BACANUCHI (page 230)`, cropped as `images/p0008-1.jpg`, placed via `"frontispiece": "p0008-1"`)
- `p0009`–`p0010` tissue guard (`hidden_leaves`)
- `p0011` title page (Riverside Press emblem cropped as `images/p0011-1.jpg`)
- `p0012` copyright page (`COPYRIGHT, 1899, BY NORA A. SMITH`)
- `p0013` Contents (Chapters I–XIX, pp. 1–268)
- `p0014` blank (`[[blank]]`)
- `p0015` List of Illustrations (8 plates total)
- `p0016` blank (`[[blank]]`)
- `p0017`–`p0088` pp. 1–72 (offset +16): Ch. I `p0017` (p. 1), Ch. II `p0026` (p. 10), Ch. III `p0038` (p. 22), Ch. IV `p0045` (p. 29), Ch. V `p0060` (p. 44), Ch. VI `p0077` (p. 61)
- `p0089` plate (`Street Scene in Ceritas`, facing p. 72, rotated upright `--rotate 270`, `images/p0089-1.jpg`); `p0090` blank verso
- `p0091`–`p0108` pp. 73–90 (offset +18): Ch. VII `p0096` (p. 78)
- `p0109` plate (`Outskirts of Ceritas`, facing p. 90, rotated upright `--rotate 270`, `images/p0109-1.jpg`); `p0110` blank verso
- `p0111`–`p0126` pp. 91–106 (offset +20): Ch. VIII `p0113` (p. 93)
- `p0127` plate (`The Seller of Ollas`, facing p. 106, rotated upright `--rotate 270`, `images/p0127-1.jpg`); `p0128` blank verso
- `p0129`–`p0140` pp. 107–118 (offset +22): Ch. IX `p0130` (p. 108)
- `p0141` plate (`Pedro and Lauro`, facing p. 118, rotated upright `--rotate 270`, `images/p0141-1.jpg`); `p0142` blank verso
- `p0143`–`p0168` pp. 119–144 (offset +24): Ch. X `p0149` (p. 125), Ch. XI `p0166` (p. 142)
- `p0169` plate (`A Baker’s Boy`, facing p. 144, `images/p0169-1.jpg`); `p0170` blank verso
- `p0171`–`p0256` pp. 145–230 (offset +26): Ch. XII `p0180` (p. 154), music notation `p0185`–`p0186` (pp. 159–160, *Buenas noches, dueña amada*, `images/p0185-1.jpg` & `p0186-1.jpg`), “round kiss” circles `p0188` (`images/p0188-1.jpg`), Ch. XIII `p0196` (p. 170), Ch. XIV `p0214` (p. 188), Ch. XV `p0233` (p. 207), Ch. XVI `p0249` (p. 223)
- `p0257` plate (`Washerwomen at Bacanuchi`, facing p. 230, rotated upright `--rotate 270`, `images/p0257-1.jpg`); `p0258` blank verso
- `p0259`–`p0264` pp. 231–236 (offset +28)
- `p0265` plate (`Ox-Cart with Azabache and Copeton`, facing p. 236, rotated upright `--rotate 270`, `images/p0265-1.jpg`); `p0266` blank verso
- `p0267`–`p0311` pp. 237–281 (offset +30): Ch. XVII `p0269` (p. 239), Ch. XVIII `p0284` (p. 254), Ch. XIX `p0298` (p. 268, musical score epigraph `images/p0298-1.jpg`), ends cleanly on p. 281 (`p0311`)
- `p0312`–`p0315` blank; `p0316` BPL barcode sticker; `p0317` blank; `p0318` back cover; `p0319` color card (`hidden_leaves`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), pixel-dimension scan (median 1072×1800; only hidden leaves outside 8%), and 13+ full-size leaves checked 2026-12-29; problems: none.
`source.hidden_leaves`: `[0, 9, 10, 319]` (strictly `_scandata.xml` `addToAccessFormats="false"`).
Drive cache: 8 parts (56.3 MB) uploaded to folder `10Zx3TZuLlJS5EEZyztK25_aQ_O1z3F-t`.

## Decisions
- Front cover `p0001` is clearly readable; used as `images/cover.jpg`.
- All 12 interior images cropped and visually inspected (`p0008-1.jpg`, `p0011-1.jpg`, `p0089-1.jpg`, `p0109-1.jpg`, `p0127-1.jpg`, `p0141-1.jpg`, `p0169-1.jpg`, `p0185-1.jpg`, `p0186-1.jpg`, `p0188-1.jpg`, `p0257-1.jpg`, `p0265-1.jpg`, `p0298-1.jpg`). Six landscape plates rotated upright with `--rotate 270`.
- Removed drop-head title above Chapter I on `p0017`.
- Verified all 4 unjudged Flash markup edits and 1 `[[cont]]` edit against the scans: accepted `p0077` (roman `Sleepers`), `p0083` (`[[cont]]` removed), `p0143` (roman `Barbarians!`/`Shameless ones!`); reverted bogus `<i>…</i>` around caption on `p0265`.
- Closed `<blockquote>` around `[[break]]` on `p0187` and `p0188`. Removed stray `[[cont]]` after `<verse>` on `p0078` and `p0255`.
- Added blank page files for `p0007`, `p0014`, `p0016` (plus the 7 plate versos `p0090`, `p0110`, `p0128`, `p0142`, `p0170`, `p0258`, `p0266`).
- Four printed printer’s errors verified on scans/crops and marked `[[corr printed|corrected]]`: `p0046` (`ske` → `she`), `p0081` (`addressd` → `addressed`), `p0118` (`used.` → `used`), `p0305` (`never.` → `never`).
- `keep_hyphens`: `["p0040", "p0108", "p0138", "p0229"]` (`school-children`, `sheep-herders`, `motion-play`, `bed-cover`).
- `worddiff.py` against `_djvu.txt`: `djvu=56242 ours=54362 flagged=13`, zero dropped body lines or sentences (all flags are front/back/plate OCR noise, running headers, or musical score lyrics).
- `preflight.py` observe items checked: `rare-forms` (`slee—`, `bare-tabled`, `chili`) are intentional; `catchwords` (`p0291→p0292`) is genuine dash-resumed prose; `accents` reflect printed Spanish/name accents as printed; `serial-commas` is a false alarm on `summary` (which already uses a serial comma).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-29 | Gemini Pro | 207 | Direct page drafts + 7 blank plate versos + plate `p0109` |
| Draft (`ocr_fallback.py`) | 2026-12-29 | Tesseract + Gemini Pro | 93 | Parallel `OMP_THREAD_LIMIT=1` Tesseract + 4 Pro JSONL correction chunks (`0 skipped`) |
| Verify | 2026-12-29 | Gemini Flash | 301 | 13 batches, 13 corrections applied, 1 skipped no-op (`p0095`), 0 length outliers |
| Judge (blind A/B) | 2026-12-29 | Gemini Pro | 8 | 8 spots on 8 pages: `{'verified': 8}`; `p0046` `ske` confirmed on magnified crop |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: under-the-cactus-flag-smith v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, accents 9, rare-forms 3, serial-commas 1, catchwords 1 — tools@edb65a137 2026-12-30` | — | Ready for pre-publication verification |
