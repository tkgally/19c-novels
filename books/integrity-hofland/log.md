# Integrity: A Tale — Barbara Hofland (1828)

IA: `integritytale00hofl` (The Library of Congress; 228 leaves, 300 ppi).
Eligibility: re-checked 2026-12-19 (from `data/queue.json`): original English domestic novel by Mrs. Barbara Hofland (1770–1844; first published London 1823), here in the 1828 Philadelphia edition (Thomas T. Ash, No. 139, Chesnut-street). Complete 300 ppi Library of Congress scan (`_jp2.zip`, `_scandata.xml`, `_djvu.txt`). No free digital reading edition elsewhere; no post-1914 print edition; author died >70 years ago.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, `0 to fix`, HTML verified) | Next step: Publish (`tools/publish.py integrity-hofland`, `carousel.py add integrity-hofland --kind title`).

## Page map
- `p0000` colour card (`access=false`, hidden)
- `p0001` front board (plain dark library binding with LC slip "FT MEADE / GenColl", untitled)
- `p0002` front paste-down (Library of Congress bookplate)
- `p0003`–`p0004` front free endpaper (blank)
- `p0005` half-title (`INTEGRITY.`)
- `p0006`–`p0007` blank (`[[blank]]` page files added)
- `p0008` engraved frontispiece (`INTEGRITY.` / "With a hand nearly illegible from trepidation, she wrote a letter enclosing them to the widow. Page 95 130.")
- `p0009` title page (`INTEGRITY, A TALE. BY MRS. HOFLAND. ... PHILADELPHIA: PUBLISHED BY THOMAS T. ASH; No. 139, Chesnut-street. 1828.`) — also used for `images/cover.jpg`
- `p0010` title verso (handwritten LC call number `PZ6 .H676 In` and transfer note `Oct. 23, 1945`, no printed text; `[[blank]]` page file added)
- `p0011` Chapter I (unnumbered p. [1]; drop-head title `INTEGRITY.` omitted)
- `p0012`–`p0222` text, printed pp. 2–212 (`p0159` misprinted `148` for `149`; `p0184` misprinted `176` for `174`, `p0185` is `175`; ends `THE END.` on `p0222` / p. 212)
  - Chapter openings: Ch I `p0011` ([1]), Ch II `p0017` (7), Ch III `p0034` (24), Ch IV `p0043` (33), Ch V `p0058` (48), Ch VI `p0069` (59), Ch VII `p0093` (83), Ch VIII `p0121` (111), Ch IX `p0139` (129), Ch X `p0154` (144), Ch XI `p0184` (174 [misprinted 176]), Ch XII `p0204` (194)
- `p0223`–`p0225` blank rear endpapers / paste-down
- `p0226` rear board (LC barcode `00021271457`)
- `p0227` colour card (`access=false`, hidden)

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`), 18 full-size leaves (`p0005`, `p0008`–`p0011`, `p0034`, `p0069`, `p0105`, `p0129`–`p0130`, `p0138`, `p0154`, `p0183`–`p0185`, `p0204`, `p0215`, `p0222`), `_scandata.xml`, and a PIL pixel-extent height scan across all 212 body leaves (`p0011`–`p0222`) checked 2026-12-20; problems: none (0 missing, duplicated, torn, clipped, or unreadable pages; only short leaves are normal chapter ends `p0138` and `p0183`; printer misnumbered p. 149 as `148` on `p0159` and p. 174 as `176` on `p0184`).

## Decisions
- Cover image: front cover (`p0001`) is an untitled library binding, so `images/cover.jpg` (554×1000) is cropped from the `--full` colour leaf of the title page (`p0009`). Carousel kind: `title`.
- Frontispiece: `p0008` extracted as `images/p0008-1.jpg` (714×1000, `--gray`) from `--full` colour leaf; wired as `"frontispiece": "p0008-1"` in `book.json`.
- Drive cache: 7 parts (50.4 MB) uploaded to `19C Novels/integrity-hofland` (`1CLV2JOWMS49p-nzKGFVjLWoWUeGQ6g2l`).
- `keep_hyphens`: `["p0193"]` (`two-thirds`).
- `[[corr]]` editorial corrections (19 total, every one confirmed on zoomed scan crops): `p0019` `sweetnes|sweetness`, `p0022` `who.|who,`, `p0032` `elicted|elicited`, `p0095` `hundred.|hundred,`, `p0104` `and.|and,`, `p0140` `entranc.e|entrance.`, `p0145` `housc|house`, `p0166` `playing|playing.` & `it|in`, `p0178` `same|came` & `positvely|positively`, `p0199` `prescrihed|prescribed`, `p0208` `nol|not`, `contrarie|contraire`, `iike|like` & `téll|tell`, `p0217` `childern|children`, `p0220` `Frederie|Frederic`, `p0222` `Westminister|Westminster`.
- Intentional dialect/archaic spellings kept unmarked: `p0013` `appaling`, `p0110` Jonas Tims's Yorkshire dialect letter (`theer`, `fouls`, `becase`, `humbel`, `offens`, etc.), `p0120` `MSS. with`, and source quote-balance quirks (`p0065`, `p0088`, `p0163`, `p0189`, `p0222`).
- Split-en-dash pairs on `p0023` (×2), `p0024`, and `p0208` normalized to single `—`; hallucinated `’”` on `p0213`, `p0217`, `p0221` fixed to `”` after zoomed crop inspection; mid-page `[[cont]]` after `</verse>` on `p0074` removed; drop-head `INTEGRITY.` on `p0011` removed.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-20 | Gemini Pro | 215/215 | 0 recitation blocks; `check-draft` 215/215 complete; `normalize.py` changed 163 files; 9 verify batches prepared |
| Verify | 2026-12-20 | Gemini Flash | 215/215 | `apply-verify` 215/215 written, 18 corrections applied, 0 skipped; 0 normalized; `review.py`: 16 spots on 13 pages, 0 unapplied, 0 inline-markup changes, 1 `[[cont]]` removed on `p0100` (verified indented on scan) |
| Judge | 2026-12-20 | Gemini Pro (blind) | 13 pages (16 spots) | `draft: 9, verified: 7`; all 13 `report.txt` items + all preflight observe items verified on zoomed crops; 19 genuine printer's errors marked `[[corr]]`; `worddiff.py`: 0 dropped lines/words across entire novel (5 flagged items are cover/frontispiece/barcode OCR noise) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-20 | `preflight PASS: integrity-hofland v1 — 0 to fix, 0 waived; to look at: hyphen-joins 10, folios 2, quote-balance 14, rare-forms 6, serial-commas 2, lowercase-after-stop 1 — tools@29789e517 2026-12-20` | — | 218 page files (215 transcribed + 3 `[[blank]]`), 53,076 reading words, 19 `[[corr]]` |
