# Anna Clayton; or, The Mother’s Trial — Mrs. H. J. Moore (1856)

IA: `annaclaytonormot00unse` (University of Illinois Urbana-Champaign; 374 leaves).
Eligibility: checked 2026-12-06 (recorded in `data/queue.json`): complete single-volume 300 ppi UIUC scan (`_jp2.zip`), original English novel (1856 fourth edition, copyright 1855), no free digital reading edition elsewhere, no post-1914 print edition (only 1855–1859 editions and POD scan reprints), published before 1914.

## Status
Stage reached: Stage 4 complete (`preflight.py` PASS, `worddiff.py` 0 dropped lines, HTML verified) | Next step: `@coordinator` to publish (`publish.py anna-clayton-moore`, `carousel.py add anna-clayton-moore --kind title`).

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (plain cloth, no readable title)
- `p0002`–`p0006`: library bookplate, due-date slip, blank flyleaves/endpapers (pencil attribution on `p0004`)
- `p0007`: title page (*ANNA CLAYTON; OR, THE MOTHER’S TRIAL. A Tale of Real Life.* Fourth Edition. Boston: L. P. Crown & Co.; Philadelphia: J. W. Bradley, 1856) — used for `images/cover.jpg`
- `p0008`: copyright verso (1855, L. P. Crown & Co.; stereotyped by Hobart & Robbins, Boston)
- `p0009`: Preface to Second Edition (dated Boston, May 7, 1855)
- `p0010`: blank verso
- `p0011`–`p0356`: novel text, Chapters I–XXXIV, pp. [5]–350 (printed page numbers continuous 6–350 on `p0012`–`p0356`; zero missing, duplicated, clipped, or torn leaves)
- `p0357`–`p0358`: Opinions of the Press for *Anna Clayton* (pp. [351]–352)
- `p0359`–`p0366`: publisher’s advertisements (*Books Published by L. P. Crown & Co.*, 8 unnumbered bordered pages)
- `p0367`–`p0371`: blank endpapers/flyleaves
- `p0372`: back cover (library barcode)
- `p0373`: colour card (`hidden_leaves`)

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`), 14 full-size leaves (`p0007`, `p0008`, `p0009`, `p0011`, `p0048`, `p0091`, `p0139`, `p0178`, `p0229`, `p0283`, `p0326`, `p0356`, `p0357`, `p0359`), and a full-volume pixel-extent height check (body median 1007×1800, 0 dimension outliers, 0 short/torn pages) completed 2026-12-07; problems: none.

## Decisions
- Cover image (`images/cover.jpg`, 560×1000) cropped from full-colour title page `p0007` because the cloth front cover (`p0001`) has no readable title (`carousel.py add --kind title`).
- No illustrations, frontispiece, or decorative ornaments in the volume.
- `p0357`–`p0358` (Opinions of the Press) and `p0359`–`p0366` (L. P. Crown & Co. publisher’s advertisements) marked `kind: "advertisements"` (preserved in JSON, omitted from reading editions).
- `keep_hyphens: ["p0197"]` (`twenty-four`).
- 7 scan-crop verified `[[corr]]` printer’s errors marked: `p0059` (`‘`→`“`), `p0170` (`’`→`”`), `p0173` (`?`→`?”`), `p0223` (`‘`→`“`), `p0230` (`‘`→`“`), `p0253` (`.`→`,` and `.`→`.”`).
- Reverted 4 erroneous unjudged Flash edits confirmed against scans (`p0138` and `p0235` `[[cont]]` restored; `p0050` `<i>engaged</i>` restored; `p0310` roman `that` restored), plus 1 judge medium-confidence comma (`p0152` `I mean,`) and 1 `rare-forms` transcription typo (`p0104` `scareely`→`scarcely`). Dialect spellings (`shiverin’`, `defind`, `inter`, `caracter`, etc.) verified on scans and kept unmarked.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-07 | Gemini Pro (`gemini-4-neon-medium`) | 360 (`p0007`–`p0366`) | 15 batches; 360 direct Pro, 0 recitation blocks; 156 files normalized |
| Verify | 2026-12-07 | Gemini Flash | 360 (`p0007`–`p0366`) | 15 batches; 20 corrections applied (4 words, 11 punctuation, 5 markup), 0 skipped |
| Judge | 2026-12-07 | Gemini Pro (`gemini-4-neon-medium`, blind) | 15 spots on 15 pages | `verified`: 12, `draft`: 3; all 4 `report.txt` items + 5 unjudged Flash edits checked on scans |
| Worddiff | 2026-12-07 | `tools/worddiff.py` | 360 (`p0`) | `djvu=94773 ours=93371 flagged=2` (both = UIUC circulation slip on `p0003`); 0 dropped lines |
| Preflight & HTML | 2026-12-07 | `tools/preflight.py`, `build_site.py` | 360 (36 reading divs, 87,927 words) | `PASS`; EPUBCheck 0/0/0; ODT ok; HTML (`index.html`, `01.html`, `02.html`, `03.html`, `36.html`) visually checked |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-07 | `preflight PASS: anna-clayton-moore v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, accents 1, rare-forms 11, serial-commas 3, missing-stop 1 — tools@6ea3bcae 2026-12-07` | — | Ready to publish. |
