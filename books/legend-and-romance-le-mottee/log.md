# Legend and Romance: A Novel — Marianne G. Le Mottée (1893)

IA: `legendromancenov00lemo` (Thomas Fisher Rare Book Library, University of Toronto; 300 leaves, 360 ppi; London: Digby, Long & Co., 1893, “A New Edition”, pictorial yellowback boards `yel 00176`). Drive cache folder (`legend-and-romance-le-mottee`): `1KzJEgFTL94gtsPRtBD1Lb4deGy5b68pM` (6 zip parts, 43.8 MB).
Eligibility: vetted and re-confirmed 2026-12-08 (`data/queue.json`): complete 360 ppi Thomas Fisher / U of T scan with `_jp2.zip`; original English novel published 1893 (1700–1913); no free digital reading edition on PG, Standard Ebooks, Wikisource, Faded Page, Celebration of Women Writers, Online Books Page, or web search; no post-1914 reset print edition; pre-1914 Rule 5 satisfied.

## Status
Stage reached: Stage 4 complete (all Python preflight checks pass: 0 to fix, 0 waived; 30 divisions / 27 reading, 36,798 reading words) | Next step: Full `preflight.py` (incl. `epubcheck` + LibreOffice ODT), HTML visual check, and `publish.py` + `carousel.py add --kind cover`.

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: pictorial yellowback front cover (`PRICE TWO SHILLINGS / LEGEND AND ROMANCE / BY MARIANNE G. LE MOTTÉE / DIGBY, LONG & CO., LONDON`) → cropped in full colour as `images/cover.jpg`
- `p0002`: University of Toronto Library bookplate + pencil provenance note
- `p0003`: blank flyleaf
- `p0004`: IA digitization notice leaf
- `p0005`: half-title (`LEGEND AND ROMANCE`)
- `p0006`: boxed publisher’s list (`NEW EDITIONS OF POPULAR NOVELS.`)
- `p0007`: title page (`LEGEND AND ROMANCE / A NOVEL / BY / M. G. LE MOTTÉE / A NEW EDITION / London / DIGBY, LONG & Co., PUBLISHERS / 18 BOUVERIE STREET, FLEET STREET, E.C. / 1893.`)
- `p0008`: blank verso of title page
- `p0009`–`p0011`: `CONTENTS.` (pp. [v]–vii; Parts I–III, Chapters I–XXIII with chapter titles)
- `p0012`: blank verso of Contents (p. [viii])
- `p0013`–`p0159`: **Part I**, Chapters I–XIII, pp. [1]–147 (`END OF PART I.` on `p0159`; `leaf = page + 12` throughout):
  - Ch. I (`p0013`, p. [1]), Ch. II (`p0021`, p. 9), Ch. III (`p0031`, p. [19], unnumbered in print), Ch. IV (`p0040`, p. 28), Ch. V (`p0048`, p. 36), Ch. VI (`p0056`, p. 44), Ch. VII (`p0066`, p. 54), Ch. VIII (`p0078`, p. 66), Ch. IX (`p0091`, p. 79), Ch. X (`p0105`, p. 93), Ch. XI (`p0121`, p. 109), Ch. XII (`p0137`, p. 125), Ch. XIII (`p0151`, p. 139)
- `p0160`: blank verso (p. [148])
- `p0161`–`p0245`: **Part II**, Chapters XIV–XX, pp. 149–233 (`leaf = page + 12` throughout):
  - `PART II.` + Ch. XIV (`p0161`, p. 149), Ch. XV (`p0175`, p. 163), Ch. XVI (`p0187`, p. 175), Ch. XVII (`p0196`, p. 184), Ch. XVIII (`p0204`, p. 192), Ch. XIX (`p0219`, p. 207), Ch. XX (`p0232`, p. 220)
- `p0246`: blank verso (p. [234])
- `p0247`–`p0286`: **Part III**, Chapters XXI–XXIII, pp. 235–274 (`THE END.` + Digby, Long & Co. imprint at foot of `p0286`; `leaf = page + 12` throughout):
  - `PART III.` + Ch. XXI (`p0247`, p. 235), Ch. XXII (`p0262`, p. 250), Ch. XXIII (`p0271`, p. 259)
- `p0287`–`p0294`: Digby, Long & Co. `May 1893.` publisher’s catalogue (pp. [1]–[2], 3–8; note `_scandata.xml` mislabels `p0287`–`p0288` as pp. 275–276 and `p0289`–`p0297` as pp. 3–11, whereas visual inspection confirms the novel ends on `p0286` = p. 274 `THE END.` and the catalogue starts on `p0287`) — excluded from transcription (`--pages 5-286`)
- `p0295`–`p0297`: blank endpapers
- `p0298`: back cover (`DIGBY, LONG & CO.’S NEW NOVELS.`)
- `p0299`: colour card (`hidden_leaves`)

Scan check (2026-12-08): All 8 contact sheets (`sheet-01.jpg`..`sheet-08.jpg`), full-leaf PIL pixel-extent / text-height / edge-clipping scan across all 300 leaves, and 23 full-size leaves (`p0001`, `p0005`–`p0007`, `p0009`–`p0011`, `p0013`, `p0021`, `p0031`, `p0047`, `p0073`, `p0104`, `p0133`, `p0134`, `p0159`, `p0161`, `p0175`, `p0201`, `p0247`, `p0262`, `p0286`, `p0287`) visually verified. Zero missing, duplicated, torn, clipped, or illegible leaves; exact `leaf = page + 12` continuity across all 274 body pages (pp. [1]–274).

