# The Lake of Windermere: A Novel — Anonymous (1791)

IA: `bp_605291` (University of Alberta Library, Bruce Peel Special Collections; 526 prepared leaves, 500 ppi, 2 vols. scanned sequentially in 1 IA item).
Eligibility: re-checked 2026-12-23: original English epistolary novel published anonymously (“By the Editor of the Letters of Maria”; attributed in a library pencil note on `p0003` and Cambridge University Library’s record for *The Letters of Maria* to “Miss Street”) in 1791 (London: Printed for W. Lane, at the Minerva, Leadenhall-Street, 2 vols., first ed.). Complete, crisp 500 ppi University of Alberta scan (`bp_605291_jp2.zip`, 526 leaves: Vol. I pp. [1]–236 “END OF THE FIRST VOLUME.” and Vol. II pp. [1]–255 [final three leaves misnumbered 197, 252, 253 by the 1791 printer] “FINIS.”). Not in Project Gutenberg (`site:gutenberg.org`), Standard Ebooks, English Wikisource API, Faded Page, Chawton House, or Penn Online Books Page; quoted-phrase search (`"Will dissipation for a moment pause"`) returns zero results; Open Library (`OL32009307W`) and web search show only the 1791 Minerva Press edition and no post-1914 print edition or free digital reading text (Cambridge University Library’s Oates.506 note even assumed *The Lake of Windermere* lost). Published 1791 (< 1914) satisfies Rule 5.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, HTML preview checked) | Next step: Publication via `@publisher`.

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: Vol. I untitled leather front cover
- `p0002`: Vol. I inside front cover + University of Alberta bookplate
- `p0003`: Vol. I flyleaf with pencil `[Attributed to Miss Street]` + U of Alberta bookplate
- `p0004`–`p0006`: Vol. I blank flyleaves
- `p0007`: Vol. I half-title (`THE LAKE OF WINDERMERE.`)
- `p0008`: blank verso
- `p0009`: Vol. I title page (`THE LAKE OF WINDERMERE. A NOVEL. IN TWO VOLUMES. VOLUME THE FIRST. BY THE EDITOR OF THE LETTERS OF MARIA. LONDON: PRINTED FOR W. LANE, AT THE Minerva, LEADENHALL-STREET. M DCC XCI.`) — used as `images/cover.jpg`
- `p0010`: blank verso
- `p0011`–`p0246`: Vol. I body text, pp. [1]–236 (`p0011` = p. [1], drop-head title `THE LAKE OF WINDERMERE.`, Letter I; continuous pagination `folio = leaf - 10` through `p0246` = p. 236, end of Letter LXV, `END OF THE FIRST VOLUME.`; includes embedded tale *Sir Alan; A Tale, of the Fourteenth Century* on pp. 75–113 / `p0085`–`p0123`)
- `p0247`–`p0249`: Vol. I blank rear endpapers
- `p0250`: Vol. I untitled leather back cover
- `p0251`–`p0252`: IA `Delete` blank transition frames (`hidden_leaves`)
- `p0253`: Vol. II untitled leather front cover
- `p0254`: Vol. II inside front cover + U of Alberta bookplate
- `p0255`–`p0258`: Vol. II blank flyleaves
- `p0259`: Vol. II half-title (`THE LAKE OF WINDERMERE.`) — JSON only (`reading: false`)
- `p0260`: blank verso — JSON only (`reading: false`)
- `p0261`: Vol. II title page (`VOLUME THE SECOND.`) — JSON only (`reading: false`)
- `p0262`: blank verso — JSON only (`reading: false`)
- `p0263`–`p0517`: Vol. II body text, pp. [1]–255 (255 leaves; `p0263` = p. [1], drop-head title `THE LAKE OF WINDERMERE.`, Letter LXVI; continuous pagination `folio = leaf - 262` through `p0514` = p. 252, Letter CXVI [misprint for CXLVI]; final three leaves misprinted `197`, `252`, `253` on `p0515`–`p0517` for pp. 253–255, Letters CXLVII–CXLVIII ending `FINIS.`; catchwords verified continuous across all transitions)
- `p0518`–`p0523`: Vol. II blank rear endpapers
- `p0524`: Vol. II untitled leather back cover
- `p0525`: IA `Delete` frame (`hidden_leaves`)

