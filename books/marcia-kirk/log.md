# Marcia: A Novel — Ellen Olney Kirk (1907)

IA: `marcianovel00kirk` (Boston Public Library; 418 leaves, 500 ppi).
Eligibility: checked 2026-12-08 (see `data/queue.json`); confirmed complete, crisp 1-volume Boston Public Library scan of the 1907 Houghton, Mifflin and Company first edition (The Riverside Press, Cambridge).

## Status
Stage reached: published v1 (109th novel, 2026-12-09) | Next step: none (periodic corpus audit cadence).

## Page map
- `p0000`: colour card (`hidden` in `_scandata.xml`)
- `p0001`: front cloth cover (pictorial olive cloth: *MARCIA* / *ELLEN OLNEY KIRK*, cropped for `images/cover.jpg`)
- `p0002`–`p0004`: inside front pastedown (blank), Boston Public Library Archive Collection endpaper stamp, blank verso
- `p0005`: IA digitization leaf (2024, Boston Public Library)
- `p0006`–`p0007`: blank flyleaf
- `p0008`: front advertisement leaf (“By Ellen Olney Kirk.”, 18 titles)
- `p0009`–`p0010`: half-title (“MARCIA”) and blank verso
- `p0011`: title page (with Riverside Press woodcut device *Tout bien ou rien / The Riverside Press*, cropped for `images/p0011-1.jpg`)
- `p0012`: copyright verso (“COPYRIGHT 1907 BY ELLEN OLNEY KIRK / ALL RIGHTS RESERVED / Published March 1907”)
- `p0013`–`p0014`: dedication (“J. F. K.” with 4-line verse epigraph) and blank verso
- `p0015`–`p0016`: printed Contents (Chapters I–XXVII, pp. 1–380) and blank verso
- `p0017`–`p0407`: novel text, printed pp. [1]–391 (27 chapters: Ch. I `p0017`, II `p0036`, III `p0055`, IV `p0063`, V `p0084`, VI `p0103`, VII `p0115`, VIII `p0124`, IX `p0146`, X `p0160`, XI `p0170`, XII `p0185`, XIII `p0205`, XIV `p0218`, XV `p0232`, XVI `p0239`, XVII `p0253`, XVIII `p0264`, XIX `p0285`, XX `p0293`, XXI `p0305`, XXII `p0314`, XXIII `p0322`, XXIV `p0342`, XXV `p0367`, XXVI `p0384`, XXVII `p0396`–`p0407`)
- `p0408`: Riverside Press printer’s colophon (verso of p. 391)
- `p0409`–`p0410`: Houghton Mifflin publisher’s advertisements (*The Opened Shutters*, *Mrs. Wiggin’s Rebecca*, with Houghton Mifflin woodcut vignettes cropped for `images/p0409-1.jpg` and `images/p0410-1.jpg`)
- `p0411`–`p0415`: blank trailing endpapers and BPL barcode sticker (`p0414`)
- `p0416`: back cloth cover
- `p0417`: colour card (`hidden` in `_scandata.xml`)

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), 18 full-size leaves (`p0001`, `p0008`, `p0009`, `p0011`, `p0012`, `p0013`, `p0015`, `p0017`, `p0063`, `p0128`, `p0185`, `p0253`, `p0334`, `p0396`, `p0407`, `p0408`, `p0409`, `p0410`), `_scandata.xml`, and programmatic bounding-box/corner-tear scan across all 418 leaves checked 2026-12-09. Problems: none. All 391 body pages run continuously with zero missing, duplicated, clipped, torn, or obscured leaves; every short body leaf corresponds to a genuine chapter ending.

