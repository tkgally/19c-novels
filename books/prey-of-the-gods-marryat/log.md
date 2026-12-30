# The Prey of the Gods — Florence Marryat (1872)

IA: `preyofgodsnovel00marr` (Fisher - University of Toronto; 330 leaves; single-volume F. Warne & Co. yellowback edition, first published in three volumes by Richard Bentley, 1871).
Eligibility: re-checked before Stage 1 (per coordinator assignment; 1872 single-volume edition of 1871 English novel).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, 0 to fix, 0 waived) | Next step: coordinator publish (`tools/publish.py prey-of-the-gods-marryat`).

## Page map
- `p0000`: colour card (`hidden_leaves`, `addToAccessFormats="false"`)
- `p0001`: front cover (yellowback; "THE PREY OF THE GODS / BY FLORENCE MARRYAT / LONDON: FREDERICK WARNE & CO.") — cropped to `images/cover.jpg` (626×1000, full colour)
- `p0002`: inside front paste-down (library bookplate over publisher ads)
- `p0003`: front fly-leaf (publisher ads: The Companion Library — Two Shilling Volumes)
- `p0004`: blank verso
- `p0005`: title page ("THE PREY OF THE GODS. / A Novel. / BY / FLORENCE MARRYAT, / [MRS ROSS CHURCH,] / ...") with F. Warne & Co. shield monogram (omitted) and Swinburne + Tennyson epigraphs
- `p0006`: blank verso (`[[blank]]`)
- `p0007`–`p0008`: Contents (pp. [iii]–iv; Chapters I–XXXVII; `reading: false`)
- `p0009`–`p0321`: novel text, printed pp. 1–313 (ends with "THE END." and Ballantyne, Hanson and Co. printer's colophon on p. 313)
- `p0322`: blank verso
- `p0323`–`p0327`: publisher's advertisements (5 pp.)
- `p0328`: back cover ad (The Chandos Classics)
- `p0329`: colour card (`hidden_leaves`, `addToAccessFormats="false"`)

Scan check: all 9 contact sheets (`sheet-01.jpg`..`sheet-09.jpg`), pixel-extent dimension scan (median 1104×1800, min h=1800, max h=1800, min w=1066, max w=1200; only colour cards `p0000`/`p0329` at 1200×1800 exceed 8% from median), and 13 full-size leaves (`p0001`, `p0005`, `p0007`, `p0008`, `p0009`, `p0030`, `p0075`, `p0120`, `p0165`, `p0210`, `p0255`, `p0290`, `p0321`) checked 2026-12-30; problems: none. Very clean, evenly lit, legible print throughout.

## Decisions
- `hidden_leaves`: `[0, 329]` strictly from IA `_scandata.xml` `addToAccessFormats="false"`.
- Cover image: `images/cover.jpg` cropped from full-colour `p0001` (`0.02,0.015,0.975,0.995`, `--max 1000`, 626×1000, 188 KB). No interior plates or chapter ornaments present. Recommended to **feature** in the cover carousel (illustrated colour Victorian yellowback with clear title/author/imprint).
- Draft `--pages` range: `p0005,p0007-p0321` (316 pages: title page `p0005`, Contents `p0007`–`p0008`, text `p0009`–`p0321`), omitting blank `p0006` (later added as `[[blank]]` for `leaves` check = 317 page files total), colour cards, covers, and publisher ads.
- Note on house style: `Mr` and `Mrs` are printed without periods (`Mr Slade`, `Mrs Ross Church`); spaced punctuation before `; : ! ?` is Victorian style (normalized to modern spacing by `normalize.py`).
- Drive cache: 11 parts (84.2 MB) uploaded to `19C Novels/prey-of-the-gods-marryat` (folder id `1PhXbapJXYfGU5lVmP5tmzrS7GaIlFOYE`), recorded in `source.json`.
- Stage 4 judge & inline-markup crop checks: `p0015` (`lit up as the unrestf`), `p0018` (`fiddle, faddle!`), `p0097` (`upon it`), `p0142` (`defied` → `[[corr defied|deified]]`), `p0185` (`Auberon!—<i>her</i> Auberon!`), `p0277` (`<i>shall never marry again</i>`), `p0280` (`his wife` roman), `p0309` (`<i>wish</i>`), `p0237` (removed spurious `[[cont]]`).
- Stage 4 structural fixes: added `p0006.txt` (`[[page ?]]\n\n[[blank]]`), closed quote on `p0005` (`“HER LORD AND MASTER,”`), removed `[[image: publisher’s monogram shield]]` on `p0005`, set `p0007` to `[[page iii]]` and `p0009` to `[[page 1]]` removing drop-head title `THE PREY OF THE GODS.`, removed space after `[[fnref *]]` on `p0079`, removed spurious `[[cont]]` on `p0080` (stanza break) and `p0118` (mid-page after verse), set `keep_hyphens: ["p0164"]` (`love-affairs`).
- Verified `[[corr]]` markers: **19** unmistakable printer's errors confirmed on magnified crops (`p0015` `hears`, `p0028` `corrider`, `p0130` `almosts`, `p0133` `word. rises,`, `p0142` `defied`, `p0157` `Anberon’s`, `p0199` `sudder`, `p0205` `to much`, `p0211` `not see`, `p0231` `I I`, `p0243` `anthing`, `p0245` `Gwvnne`, `p0254` `to to`, `p0256` `twelvemonth..`, `p0259` `It it`, `p0279` `Five minute`, `p0285` `injuiry.`, `p0305` `I I`, `p0310` `Auburn Slade’s`). Kept `p0230` `draw about` (grammatical present tense) and `p0018` `fiddle, faddle!` as printed.
- Contents discrepancy: printed Contents (`p0008`) lists `XXXVI. TEN YEARS LATER, 289`; chapter heading (`p0297`) prints `Ten Years After.` (kept as printed).
- Worddiff (`p0`): `djvu=129182 ours=125516 flagged=44` — all 44 flags are running headers, signature letters, front/back ads, or garbled IA OCR (`p0005`, `p0007`, `p0008`, `p0133`, `p0198`, `p0321`); 0 dropped lines.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-30 | coordinator/book-marryat | 330 leaves (316 drafted) | IA fetched, Drive cached (11 parts), `cover.jpg` cropped, 13 draft batches prepared (`batch-01.md`..`batch-13.md`) |
| Stage 2 draft/fallback | 2026-12-30 | pro + tesseract/pro | 316 (32 direct + 284 fallback) | Recitation blocks on 284 leaves; seeded via local Tesseract (`OMP_THREAD_LIMIT=1`) + Pro JSONL corrections (`tools/ocr_fallback.py`) |
| Stage 2–3 verify/judge | 2026-12-30 | flash + pro | 316 | Independent Flash second pass + Pro blind judge (13 spots on 12 pages) |
| Stage 4 preflight | 2026-12-30 | book-marryat | 317 page files | 19 `[[corr]]` markers verified on crops, `worddiff` 0 dropped lines, `preflight PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-30 | `preflight PASS: prey-of-the-gods-marryat v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 4, contents 1, accents 3, serial-commas 4, missing-stop 19, catchwords 1 — tools@dd66c366d 2026-12-30` | corpus audit | 317 page files, ~122,966 raw words, 19 `[[corr]]` markers, `epubcheck` 0/0/0, ODT OK |
