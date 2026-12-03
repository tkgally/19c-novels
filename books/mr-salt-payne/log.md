# Mr. Salt: A Novel — Will Payne (1903)

IA: `mrsaltnovel00payn` (Boston Public Library; 362 prepared leaves, 360 ppi).
Eligibility: re-checked 2026-12-03: original English-language American novel published in October 1903 (Boston and New York: Houghton, Mifflin and Company / The Riverside Press; illustrated by Charles H. White; Will Payne, 1865–1954). Complete, crisp BPL scan on IA (`_jp2.zip` present, zero missing or duplicated text leaves). Not in Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, or Penn Online Books Page. Open Library and Google Search show only the 1903/1904 Houghton Mifflin edition and Kessinger POD scan reprints.

## Status
Stage reached: Published v1 (`books/mr-salt-payne/`) | Next step: none

## Page map
`p0000` colour card · `p0001` front cloth cover · `p0002` dust jacket front panel · `p0003`–`p0007` archive stamp and blank flyleaves · `p0008` publisher ad box · `p0009`–`p0010` half-title & blank verso · `p0011` blank recto · `p0012` frontispiece (*She took the inert hand*) · `p0013`–`p0014` tissue guard (IA `addToAccessFormats=false`, in `hidden_leaves`) · `p0015` title page (with Riverside Press emblem `p0015-1`) · `p0016` copyright verso · `p0017`–`p0018` List of Illustrations & blank verso · `p0019`–`p0354` Chapters I–XXXII (printed pp. 1–330), with 3 inserted plates + blank versos at `p0057`–`p0058` (facing p. 38), `p0199`–`p0200` (facing p. 178), and `p0323`–`p0324` (facing p. 300) · `p0355`–`p0356` blank recto + Riverside Press colophon · `p0357`–`p0360` rear flyleaf, pastedown/spine strip, dust jacket back panel, back cover · `p0361` rear colour card + IA slip.
Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`) and 56 full-size leaves checked 2026-12-03; problems: none (zero missing, duplicated, clipped, or obscured text leaves; all 4 Charles H. White plates present).

## Decisions
- Transcribing `p0009`–`p0012`, `p0015`–`p0356` (346 leaves including blank frontispiece recto `p0011`; IA-hidden tissue guard `p0013`–`p0014` in `hidden_leaves`).
- Four Charles H. White illustrations (`p0012-1` frontispiece, `p0057-1`, `p0199-1`, `p0323-1`) plus greyscale Riverside Press title-page emblem (`p0015-1`) cropped from `--full` colour extractions; unobstructed dust jacket front panel (`p0002`) cropped as `images/cover.jpg`; all 6 crops visually verified (`view_file`).
- Marked 4 unmistakable 1903 printer’s errors verified on 3× magnified scan crops: `p0035` `[[corr agressively|aggressively]]`, `p0036` `[[corr receeding|receding]]`, `p0043` `[[corr It|“It]]`, and `p0123` `[[corr night!’|night!”]]`. Added `keep_hyphens: ["p0309"]` (`self-stimulated`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-03 | Gemini Pro | 14 | 14 batches (`p0009`–`p0010`, `p0012`, `p0015`–`p0018`, `p0112`–`p0113`, `p0337`–`p0341`); fast-bailed on 2 consecutive recitation blocks |
| Draft (`ocr_fallback.py`) | 2026-12-03 | Tesseract + Gemini Pro | 331 | Parallel `OMP_THREAD_LIMIT=1` Tesseract + 10 Pro subagents (`F01`–`F10`); `0` skipped patches; `normalize.py` 0 changes |
| Second pass | 2026-12-03 | Gemini Flash | 345 | 14 batches (`V01`–`V14`); `7` corrections applied (`0` skipped; 4 markup, 2 punctuation, 1 words), `3` spots to judge |
| Blind judge | 2026-12-03 | Gemini Pro | 3 | `3` spots on `3` pp. (`p0043`, `p0057`, `p0123`): all `3` verified (`p0057` applied manually because judge kept draft image line); `p0043`/`p0123` confirmed genuine original-print quote errors and marked `[[corr]]` |
| Word diff & crops | 2026-12-03 | Main + `worddiff.py` | 346 | Full word-stream diff against `_djvu.txt` across `66,600` words: `0` dropped lines (`p0061` and `p0163` flagged only on 2-em dash `d——d`); 3× crops confirmed all 4 `[[corr]]` marks; all 3 `rare-forms` (`hoots`, `wallow`, `heating`) verified genuine |
| Blind audit | 2026-12-03 | Gemini Pro | 6 | Random sample of 6 fallback pages (`p0062`, `p0149`, `p0177`, `p0183`, `p0223`, `p0293`); recall `29/29` (`100%`), `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-03 | `preflight PASS: mr-salt-payne v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, rare-forms 3, serial-commas 4 — tools@d94cdbce 2026-12-03` | `29/29` (`100%`), 6 pp., `0` real errors | First publication; 33 reading divisions (Title Page + I–XXXII) + 4 Charles H. White plates; HTML verified |