## Decisions
- Transcription range: `p0008-p0410` (403 leaves: front list of author’s works, half-title, title page/copyright, dedication, contents, Chapters I–XXVII pp. 1–391, colophon, and 2 trailing publisher’s ad pages).
- Recitation fallback (`ocr_fallback.py`): leaves `p0017`–`p0410` (394 pages) triggered the automated recitation filter during direct Pro drafting and were drafted via local Tesseract OCR corrected line-by-line against the scans by Gemini Pro (`0` skipped patches); `p0008`–`p0015` (8 pages) were drafted directly by Gemini Pro, and `p0016` is a blank verso. Recorded in `book.json` `notes_on_text`.
- Cover image (`images/cover.jpg`): full-colour front cloth cover (`p0001`, 632×1000 px) — title *MARCIA* and author *ELLEN OLNEY KIRK* are bold and clearly readable.
- Ornaments (`book.json` `ornaments`): Riverside Press woodcut device on title page (`images/p0011-1.jpg`, 466×600 px, greyscale) and Houghton Mifflin vignettes on JSON-only rear advertisements (`images/p0409-1.jpg`, 309×409 px; `images/p0410-1.jpg`, 303×413 px, greyscale); all visually verified with `view_file` and within `ImageLimits`.
- Page-break hyphens (`keep_hyphens`): `["p0091", "p0149"]` (`simple-minded`, `self-belief`; all 10 other `self-` compounds in the book are hyphenated); all other 29 page-break hyphens are ordinary word splits.
- Judge & verifier spot checks (all 3 judge spots + all 6 unjudged verifier edits verified on 2× scan crops):
  - 2 judge overrides: `p0032` `me..` → `me.` (faint speck in inter-sentence space, not a double period); `p0160` `[[subtitle]] “Love goes towards Love”` → `[[subtitle]] “Love Goes Towards Love”` (harmonizing ALL-CAPS subtitle to standard Title Case per `notes/style.md` and Ch. XV–XXVII; also harmonized `p0017` `In Which the Dead Hand Is Lifted`).
  - `p0391` (`Marshmallows?”`) confirmed judge/Flash reading; all 6 unjudged verifier edits confirmed on 2× crops (`p0172`, `p0242`, `p0400` flush-left `[[cont]]`; `p0408` `U. S. A.`; `p0409` & `p0410` `12<sc>mo</sc>`).
  - Structural/markup cleanups: `p0011` human-readable alt text `[[image: The Riverside Press publisher’s device]]`; removed stray blank lines before `[[subtitle]]` on `p0185` and `p0205`.
- Printer’s errors (`[[corr]]`): **4** confirmed printed typos marked after magnified scan-crop verification (`p0128` `[[corr guessed.”|guessed.’”]]`, `p0146` `[[corr her,|her.]]`, `p0166` `[[corr distance|distance.]]`, `p0320` `[[corr Mr|Mr.]]`; all `preflight.py` `misprints`/`rare-forms`/`accents` items — `slag` `p0026`, `homey` `p0060`, `Théâtre Comique` `p0108`, `snum` `p0350`, `labor’d` `p0316`, `——th Street` `p0045`/`p0059`, `th-th-thought` `p0047`, and spaced ellipses `p0289` — confirmed authentic on 2× crops).
- Divisions: 33 total (29 reading: Title Page, Dedication, Chapters I–XXVII; 4 JSON-only: Works by Ellen Olney Kirk and Half-Title `p0008`–`p0010`, Contents `p0015`–`p0016`, Colophon `p0408`, Publisher’s Advertisements `p0409`–`p0410`); **91,913 reading words**.
- Drive cache: 12 zip parts (90.2 MB) uploaded to dedicated subfolder `1SigGKmzaUQNV-VTUH9qK7Yk84iFd8Nn8` (`marcia-kirk` inside “19C Novels”).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (prep, check, Drive, crops, prepare-draft) | 2026-12-09 | — | 418 scanned / `p0008-p0410` (403) | 12 Drive parts (`1SigGKmzaUQNV-VTUH9qK7Yk84iFd8Nn8`), 2 initial crops (`cover.jpg`, `p0011-1.jpg`), 0 scan defects |
| Stage 2 (draft + `ocr_fallback.py`) | 2026-12-09 | Gemini Pro | `p0008-p0410` (403) | 8 direct Pro (`p0008-p0015`) + 1 blank (`p0016`) + 394 `ocr_fallback.py` (`p0017-p0410`, 0 skipped patches) |
| Stage 3 (verify + blind judge) | 2026-12-09 | Gemini Flash / Pro | `p0008-p0410` (403) | Flash applied 11 corrections (0 skipped); blind Pro judge adjudicated 3 spots on 3 pages (`draft: 2`, `verified: 1`) |
| Stage 4 (spot checks, `worddiff.py`, preflight text checks) | 2026-12-09 | — | `p0008-p0410` (403) | 2 judge overrides (`p0032`, `p0160`), 6/6 unjudged verifier edits confirmed, 2 ad vignette crops added (`p0409-1.jpg`, `p0410-1.jpg`), `worddiff.py` 0 dropped lines/words, `4` crop-verified `[[corr]]` marks, `keep_hyphens: ["p0091", "p0149"]`, `preflight.py` PASS (`0 to fix, 0 waived`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-09 | `preflight PASS: marcia-kirk v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, accents 1, misprints 4, rare-forms 2, serial-commas 2 — tools@126444b5 2026-12-09` | Corpus sampled audits (`data/audits.json`) | First publication (109th novel; 29 reading divisions, 91,913 reading words, carousel `--kind cover`). |
