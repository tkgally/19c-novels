# Saint Leger; A Romance — Richard B. Kimball (1862)

IA: `saintlegerromanc00kimbuoft` (Robarts - University of Toronto; 404 leaves; `_jp2.zip` + `_djvu.txt`, no `_scandata.xml`).
Eligibility: re-checked 2026-12-30: original English philosophical romance by Richard Burleigh Kimball (1816–1892), first published in 1850 as *Saint Leger, or The Threads of Life*, here in the 1862 New York edition (George P. Putnam, 532 Broadway). No Project Gutenberg, Standard Ebooks, Faded Page, or Online Books Page reading edition; Wikisource lists only an unstarted transcription link for the 1850 edition. Only 1850–1862 editions and print-on-demand scan replicas exist. Author died 1892 (>70 years ago). Complete 500 ppi scan on IA.

## Status
Status: ready to publish
Stage reached: Stage 4 complete (`preflight.py` PASS, `worddiff.py` clean) | Next step: publish (`publisher`)

## Page map
- `p0001`–`p0007` — front board, pastedown, blank flyleaves, handwritten ownership inscription ("Mrs Maggie S. Scott / New York May 29th 1866"), MSN digitization notice, blank leaf (skip)
- `p0008` — engraved portrait frontispiece of Richard B. Kimball ("C. L. Elliott", "H. B. Hall", facsimile autograph "Yours truly / Richard B. Kimball") → `images/p0008-1.jpg` (`kind: "front", reading: false`, displayed via `frontispiece: "p0008-1"`)
- `p0009` — tissue guard over title page (`[[blank]]`)
- `p0010` — blank leaf (`[[blank]]`)
- `p0011` — title page (`kind: "titlepage"`, also used for `images/cover.jpg`)
- `p0012` — copyright verso (1862, Richard B. Kimball; University of Toronto stamp)
- `p0013` — Prologue ("At the age of twenty-three years…", printed in italics; `kind: "preface"`, rendered in roman in reading editions)
- `p0014` — blank verso
- `p0015` — Book I half-title with epigraph (Lucian, *Vitarum Auctio*, 303) (`kind: "part"`)
- `p0016` — blank verso
- `p0017`–`p0200` — Book I, pp. [7]–190 (folio = leaf − 10)
- `p0201` — Book II half-title (p. [191]) with epigraphs (Aeschylus, Empedocles) (`kind: "part"`)
- `p0202` — blank verso (p. [192])
- `p0203`–`p0238` — Book II, pp. [193]–228 (folio = leaf − 10)
- `p0239` — Book III half-title (p. [229]) with epigraphs (Aeschylus) (`kind: "part"`)
- `p0240` — blank verso (p. [230])
- `p0241`–`p0310` — Book III, pp. [231]–300 (folio = leaf − 10)
- `p0311` — Book IV half-title (p. [301]) with epigraph (Plato, *Phaedrus*, 279, B) (`kind: "part"`)
- `p0312` — blank verso (p. [302])
- `p0313`–`p0354` — Book IV, pp. [303]–344 (folio = leaf − 10)
- `p0355` — Book V half-title (p. [345]) with epigraphs (Aeschylus) (`kind: "part"`)
- `p0356` — blank verso (p. [346])
- `p0357`–`p0394` — Book V, pp. [347]–384 (`THE END.` on `p0394` / p. 384; folio = leaf − 10)
- `p0395`–`p0400`, `p0402`–`p0405` — blank leaves, library slip, colour cards (skip; `p0401` absent in IA `_jp2.zip`)

Scan check: all 11 contact sheets and 17 full-size leaves (`p0008`, `p0009`, `p0011`, `p0012`, `p0013`, `p0015`, `p0017`, `p0100`, `p0201`, `p0239`, `p0240`, `p0241`, `p0311`, `p0355`, `p0356`, `p0394`, `p0395`) checked 2026-12-30; problems: none (faint portrait offset on title page `p0011`, text completely legible; no missing or clipped text pages).

## Decisions
- `cover.jpg` uses `p0011` title page (`carousel` kind: `title`).
- `p0008` engraved portrait extracted as `images/p0008-1.jpg` and configured as `frontispiece`.
- No `_scandata.xml` on IA, so `source.hidden_leaves` is `[]`.
- `p0009` (tissue guard) and `p0010` (blank leaf) created as `[[blank]]` so leaf sequence `p0008`–`p0394` has no gaps.
- `p0013` prologue marked `kind: "preface"` (titled `"Prologue"`).
- `keep_hyphens`: `["p0048", "p0139"]` (`by-standers`, `land-scapes`).
- 13 `[[corr]]` marks for unmistakable compositor errors (incl. `p0011` `Gandia|Gaudia`, `p0015` `great.|great,`, `p0033` `|.` after `territories`, `p0044` `tone.|tone,` & `gentlemau|gentleman`, `p0059` `ouly|only`, `p0090` `possble|possible`, `p0129` `uot|not`, `p0238` `uot|not`, `p0274` `|.` after `eighteen`, `p0335` `|.` after `was`, `p0339` `|.` after `was`, `p0379` `and.|and,`).
- 47 worn/chipped stereotype-plate misreads restored to intended words after checking `judge/report.txt` and scan images (e.g. `l`→`I`, `c`→`o`, `n`→`h`, `u`→`n`, `d’sappeared`→`disappeared`, `distan:`→`distant`, `W. lfgang`→`Wolfgang`).
- Mid-page `[[cont]]` removed after `</verse>` on `p0131` and `p0144`.
- Genuine rare/foreign words verified and preserved (`alterative` `p0130`, `hankers` `p0131`, `guter`/`holdes`/`unter` `p0236`–`p0237`, `tunc`/`diu` `p0276`, `coney` `p0313`, `sifter` `p0321`, `essen` `p0363`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-30 | Gemini Pro (`sl-draft-1..4`) | 384 (+ `p0008` frontispiece) | 0 missing, 0 recitation blocks; normalized (154 files changed) |
| Verify | 2026-12-30 | Gemini Flash (`gemini-3.8-flash-tiered`, `sl-ver-1..8`) | 385 | 180 corrections applied, 0 skipped, 0 length outliers |
| Judge | 2026-12-30 | Gemini Pro (`sl-judge-1..2`) | 119 (151 spots) | `draft`: 61, `verified`: 87, `neither`: 3; 97 items reviewed in `report.txt` |
| Worddiff | 2026-12-30 | `tools/worddiff.py` | 385 vs `_djvu.txt` | `djvu=118516 ours=116272 flagged=17` (all Greek, Fraktur German, or library slip; 0 dropped English lines) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: saint-leger-kimball v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, quote-balance 21, drop-head-title 3, verse-joins 2, accents 16, rare-forms 10, serial-commas 2, missing-stop 1, lowercase-after-stop 3 — tools@0998147c1 2026-12-30` | pending periodic audit | Ready to publish (all Books I–V chapters normalized to `#`) |
