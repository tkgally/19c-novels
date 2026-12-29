# The Palace of Logs — Robert Barr (1912)

IA: `palaceoflogs00barr` (Fisher - University of Toronto; 330 leaves; 360 ppi; `_scandata.xml` `addToAccessFormats="false"` leaves: `[0, 329]`).
Eligibility: re-checked 2026-12-29 in `data/queue.json`: original English novel (London: Mills & Boon, Limited, 1912, 1 vol.). Complete scan through printer colophon (`Printed by Hazell, Watson & Viney, Ld., London and Aylesbury.`) on p. 316 (`p0324`). No free digital reading edition elsewhere; no post-1914 print edition.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, 0 to fix, 0 waived; `worddiff` clean) | Drive folder: `19sUgvhl2VNTUAoQj-gwpPswoSyU7tvCq` (10 parts, 75.4 MB) | Next step: `@verifier` independent verification, then `@publisher`.

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (`The Palace of Logs / ROBERT BARR`) — extracted in colour to `images/cover.jpg` (625×1000)
- `p0002`: front paste-down / endpaper with Thomas Fisher Rare Book Library bookplate
- `p0003`: blank front flyleaf
- `p0004`: Internet Archive 2024 digitization notice
- `p0005`: half-title (`THE PALACE OF LOGS`, manuscript owner note omitted)
- `p0006`: Mills & Boon’s New Novels advertisement leaf (verso of half-title)
- `p0007`: title page (`THE PALACE OF LOGS / BY / ROBERT BARR / ... / MILLS & BOON, LIMITED / 49 RUPERT STREET / LONDON, W.`)
- `p0008`: dedication (`TO / MY FRIEND / ALEXANDER M. SULLIVAN, K.C. / DUBLIN / Published 1912`)
- `p0009`: Chapter I opening (unnumbered p. 1; manuscript owner name `Emily Poole` at top omitted; drop-head book title omitted; printer’s signature `I` at bottom omitted)
- `p0010`–`p0324`: body text, printed pp. 2–316 continuous (no gaps, duplicates, or clipped lines; ends at printer colophon on `p0324`)
- `p0325`–`p0327`: blank rear endpapers/flyleaves
- `p0328`: rear cover (blank)
- `p0329`: colour card (`hidden_leaves`)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), 12 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0008`, `p0009`, `p0030`, `p0080`, `p0150`, `p0220`, `p0306`, `p0324`), and full-corpus pixel-extent height scan (median 1064×1800, body median ink height 1708 px, 0 short body leaves <75%) checked 2026-12-29; problems: none.

## Decisions
- Cover image: front cover (`p0001`) has clearly readable title and author (`The Palace of Logs / Robert Barr`).
- No printed Table of Contents; generated TOC replaces it.
- Chapter openings use leading capital + small caps (no drop initials); printer’s signatures at chapter bottoms omitted.
- No internal illustrations or decorative head-/tail-pieces.
- `source.hidden_leaves` kept strictly to `[0, 329]` from IA `_scandata.xml` `addToAccessFormats="false"`.
- `keep_hyphens`: `["p0017", "p0288"]` (`aide-de-camp`, `re-echoed`).
- `[[corr]]` printer’s error corrections (8 total, all confirmed on magnified crops): `p0007` `TEXLA→TEKLA`, `p0032` `place,→place.`, `p0050` `semed→seemed`, `p0105` `Tablot→Talbot`, `p0199` `streeet→street`, `p0284` `Theee→These`, `p0296` `Yontodega→Yondotega`, `p0304` `na.me→name`.
- Crop-checked non-errors: `p0017` `failuré` (ink speck above `e`, fixed to `failure`), `p0138` `briber` (`briber nor bribed`, kept), `p0236` `against it.’’` (normalized to `”`), `p0261` `here——from` (2-em dash confirmed), `p0302` `calm,` (round period with ink fuzz below, fixed to `calm.`), `p0317` `Halimand` (proper name kept as printed).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-29 | Gemini Pro | 4 (`p0005`–`p0007`, `p0056`) | Remaining body hit recitation blocks |
| Draft (fallback) | 2026-12-29 | Tesseract + Gemini Pro JSONL | 316 (`p0008`–`p0055`, `p0057`–`p0324`) | 7 chunks; 2 skipped patches on `p0235` fixed against scan |
| Verify | 2026-12-29 | Gemini Flash | 320 (`p0005`–`p0324`) | 13 corrections applied, 0 skipped, 0 length outliers |
| Judge (blind) | 2026-12-29 | Gemini Pro | 6 spots on 6 pages | verified 4, draft 2; all 5 report spots + `p0067` reviewed |
| Worddiff | 2026-12-29 | `worddiff.py` vs `_djvu.txt` | 320 | `djvu=70537 ours=69131 flagged=9` (all headers/front/noise; 0 dropped lines) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `preflight PASS: the-palace-of-logs-barr v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, rare-forms 1, serial-commas 1, catchwords 1 — tools@8b8ea8467 2026-12-29` | — | `epubcheck` 0/0/0; LibreOffice ODT OK; ~66,822 reading words |