Scan check: all 14 contact sheets (`sheet-01.jpg`–`sheet-14.jpg`) and 18 full-size leaves (`p0009`, `p0011`, `p0085`, `p0168`, `p0246`, `p0261`, `p0263`, `p0351`, `p0418`, `p0455`, `p0472`, `p0473`, `p0512`, `p0513`, `p0514`, `p0515`, `p0516`, `p0517`) visually inspected 2026-12-23, plus automated paper-height and text-height pixel-extent scan across all 491 body leaves (median paper height 1568 px, zero leaves < 90%, zero short/torn pages). No missing or duplicated leaves. Old pencil/ink scribbles appear on Vol. II pp. 210–211 and 254 (`p0472`, `p0473`, `p0516`), but every printed letter remains clearly legible. No illustrations or decorative ornaments (only plain horizontal printer’s rules).

## Decisions
- Combined single digital edition with Volume I (`p0011`) and Volume II (`p0263`) as `part` divisions; Vol. I half-title (`p0007`–`p0008`) and Vol. II half-title/title page (`p0259`–`p0262`) kept in JSON only (`reading: false`).
- `source.hidden_leaves`: `[0, 251, 252, 525]` (matching `addToAccessFormats="false"` in `bp_605291_scandata.xml`).
- `images/cover.jpg`: cropped from Volume I’s title page (`p0009`) in full colour, since the leather outer cover (`p0001`) has no readable title.
- Author listed as `Anonymous` (matching title page “By the Editor of the Letters of Maria” and ledger slug), noting the library/scholarly attribution to “Miss Street” in `summary` and `notes_on_text`.
- 1791 printing uses long `ſ`, bottom-right catchwords, printer’s signatures (`VOL. I. B`, `B 2`, etc.), and drop-head titles (`THE LAKE OF WINDERMERE.`) on Vol. I p. [1] and Vol. II p. [1] — all handled per `notes/style.md` and `notes/lessons.md`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-23 | Gemini Pro | 499 (`p0007`–`p0246`, `p0259`–`p0517`) | 20 batches, 0 recitation blocks; normalized (260 files touched) |
| Verify | 2026-12-23 | Gemini Flash | 499 (`p0007`–`p0246`, `p0259`–`p0517`) | 20 batches; `apply-verify` 47 applied, 0 skipped; 1 `[[cont]]` (`p0502`) & 4 inline-markup edits (`p0025`, `p0184`, `p0212`, `p0474`) scan-verified |
| Judge | 2026-12-23 | Gemini Pro (blind) | 38 pages (42 spots) | 30 draft, 12 verified (39 high, 3 medium); all 30 `judge/report.txt` items checked on scans |
| Stage 4 | 2026-12-24 | Main worker | 499 (63,452 words) | Checked all preflight observe items, `f↔s` corpus sweep (`p0134` `myfelf`→`myself`, `p0183` `fought`→`sought`), `f→s`-normalized `worddiff` (0 dropped lines/words), removed 5 post-`<verse>` `[[cont]]` (`p0159`/`p0176`/`p0332`/`p0380`/`p0414`) & kept catchword `p0240` `months.`, standardized 16 `<sc>` signatures to plain caps + `p0406` `BAD`, fixed `p0025` `<verse>`, `p0085` stray `[[break]]`, `p0190` `<i>à la</i> distance`, `p0474` italic `<i>FINAL…</i>`, `p0506` dust speck; marked 55 scan-confirmed 1791 printer’s errors with `[[corr]]`; 10 `leaves` waivers for binding-break endpapers/covers/bookplate `p0247`–`p0250`, `p0253`–`p0258`; HTML preview rendered and checked (`index.html`, `01.html`, `02.html`, `03.html`, `28.html`, `67.html`, `69.html`, `151.html`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | `preflight PASS: lake-of-windermere-anonymous v1 — 0 to fix, 10 waived; to look at: hyphen-joins 12, folios 7, quote-balance 6, accents 1, serial-commas 2 — tools@000d7abd8 2026-12-24` | pending | First publication (2 vols. combined into 1 digital edition; 499 pages, 63,452 words, 55 `[[corr]]`) |
