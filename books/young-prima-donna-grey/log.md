# The Young Prima Donna: A Romance of the Opera — Elizabeth Caroline Grey (1840)

IA: `youngprimadonnar00grey` (The Library of Congress; 420 leaves, 300 ppi, `scribe10.capitolhill.archive.org`, LCCN 42043613).
Eligibility: re-checked 2026-12-26: original English novel (1840 Philadelphia Lea & Blanchard edition, 2 vols. bound in 1; first published London: Bentley, 1840). No free reading edition found on Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, or web search; only POD scan replicas (e.g. Forgotten Books). Elizabeth Caroline Grey (1798–1869) died >70 years ago.

## Status
Stage reached: Stage 1 (scan acquisition, completeness check, Drive cache, cover crop, draft batches prepared) | Next step: Stage 2 (Pro drafting)

## Page map
- `p0000`: colour card (hidden)
- `p0001`: front cover (plain dark buckram, no title)
- `p0002`–`p0005`: blank endpapers
- `p0006`: Library of Congress call number / stamp
- `p0007`: Volume I title page (unnumbered recto; used for `images/cover.jpg`)
- `p0008`: blank verso
- `p0009`–`p0210`: Volume I, printed pp. 3–204 (202 leaves; ends `END OF VOL. I.`)
- `p0211`–`p0412`: Volume II, printed pp. 3–204 (202 leaves; no Volume II title page bound in this copy; ends `END.`)
- `p0413`–`p0417`: blank endpapers
- `p0418`: back cover / LC barcode
- `p0419`: colour card (hidden)

Draft `--pages` range: `p0007,p0009-p0412` (405 leaves total).

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), full-size sample (13 leaves: `p0001`, `p0007`, `p0009`, `p0050`, `p0095`, `p0160`, `p0204`, `p0210`, `p0211`, `p0300`, `p0356`, `p0408`, `p0412`), `_scandata.xml` continuity check, and PIL pixel-extent height scan across all 420 leaves checked 2026-12-26; problems: none (no missing, duplicated, clipped, or torn leaves). Volume II has no title page bound in this copy; `p0007` and chapter openings `p0009`, `p0211` bear a faint oval library stamp (`SUP. COUNCIL A. A. S. R. SO. JURISDICTION`); `p0007` has a small handwritten pencil note (`Elizabeth Caroline`) under `OPERA.`. Minor compositor misprints observed during spot-check (e.g. `p0211` `evey`; `p0412` `stongly`, `brough`, `Fitz-Enerst`). `p0412` has `705` stamped/printed at lower left near the epitaph verse.

## Decisions
- `images/cover.jpg` cropped from full-colour `p0007` (Volume I title page) because the front cover (`p0001`) is plain unlettered cloth.
- Single IA item containing both volumes bound together; `parts` groups `p0009` as Volume I and `p0211` as Volume II.
- No full-page illustrations or frontispiece present; only small inline typographic chapter-end flourish rules.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch & prep | 2026-12-26 | main | 420 leaves | `ia.py fetch`, `prep_pages.py`, `contact_sheets.py` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

## Published

- 2026-12-26: v1 published (`preflight PASS: young-prima-donna-grey v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, joins 1, folios 1, quote-balance 10, verse-joins 1, accents 9, rare-forms 1, serial-commas 3, missing-stop 3 — tools@10eb06501 2026-12-26`). Added to carousel (`site/carousel/young-prima-donna-grey.jpg`, title page).
