# An Immortal Soul — W. H. Mallock (1908)

IA: `cu31924013433614` (Cornell University Library; 488 leaves).
Eligibility: checked 2026-12-31 (in `data/queue.json`): English novel by W. H. Mallock (New York and London: Harper & Brothers, 1908). Complete Cornell University Library scan on IA (`cu31924013433614`: 488 leaves, `_jp2.zip` 220.7 MB, `_scandata.xml` and `_djvu.txt` present; ends “THE END” on printed p. 474). No free digital reading edition and no real post-1914 print edition. Pre-1914 satisfies public domain (William Hurrell Mallock, 1849–1923).

Duplicate check (2026-12-31):
`check_duplicate PASS (cu31924013433614): 0 matches >= 10.0% across 406 published novels (highest: on-the-border-gilmore: 0.01% (9/90003 shared 8-word sequences))`

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: Coordinator review & publish (`publish.py`)

## Page map
- `p0000` front cover (used for `images/cover.jpg`)
- `p0001` Cornell University Library bookplate (skip)
- `p0002` front flyleaf with handwritten inscription (skip)
- `p0003` Cornell/IA digitization notice (skip)
- `p0004–p0005` blank leaves (skip)
- `p0006` title page (`AN IMMORTAL SOUL / A Novel / BY / W. H. MALLOCK … / HARPER & BROTHERS PUBLISHERS / NEW YORK AND LONDON / MCMVIII`)
- `p0007` copyright page (`Copyright, 1908, by Harper & Brothers. / All rights reserved. / Published October, 1908.`)
- `p0008` half-title (`AN IMMORTAL SOUL`)
- `p0009` blank verso (`[[blank]]`)
- `p0010` part title (`BOOK I`)
- `p0011` blank verso (`[[blank]]`)
- `p0012–p0095` Book I, Chapters I–VII (printed pp. 3–86; `leaf = printed + 9`)
- `p0096` part title (`BOOK II`, printed p. [87])
- `p0097` blank verso (`[[blank]]`, printed p. [88])
- `p0098–p0244` Book II, Chapters I–XIII (printed pp. 89–235)
- `p0245` blank verso (`[[blank]]`, printed p. [236])
- `p0246` part title (`BOOK III`, printed p. [237])
- `p0247` blank verso (`[[blank]]`, printed p. [238])
- `p0248–p0354` Book III, Chapters I–X (printed pp. 239–345)
- `p0355` blank verso (`[[blank]]`, printed p. [346])
- `p0356` part title (`BOOK IV`, printed p. [347])
- `p0357` blank verso (`[[blank]]`, printed p. [348])
- `p0358–p0483` Book IV, Chapters I–XII (printed pp. 349–474; `THE END` on `p0483`)
- `p0484–p0485` blank rear flyleaves (skip)
- `p0486` rear library slip / barcode (skip)
- `p0487` back cover (skip)

Hidden leaves in `_scandata.xml` (`addToAccessFormats="false"`): none (`[]`).
Scan check: all 13 contact sheets (`sheet-01.jpg`–`sheet-13.jpg`) and full-size sample leaves (`p0000`, `p0004`, `p0005`, `p0006`, `p0007`, `p0008`, `p0009`, `p0010`, `p0011`, `p0012`, `p0090`, `p0096`, `p0098`, `p0246`, `p0248`, `p0358`, `p0483`, `p0484`) checked 2026-12-31. All 488 leaves are height 1800 px (width 1171 or 1174 px). Pagination is continuous from `p0012` (p. 3) to `p0483` (p. 474), with no missing, duplicated, torn, clipped, or obscured pages. No illustrations or plates beyond the front cover emblem and the small Harper & Brothers publisher device on the title page.

## Decisions
- `images/cover.jpg`: extracted from full-colour front cover `p0000` (very crisp, readable title and author).
- `source.hidden_leaves`: `[]` (strictly matching `_scandata.xml`).
- Internal blank versos (`p0009`, `p0011`, `p0097`, `p0245`, `p0247`, `p0355`, `p0357`) kept in leaf range as `[[blank]]`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-31 | Pro + ocr_fallback (Tesseract + Pro JSONL) | 478 (`p0006–p0483`) | 438 pages via `ocr_fallback.py` due to recitation filter (`p0031–p0483`) |
| Verify + Judge | 2026-12-31 | Flash + blind Pro judge | 478 (`p0006–p0483`) | 60 Flash corrections, 28/28 judge spots |
| Stage 4 | 2026-12-31 | Pro (direct scan review) | 478 | `worddiff`: 0 dropped lines (`djvu=159610 ours=156201 flagged=2`, only bookplate & barcode); cropped `p0006-1.jpg`; 25 page edits (13 `[[corr]]`, 5 blank headers, 3 `[[cont]]` removals, drop-head removal, 3 ink specks); `book.json` finalized |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-31 | `preflight PASS: an-immortal-soul-mallock v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, quote-balance 2, verse-joins 1, accents 1, misprints 1, rare-forms 3, serial-commas 1, missing-stop 12, catchwords 2 — tools@000af744d 2026-12-31` | — | `epubcheck` 0/0/0; LibreOffice ODT OK |
