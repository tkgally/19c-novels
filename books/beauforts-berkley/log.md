# The Beauforts: A Story of the Alleghanies — Cora Berkley (1866)

IA: `beaufortsstoryof00berk` (The Library of Congress; 186 leaves, 300 ppi).
Eligibility: re-checked 2026-12-22: original English novel first copyrighted 1857 and published 1866 (Philadelphia: Peter F. Cunningham, 1866; stereotyped by S. Douglas Wyeth, 1857); complete 300 ppi LOC scan (`_jp2.zip`), no free digital reading edition elsewhere, no post-1914 print edition.

## Status
Stage reached: Stage 4 complete (`preflight.py PASS`, `worddiff.py` clean, HTML visually verified) | Next step: publication by coordinator (`publish.py`, `carousel.py`)

## Page map
- `p0000` front cloth cover (untitled) + colour card
- `p0001`–`p0006` marbled endpapers and blank flyleaves
- `p0007` title page (`THE BEAUFORTS; A STORY OF THE ALLEGHANIES.`, 1866)
- `p0008` copyright page (1857, Peter F. Cunningham; S. Douglas Wyeth, stereotyper)
- `p0009` Preface (signed Cora Berkley)
- `p0010` blank verso of Preface
- `p0011`–`p0176` text, printed pp. (5)–170, Chapters I–XVII (`p0011` Ch. I, `p0021` Ch. II, `p0032` Ch. III, `p0042` Ch. IV, `p0057` Ch. V, `p0066` Ch. VI, `p0077` Ch. VII, `p0084` Ch. VIII, `p0098` Ch. IX, `p0106` Ch. X, `p0122` Ch. XI, `p0129` Ch. XII, `p0135` Ch. XIII, `p0142` Ch. XIV, `p0150` Ch. XV, `p0156` Ch. XVI, `p0166` Ch. XVII, ending cleanly at `p0176` / p. 170 with “THE END.”)
- `p0177`–`p0184` blank flyleaves, marbled endpapers, Bookkeeper stamp, LOC barcode
- `p0185` back cover + colour card

Scan check: all 5 contact sheets, 12 full-size leaves (`p0007`, `p0008`, `p0009`, `p0011`, `p0021`, `p0041`, `p0065`, `p0087`, `p0115`, `p0142`, `p0165`, `p0176`), and full pixel-height/ink-extent scan checked 2026-12-22; problems: none (0 missing, duplicated, torn, or clipped text pages).

## Decisions
- `images/cover.jpg` cropped from the title page (`p0007`, 568×1000) because the cloth cover (`p0000`) has no readable title.
- No illustrations in the volume; decorative chapter-heading borders, drop-cap borders, and small type-ornament rules at chapter ends are printer’s rules rather than pictorial illustrations.
- Transcription range: `p0007`–`p0176` (170 leaves, 29,410 words, 19 reading divisions: Title page, Preface, Chapters I–XVII).
- Recitation filter: direct Pro drafting transcribed `p0007`, `p0008`, `p0010` and hit consecutive recitation blocks on `p0009`, `p0011`, `p0032`, `p0033` (fast-bailed); all 167 remaining leaves (`p0009`, `p0011`–`p0176`) were drafted via `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + Gemini Pro JSONL corrections across 6 batches, 0 skipped patches).
- Flash second pass (`gemini-3.8-flash-tiered`) applied 52 corrections across 170 pages (0 skipped); all 13 unjudged inline-markup edits (`<i>`/`<sc>`) were inspected on the scans and all 13 were false Flash edits, so all 13 were reverted to Pro’s exact readings.
- Blind Pro judge resolved 36 spots across 32 pages (`31` draft, `5` verified); scan inspection of `p0054` reverted chipped-plate `(think` back to `I think`.
- Scan-verified `[[corr]]` markings added for 16 unmistakable printed printer’s errors (`p0030` `aud|and`, `p0043` `rememember|remember`, `p0069` `in in|in` & `uative|native`, `p0088` `smothing|smoothing`, `p0092` `streugth|strength`, `p0115` `so|to`, `Grandmother|“Grandmother`, `“and|and`, `p0123` `toys.|toys,`, `p0139` `Cassy.|Cassy.”`, `p0140` `race.|race.”`, `p0142` `strang|strange`, `p0164` `also.|also.”`, `p0167` `thown|thrown`, `p0169` `bridal!”|bridal!`).
- Full-volume `_djvu.txt` `worddiff.py` clean (0 dropped lines or words; all 20 flagged chunks are running heads, drop-cap borders, or Bookkeeper stamp).
- Rendered HTML (`index.html`, `01.html`, `03.html`, `19.html`) visually verified via headless Chrome screenshots.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-22 | Gemini Pro | 3 (`p0007`, `p0008`, `p0010`) | Fast-bailed on recitation filter (`p0009`, `p0011`, `p0032`, `p0033`) |
| Draft (OCR fallback) | 2026-12-22 | Tesseract + Gemini Pro | 167 (`p0009`, `p0011`–`p0176`) | 6 batches, 0 skipped patches |
| Second pass | 2026-12-22 | Gemini Flash (`gemini-3.8-flash-tiered`) | 170 (`p0007`–`p0176`) | 52 corrections applied, 0 skipped; 13 false unjudged markup edits reverted |
| Blind judge | 2026-12-22 | Gemini Pro | 32 pages (36 spots) | 31 draft, 5 verified; `p0054` chipped `I` fixed on scan |
| Spot-reads & preflight | 2026-12-22 | Gemini Pro | All observe/special pages | 16 `[[corr]]` marked on scan; `worddiff` 0 dropped; HTML verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-22 | `preflight PASS: beauforts-berkley v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, serial-commas 4, missing-stop 9 — tools@582151c0f 2026-12-22` | corpus audit | Ready for publication |
