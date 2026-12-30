# George Barnwell: A Novel — T. S. Surr (1828)

IA: `georgebarnwellno00surr` (Boston Public Library; 402 scanned leaves, 396 access images; 2 volumes bound in one, Boston: N. H. Whitaker, 1828; first published 1798).
Eligibility: re-checked 2026-12-29: not in `books/`; complete 1828 English novel (Vol. I pp. 1–192 ending `END OF VOLUME FIRST.`, Vol. II pp. 1–192 ending `THE END.`); no free digital reading edition or post-1914 reset print edition (per `data/queue.json`).

## Status
Stage reached: Stage 4 complete, `preflight.py` `PASS` | Next step: `@verifier` pre-publication verification.

## Page map
- `p0000` color card (`Delete`/hidden in `_scandata.xml`, leaf 0)
- `p0001` front cover (plain dark cloth binding, no readable title)
- `p0002` inside front cover / library endpaper (`2579a.43`)
- `p0003` front flyleaf (manuscript signature)
- `p0004`–`p0006` blank flyleaves
- `p0007` Vol. I title page (`GEORGE BARNWELL. / A NOVEL. / BY T. S. SURR, / ... / VOL. I. / BOSTON: / N. H. WHITAKER. / 1828.`) — also used for `images/cover.jpg`
- `p0008` verso of Vol. I title page (blank except BPL `Estate of Joseph H. Center, July 14, 1903` stamp) → `[[page ?]]\n\n[[blank]]`
- `p0009` Advertisement (unnumbered, p. [iii])
- `p0010`–`p0012` Prefatory Dialogue (printed pp. 4–6; top of `p0010` concludes the Advertisement before the rule and `PREFATORY DIALOGUE.`)
- `p0013`–`p0196` Vol. I text, Chapter I (p. [7]) through p. 190
- `p0197`–`p0198` hidden `Delete` leaves in `_scandata.xml` (zoomed-out camera retakes of pp. 190–191)
- `p0199`–`p0200` Vol. I pp. 191–192 (ends `END OF VOLUME FIRST.`)
- `p0201` Vol. II title page (`VOL. II. / BOSTON: / N. H. WHITAKER. / 1828.`) — `reading: false`
- `p0202` blank verso of Vol. II title page → `[[page ?]]\n\n[[blank]]`
- `p0203`–`p0298` Vol. II text, Chapter I (p. [3]) through p. 98
- `p0299`–`p0300` hidden `Delete` leaves in `_scandata.xml` (zoomed-out camera retakes of pp. 98–99)
- `p0301`–`p0394` Vol. II pp. 99–192 (ends `THE END.`)
- `p0395` rear endpaper with upside-down BPL barcode (`NOV 11 1965`)
- `p0396`–`p0399` blank rear flyleaves
- `p0400` back cover
- `p0401` color card (hidden in `_scandata.xml`, leaf 401)

`source.hidden_leaves`: `[0, 197, 198, 299, 300, 401]` (strictly the 6 `addToAccessFormats="false"` leaves from `_scandata.xml`).
Google Drive cache subfolder: `george-barnwell-surr` (`1sVfv2AS2G_txP4v-KXM_kvCXxCs083da`, 12 parts, 93.2 MB).

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), 14 full-size sample leaves, and a PIL pixel-extent height scan across all 402 leaves checked 2026-12-29; problems: none (0 height outliers; both `Delete` pairs confirmed camera retakes; no missing or torn pages; no long `ſ` or printed catchwords; faint perforated BPL stamp on `p0007` remains readable).

## Decisions
- `images/cover.jpg`: Vol. I title page (`p0007`, full colour, 500×1000 px, 66 KB) because the front cloth cover (`p0001`) has no readable title.
- No woodcut illustrations or ornaments in this edition; only simple typographic rules.
- Printed signatures (`VOL. I. 1`, `VOL. II. 2`, etc.) and drop-head running titles (`GEORGE BARNWELL.`, including `p0203`) omitted.
- Multi-volume presentation: single digital volume with `parts` for Volume I (`p0013`) and Volume II (`p0203`); Vol. II title page (`p0201`) marked `reading: false`.
- `keep_hyphens: ["p0355"]` for `sister-in-law`.
- 13 printer's errors corrected with `[[corr]]` after scan-crop inspection: `p0009` (`deivated`→`deviated`, `originla`→`original`), `p0035` (`But.`→`But,`), `p0056` (`fecling`→`feeling`), `p0161` (`’ove`→`love`), `p0208` (`pepetually`→`perpetually`), `p0255` (added `.`), `p0287` (`convice`→`convince`), `p0296` (`ciemency`→`clemency`, `vou`→`you`), `p0335` (`²`→`’`), `p0355` (added `.`), `p0362` (added `.`).
- 2 words on Vol. II p. 146 (`p0348`) partially obscured by show-through/ink mark supplied from context: `[[supplied present]]`, `[[supplied as a]]`.
- `p0020` italic `<i>ridiculous!</i>` restored from scan; `p0212` `[[cont]]` confirmed unindented continuation of paragraph begun on `p0211`; `p0240`, `p0341`, `p0348` (`estates in Hertfordshire`), and `p0378` markup checked against scans.
- `worddiff.py` (`--prefix p0`) against `georgebarnwellno00surr_djvu.txt`: `djvu=98066 ours=94443 flagged=64`; all content flags checked (all body phrases verified present in `pages/`; flags caused by `_djvu.txt` OCR noise, running headers, and the two `Delete` retake pairs).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-29 | Gemini Pro | 382 printed (+2 `[[blank]]`) | 16 batches (`batch-01`–`16`), 0 recitation blocks, 216 files normalized |
| Verify | 2026-12-29 | Gemini Flash | 384 | 16 batches (`batch-01`–`16`), 37 corrections applied, 0 skipped, 0 length outliers (`words`: 8, `markup`: 19, `punctuation`: 10) |
| Judge | 2026-12-29 | Gemini Pro | 18 spots / 18 pages | `{'draft': 8, 'verified': 10}`, 12 items in `report.txt` inspected against scan |
| Spot-reads & fixes | 2026-12-30 | Main + crops | — | 13 `[[corr]]`, 2 `[[supplied]]`, `p0020` italic restored, `p0203` drop-head removed, `p0008`/`p0202` `[[page ?]]` added |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: george-barnwell-surr v1 — 0 to fix, 0 waived; to look at: hyphen-joins 10, folios 1, quote-balance 26, verse-joins 3, serial-commas 2, lowercase-after-stop 4 — tools@c262551cc 2026-12-30` | — | Ready for `@verifier` |
