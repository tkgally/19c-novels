# Fortune’s Boats — Barbara Yechton (1900)

IA: fortunesboats00yech (Boston Public Library; 382 leaves, 360 ppi, scribe2.boston.archive.org).
Author note: Barbara Yechton is the pseudonym of Lyda Farrington Krausé (1864–1939); copyright leaf reads “COPYRIGHT, 1900, BY LYDA FARRINGTON KRAUSÉ”.
Eligibility: re-checked 2027-01-01 (see `data/queue.json`): English novel published 1900 by Houghton, Mifflin and Company / The Riverside Press; complete BPL scan with `_jp2.zip`; `check_duplicate.py` PASS 0.03% max; no free digital reading edition; no post-1914 real print edition.

## Status
Status: Ready to publish | Stage reached: Preflight PASS, worddiff clean | Next step: `tools/publish.py fortunes-boats-yechton`

## Page map
- `p0000`: colour card (`hidden_leaves`: `addToAccessFormats="false"`)
- `p0001`: front cover (indigo cloth, gold/silver sailing ships; cropped to `images/cover.jpg`)
- `p0002`: front pastedown (Houghton Mifflin reference library stamp)
- `p0003`: front flyleaf (Boston Public Library Archive Collection bookplate)
- `p0004`–`p0007`: blank endpapers/flyleaves
- `p0008`: publisher’s ad card (box listing *A Young Savage* and *Fortune’s Boats*)
- `p0009`: title page (includes Riverside Press emblem; cropped to `images/p0009-1.jpg`)
- `p0010`: copyright page (`COPYRIGHT, 1900, BY LYDA FARRINGTON KRAUSÉ`)
- `p0011`: dedication (`TO MY BELOVED BROTHER AND SISTER JOHN AND FANNY KRAUSÉ MORRISON`)
- `p0012`: blank verso
- `p0013`: epigraph leaf
- `p0014`: blank verso
- `p0015`: contents (Chapters I–XVII, pp. 1–343)
- `p0016`: blank verso
- `p0017`–`p0373`: novel text, printed pp. [1]–357 (17 chapters; ends cleanly at p. 357 “I can trust the future with Him.”)
- `p0374`: printer’s colophon (`The Riverside Press / Electrotyped and printed by H. O. Houghton & Co. / Cambridge, Mass, U. S. A.`)
- `p0375`–`p0378`: blank endpapers/flyleaves
- `p0379`: rear pastedown (BPL barcode)
- `p0380`: back cover
- `p0381`: rear colour card (`hidden_leaves`: `addToAccessFormats="false"`)

`hidden_leaves` (strictly from `_scandata.xml` `addToAccessFormats="false"`): `[0, 381]`.
Transcription range: `p0008`–`p0374` (367 leaves, including blank versos `p0012`, `p0014`, `p0016`).

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`) and full-size sample leaves (`p0008`, `p0009`, `p0010`, `p0011`, `p0013`, `p0015`, `p0017`, `p0102`, `p0227`, `p0300`, `p0373`, `p0374`, `p0375`) checked 2027-01-01; PIL dimension/ink-extent check confirmed median 1061×1800, body ink span 149/150 on every body leaf (only `p0000` and `p0381` are 1200×1800 colour cards); `_scandata.xml` `pageNumber` continuity has 0 discontinuities (2–364). Problems: none.

## Images
- `images/cover.jpg` (619×1000, from full-colour `p0001`)
- `images/p0009-1.jpg` (465×600, greyscale Riverside Press emblem from `p0009`)

## Decisions
- Chapter openings use a full capital initial followed by small caps (e.g. `U<sc>rsula</sc> J<sc>effrey</sc>`, `M<sc>ore</sc>`, `“I’<sc>m</sc>`).
- Contractions are sometimes set with a thin space before the apostrophe (`I ’m`, `should ’ve`); spacing around punctuation is modernized per `notes/style.md`.
- Marked 1 printer’s error: `p0110` (p. 94) `[[corr themsclves|themselves]]`.
- Confirmed on scan and kept as printed: `aïry` (`p0041`, diaeresis), `alway` (`p0291`, dialect), `sor` (`p0192`, Irish dialect), `jeerin’` / `ironin’` (`p0194`, dialect), `kindlin’` (`p0195`), `carin’` (`p0199`), `tream` (`p0292`, German dialect).
- `keep_hyphens`: `["p0041"]` (`short-sighted`).
- Removed repeated drop-head title `FORTUNE’S BOATS` above `# Chapter I` on `p0017`.
- Normalized 4 double/split-bar dashes (`p0022`, `p0102`, `p0231`, `p0308`) to single em-dash `—`.
- Restored 3 inline italic spans dropped/added by Flash verify after checking scans: `p0051` (`<i>that</i>`), `p0070` (`<i>youngest</i>`), `p0187` (roman `Gabe!`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2027-01-01 | Gemini Pro | 10 (`p0008`–`p0017`) | Body batches hit automated recitation blocks |
| Draft (fallback) | 2027-01-01 | Tesseract + Gemini Pro JSONL | 357 (`p0018`–`p0374`) | 8 batches; 11 skipped patches resolved (4 already fixed, 7 applied) |
| Second pass | 2027-01-01 | Gemini Flash | 367 (`p0008`–`p0374`) | 15 batches; 68 corrections applied, 0 skipped, 0 `[[cont]]` changes |
| Blind judge | 2027-01-01 | Gemini Pro | 18 spots on 18 pages | 3 draft, 15 verified; 9 flagged in `report.txt`, checked on scans |
| Worddiff | 2027-01-01 | `worddiff.py` | 367 (`p0008`–`p0374`) | `djvu=95855 ours=93731 flagged=20` (0 dropped lines; all running heads/front-back OCR noise/spaced contractions) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: fortunes-boats-yechton v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, accents 2, rare-forms 6 — tools@5da8d79b6 2027-01-01` | — | Ready to publish (`epubcheck` 0/0/0, ODT ok) |
