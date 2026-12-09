# The German Atalantis — Anonymous (1715)

IA: `bim_eighteenth-century_the-german-atalantis-be_lady_1715` (Internet Archive Eighteenth Century microfilm, 800 ppi; Harvard College Library copy, stamped `AUG 7. 1918`, manuscript `Gift of J. Pierpont Morgan`; 147 leaves).
Eligibility: re-checked 2026-12-09 under both *The German Atalantis* (1715) and its alternate reissue title *Hanover Tales* (July 1715; 2nd ed. 1721, E. Curll & A. Bettesworth):
- Rule 1: Complete, crisp 1-volume 800 ppi `_jp2.zip` scan on IA (147 leaves, continuous pagination `( 1 )`–`( 143 )`, zero missing, duplicated, clipped, or illegible leaves).
- Rule 2: Original English prose novel (*The History of Fradonia and Baritia*, ~23,200 words), London, 1715 (“Written by a Lady”; 1700–1913).
- Rule 3: No free digital reading edition elsewhere — checked Project Gutenberg (`site:gutenberg.org` + queue `pg_catalog.csv`), Standard Ebooks, English Wikisource API, Faded Page, A Celebration of Women Writers, Online Books Page, and quoted-phrase Google searches (`"Invited by the heat of the Season, and the sweetness of the Weather"`, `"fair Calista with her Friend Baritia"`, `"History of Fradonia and Baritia"`: 0 hits; only subscription ECCO/Gale records).
- Rule 4: Open Library and Google searches under both *The German Atalantis* and *Hanover Tales* (including Garland *Foundations of the Novel*, Routledge, Broadview, Chawton, Cambridge, Oxford, Valancourt) show no post-1914 trade or scholarly print edition (only 1715/1721 originals and modern scholarly citations such as Pat Rogers, *Edmund Curll at Work*).
- Rule 5: Published 1715 (< 1914).

## Status
Stage reached: Stage 1 complete (Fetch, Completeness Check, Drive Cache, Cover/Ornaments, Draft Prep) | Next step: Stage 2 drafting (6 Gemini Pro batches in `wip/german-atalantis-anon/draft/batches/`).

## Page map
- `p0000`: Title page (`THE / German ATALANTIS: / BEING, A / Secret HISTORY / OF / Many Surprizing INTRIGUES, / and ADVENTURES transacted / in several Foreign COURTS. / Written by a LADY / [Waller & Addison epigraphs] / LONDON: / Printed in the YEAR 1715. / (Price 1 s. 6 d. stich’d, 2 s. bound.)`)
- `p0001`: Blank verso of title page (Harvard College Library oval stamp `AUG 7. 1918`, manuscript `Gift of J. Pierpont Morgan`, call numbers `15496.47` and `299-17`; transcribed as `[[blank]]`)
- `p0002`–`p0003`: `Advertisement.` (2 unnumbered pages; `p0002` opens with 3-row decorative printer’s-flower headpiece `images/p0002-1.jpg` and factotum drop initial `T`; `p0003` closes with `Evil be to him that Evil thinks.`, horizontal rule, and catchword `THE`)
- `p0004`–`p0146`: Continuous body prose novel, printed pp. `( 1 )`–`( 143 )` (exact formula `printed_page = leaf_num - 3` for every leaf `p0004`–`p0146`, zero gaps, zero duplicates, zero hidden leaves):
  - `p0004` (p. 1): Opens with double rule, `THE / HISTORY / OF / Fradonia and Baritia.`, and 3-line drop initial `I` (`INvited by the heat of the Season…`)
  - `p0008` (p. 5): Mid-page subheading `The Story of BARITIA.` with 2-line drop initial `I`
  - `p0079` (p. 76): Top-of-page subheading `The History of FRADONIA.` with 2-line drop initial `T` (`THO’`)
  - Embedded verse on `p0010` (p. 7), `p0012` (p. 9), `p0066` (p. 63); embedded letters (`Baritia, to Fradonia.` on `p0050`, `p0059`, `p0105`, `p0142`; `Fradonia, to Baritia.` on `p0051`, `p0105`; `For the most Charming of his Sex.` / `Morinania.` on `p0088`–`p0089`)
  - `p0146` (p. 143): Closes cleanly with horizontal rule and `FINIS.`

Scan check: all 4 contact sheets (`sheet-01.jpg`–`sheet-04.jpg`, 147 leaves) and 19 full-size leaves (`p0000`, `p0001`, `p0002`, `p0003`, `p0004`, `p0008`, `p0010`, `p0011`, `p0016`, `p0025`, `p0026`, `p0050`, `p0066`, `p0079`, `p0101`, `p0104`, `p0128`, `p0145`, `p0146`) visually inspected 2026-12-09, plus a pure-Pillow paper-interior pixel-extent / text-height scan across all 147 leaves (body `text_h` range 0.757–0.997, `text_w` 0.745–0.845; the only two slightly higher-ending body pages, `p0011` and `p0104`, were visually confirmed complete before verse/letter breaks). Problems: none (zero missing, duplicated, torn, clipped, or illegible leaves; occasional minor show-through and light staining on `p0145`–`p0146`, every word crisp and legible).

## Decisions
- Drive cache: 147 working leaves (+ `leaves.json`) packed into 5 zip parts (33.7 MB) and uploaded to Google Drive subfolder `german-atalantis-anon` (`13q2__xftbRKq3qH8uYYYJGkbXFcNRll2`); all `drive_id`s recorded in `wip/german-atalantis-anon/source.json`.
- Images cropped from `--full` colour leaves and visually verified (`within_limits: None`):
  - `images/cover.jpg` (510×1000 px, title page `p0000`, no outer binding in microfilm scan)
  - `images/p0002-1.jpg` (600×201 px, greyscale 3-row printer’s-flower headpiece above `Advertisement.` on `p0002`)
- Transcription leaf range: `p0000-p0146` (all 147 leaves; 6 draft batches at `--batch-size 25` in `wip/german-atalantis-anon/draft/batches/`).
- Special features noted for Stages 2–4:
  - Long `ſ` throughout (`ſ` → `s`, watch `f↔s` confusion in Stage 4 sweep), plus `ct`/`st`/`sh`/`si`/`ss`/`fi`/`fl` ligatures.
  - Bottom-right catchwords on every page and bottom-center printer’s signatures (`A`, `B 3`, `B 4`, `F 3`, `G 3`, etc.) — omit all catchwords and signatures.
  - No running heads; centered parenthesized folios `( 1 )`–`( 143 )` at top of body pages.
  - Period 1715 spellings (`stich’d`, `sollicitous`, `publick`, `thro’`, `intire`, `chuse`, `busie`, `perswaded`, `Melancholly`, `tiresom`, `Bason`, `surprize`, `Extasie`, `Musick`, `Erronious`, `Imbark`) must be preserved as printed.
  - Apparent 1715 printer’s errors already noticed during scan check (for Stage 4 crop verification): `jenoy` for `enjoy` (`p0079`), `cold` for `could` (`p0104`), `avoidabe` for `avoidable` (`p0145`).
  - Stage 4 division review: `book.json` currently opens body at `p0004` (`The History of Fradonia and Baritia`); check whether `The History of FRADONIA.` at top of `p0079` should be a separate chapter division or `## ` subheading alongside mid-page `The Story of BARITIA.` on `p0008`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-09 | — | 147 fetched / 147 queued | Eligibility re-checked (incl. *Hanover Tales*), 4 sheets + 19 full leaves + 147-leaf pixel scan clean; Drive cached (5 parts); 2 crops verified; 6 draft batches prepared |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
