# Marcelle: An Historical Novel — Hampden Burnham (1905)

IA: `31383024065990` (Vancouver Public Library; 500 ppi; 420 leaves).
Eligibility: checked 2026-12-22 in `data/queue.json` (original English Canadian historical novel published 1905 by William Briggs, Toronto; John Hampden Burnham, 1860–1940; complete 500 ppi VPL scan with `_jp2.zip`; no free digital reading edition or post-1914 print edition).

## Status
Stage reached: Stage 2 Pro draft checked & normalized (407/407, 0 refused); verify batches prepared (17 batches) | Next step: Flash second-pass verify wave.

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (illustrated dark cloth: “MARCELLE / An Historical Novel / Hampden Burnham”, Frontenac portrait)
- `p0002`: inside front board with Vancouver Public Library reference bookplate
- `p0003`: front flyleaf with library barcode
- `p0004`: blank verso
- `p0005`: title page (with Parkman epigraph and small printer’s ornament; Toronto: William Briggs, 1905)
- `p0006`: copyright page (Canada, 1905, Hampden Burnham)
- `p0007`: dedication (“INSCRIBED TO M. Benjamin Sulte, C.M.G., President of the Royal Society of Canada”)
- `p0008`: blank verso (IA digitization stamp)
- `p0009`–`p0019`: Introduction (pp. [v]–xv)
- `p0020`: blank verso
- `p0021`–`p0413`: novel text, Chapters I–XLII (pp. 17–409; continuous pagination, ending on p. 409 “is fair—for Marcelle is happy.”)
- `p0414`–`p0417`: blank back endpapers
- `p0418`: back cloth cover (blank)
- `p0419`: colour card (`hidden_leaves`)

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), 12 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0009`, `p0021`, `p0088`, `p0167`, `p0248`, `p0319`, `p0384`, `p0413`), and a pixel-extent height check across all text leaves (`p0009`–`p0413`) checked 2026-12-23; problems: none (all 16 short/blank leaves in `p0009`–`p0413` are normal chapter/section endings or blank verso `p0020`; zero missing, duplicated, clipped, torn, or unreadable text pages).

## Decisions
- `images/cover.jpg` cropped from full-size colour front cover (`p0001`), where title and author are clearly readable.
- No internal plates or illustrations; small fleuron ornament on title page (`p0005`) cropped as `images/p0005-1.jpg`.
- Transcribed leaf range: `p0005`–`p0007`, `p0009`–`p0019`, `p0021`–`p0413` (407 leaves; excluding colour cards, boards/endpapers, and blank versos `p0008`, `p0020`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-23 | Gemini Pro | 407 (`5-7,9-19,21-413`) | 407/407 direct, 0 refused; `normalize.py` changed 212 files |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
