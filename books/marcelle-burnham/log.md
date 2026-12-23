# Marcelle: An Historical Novel — Hampden Burnham (1905)

IA: `31383024065990` (Vancouver Public Library; 500 ppi; 420 leaves).
Eligibility: checked 2026-12-22 in `data/queue.json` (original English Canadian historical novel published 1905 by William Briggs, Toronto; John Hampden Burnham, 1860–1940; complete 500 ppi VPL scan with `_jp2.zip`; no free digital reading edition or post-1914 print edition).

## Status
Stage reached: Stage 4 complete — `preflight.py` PASS (`0 to fix`, `0 waived`; `epubcheck` 0/0/0; LibreOffice ODT PASS); ready to publish.

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (illustrated dark cloth: “MARCELLE / An Historical Novel / Hampden Burnham”, Frontenac portrait)
- `p0002`: inside front board with Vancouver Public Library reference bookplate
- `p0003`: front flyleaf with library barcode
- `p0004`: blank verso
- `p0005`: title page (with Parkman epigraph and small printer’s ornament; Toronto: William Briggs, 1905)
- `p0006`: copyright page (Canada, 1905, Hampden Burnham; `reading: false`)
- `p0007`: dedication (“INSCRIBED TO M. Benjamin Sulte, C.M.G., President of the Royal Society of Canada”)
- `p0008`: blank verso (IA digitization stamp; `[[blank]]`)
- `p0009`–`p0019`: Introduction (pp. [v]–xv)
- `p0020`: blank verso (`[[blank]]`)
- `p0021`–`p0413`: novel text, Chapters I–XLII (pp. 17–409; continuous pagination, ending on p. 409 “is fair—for Marcelle is happy.”)
- `p0414`–`p0417`: blank back endpapers
- `p0418`: back cloth cover (blank)
- `p0419`: colour card (`hidden_leaves`)

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), 12 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0009`, `p0021`, `p0088`, `p0167`, `p0248`, `p0319`, `p0384`, `p0413`), and a pixel-extent height check across all text leaves (`p0009`–`p0413`) checked 2026-12-23; problems: none (all 16 short/blank leaves in `p0009`–`p0413` are normal chapter/section endings or blank verso `p0020`; zero missing, duplicated, clipped, torn, or unreadable text pages).

## Decisions
- `images/cover.jpg` cropped from full-size colour front cover (`p0001`), where title and author are clearly readable (carousel kind: `cover`).
- No internal plates or illustrations; small fleuron ornament on title page (`p0005`) cropped as `images/p0005-1.jpg` and listed in `book.json` `ornaments`.
- Omitted drop-head title `MARCELLE` above `# Chapter I.` on `p0021`.
- Added `"keep_hyphens": ["p0253"]` (`serving-women`, matching `serving-man` on `p0059`).
- Added blank page files `p0008.txt` and `p0020.txt` (`[[blank]]`) for leaf continuity.
- Verified both unjudged Flash italic removals on magnified crops (`p0026` `The Blessed Virgin`, `p0231` `Rigot` — both roman on scan, kept Flash's edits) and all 3 judge spots (`p0336` `not`, `p0243`/`p0404` literal `coureurs-de bois`).
- Confirmed all 16 `[[corr]]` printer’s errors on magnified scan crops: `p0096` `ust`→`Just`, `p0163` `mysoul!`→`my soul!`, `p0177` `meeeting-place`→`meeting-place`, `p0181` `preecded`→`preceded`, `p0217` `Fortenac`→`Frontenac`, `p0239` `familiarly.”`→`familiarly.`, `p0248` `sublety`→`subtlety`, `p0252` `the the`→`the`, `p0276` `bethrothal`→`betrothal`, `p0298` `It`→`In`, `p0302` `Father`→`“Father`, `p0314` `to to`→`to`, `p0360` `aud`→`and`, `p0375` `misforture`→`misfortune`, `p0376` `Excelleney`→`Excellency`, `p0411` `greater`→`greater.`.
- Confirmed printed accent/spelling variants faithfully kept on crops: `Chateau` (`p0334`, `p0384`), `Elise` (`p0095`), `Francois` (`p0320`), `polities` (`p0040`), `duc` (`p0244`), `employe` (`p0284`).
- `worddiff.py` vs `_djvu.txt`: `djvu=99748 ours=98900 flagged=3` (all 3 flags are library bookplate, IA digitization stamp, and back cover OCR noise; 0 dropped lines/words).
- Built and inspected HTML (`index.html`, `01.html`–`04.html`, `45.html`): cover, title page with Parkman epigraph and ornament, dedication, introduction, and Chapters I–XLII render cleanly.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-23 | Gemini Pro | 407 (`5-7,9-19,21-413`) | 407/407 direct, 0 refused; `normalize.py` changed 212 files |
| Verify | 2026-12-23 | Gemini Flash | 407 | 6 corrections applied, 0 skipped; 2 unjudged italic removals confirmed on crops |
| Judge | 2026-12-23 | Gemini Pro | 3 spots / 3 pages | `{'verified': 2, 'draft': 1}`; all verified on crops |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | `preflight PASS: marcelle-burnham v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, quote-balance 2, accents 3, rare-forms 3, serial-commas 2, catchwords 1 — tools@28ddbb756 2026-12-23` | — | 409 leaves (407 transcribed + 2 blank versos), 46 divisions (45 reading), 97,193 reading words, 16 `[[corr]]` |