## Decisions
- Excluded the trailing 8-page Digby, Long & Co. May 1893 publisher’s catalogue (`p0287`–`p0294`) from `--pages` (`5-286`, 282 leaves), keeping half-title (`p0005`), half-title verso list (`p0006`), title page (`p0007`), Contents (`p0009`–`p0011`), and full text (`p0013`–`p0286`).
- Front yellowback pictorial cover (`p0001`, full colour) cropped as `images/cover.jpg`. No narrative illustrations or standalone head/tailpieces inside the body; repeating 3-line decorative woodcut drop-cap initials on all 23 chapter openings and the drop-head title `LEGEND AND ROMANCE.` + small rule on `p0013` are omitted as ornaments, and the opening word(s) after each drop cap are kept in full capitals as printed (`“TO`, `THE`, `A FEW`, `“<i>EN AVANT!</i>”`, `IT`, `THE`, etc.).
- Parts I–III: `PART I.` appears in Contents only (not printed on `p0013`), while `# Part II.` (`p0161`) and `# Part III.` (`p0247`) compile directly as `part` divisions; `"parts": [{"before": "p0013", "title": "Part I"}]` supplies `Part I` cleanly (30 total divisions, 27 reading divisions).
- `keep_hyphens`: `["p0067", "p0128"]` (`rent-roll`, `high-spirited`); all other 19 cross-page hyphens are solid non-compounds. On `p0034`–`p0035`, the unhyphenated page-turn break `<i>de</i>` / `<i>liberately</i>` is joined via `<i>de-</i>` so reading editions render `<i>deliberately</i>` cleanly across the page break (noted in `notes_on_text`).
- 7 crop-verified unmistakable printer’s errors marked `[[corr printed|corrected]]`: `p0036` (`attentions.`→`attentions`), `p0102` (`in!’`→`in!”`), `p0188` (`meet ing`→`meeting`, dropped line-end hyphen), `p0216` (`Marie.”`→`Marie.`, stray closing quote on unquoted narration), `p0225` (`adventure.s`→`adventures.`), `p0254` (`.`→`.”`, missing closing quote on Bob’s letter), `p0275` (`th`→`the`).
- Printed period/authorial French and English spellings preserved untouched after crop verification: `p0044` `Guernesiase`, `p0063` `Ragôut`, `p0149` `relate to her her love episode` (grammatical), `p0151` `sighting`, `p0157` `’stonishing`, `p0175` `Claremont-Ferrand`, `p0176` `Hôtel Mont Dore`, `p0187` `dejeûner` and `de rigeur`, `p0194` Victorian single-closing-quote suppression after embedded `“L’ennemi c’est le prêtre!”`, `p0232` `Tuilleries`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1 Fetch, inspect, Drive cache, prep | 2026-12-08 | `book3` | 300 leaves (draft range `5-286`, 282 leaves) | 8/8 contact sheets + 23 full leaves + full pixel-extent scan clean; `cover.jpg` cropped & verified; 12 draft batches (`batch-01`..`batch-12`, batch size 25) prepared |
| 2 Draft & normalize | 2026-12-08 | Gemini Pro (`pro`) | 282 (`p0005`–`p0286`) | 282/282 direct Pro, 0 recitation blocks; `normalize.py` updated 169 files; 0 bad folios (verified `p0031` unnumbered in print), 0 `〓`, 0 leftover running heads, all 11 batch boundaries word-for-word continuous; 12 Flash verify batches prepared |
| 3 Second pass & blind judge | 2026-12-08 | Gemini Flash (`flash`) + Gemini Pro (`pro`) | 282 (`p0005`–`p0286`) | Flash `apply-verify`: 6 corrections applied, 0 skipped, 0 unapplied, 0 inline-markup edits, 0 length outliers; 1 unjudged `[[cont]]` (`p0044`) verified genuine on scan; blind Pro judge: 5 spots on 5 pp. → `{'verified': 4, 'draft': 1}` (all 5 confirmed on magnified crops: `p0063` `Ragôut`, `p0073` `“T<sc>he</sc> L<sc>egend.</sc>`, `p0091` `THE`, `p0266` `A1`, `p0286` `THE END.`) |
| 4 Worddiff, crops, structure & preflight | 2026-12-08 | `book3` | 282 (`p0005`–`p0286`) | `worddiff.py` (`--prefix p0` & `--min-net 3`) confirmed 0 dropped lines/words across 36,798 reading words (verified `p0027` DjVu line-order scramble); 23 magnified 2× scan crops + front matter/footnote/verse/letter/closing spot-reads; joined `p0034`–`p0035` `de`/`liberately`, marked 7 crop-verified `[[corr]]`, set `keep_hyphens: ["p0067", "p0128"]`, deduplicated Parts I–III (`30` divisions / `27` reading); `preflight.py --skip-epubcheck --skip-odt -v`: **0 to fix, 0 waived** |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-08 | `preflight PASS: legend-and-romance-le-mottee v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 1, contents 22, accents 4, rare-forms 2, serial-commas 1, lowercase-after-stop 2 — tools@1fedde43 2026-12-09` | Corpus sampled audits (`data/audits.json`) | First publication (104th published novel); HTML visually verified (`index.html`, `01.html`, `03.html`, `27.html`); `carousel.py add --kind cover`. |
