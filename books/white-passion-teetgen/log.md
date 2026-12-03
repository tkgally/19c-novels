# A White Passion — Ada B. Teetgen (1912)

IA: `whitepassion00teet` (Fisher - University of Toronto; 356 leaves, 500 ppi, Toronto: Bell & Cockburn, 1912; printed by Wells Gardner, Darton & Co. Ltd., London).
Eligibility: re-checked 2026-12-03: original English-language Canadian prairie novel by Ada Bessie Teetgen, published Dec. 1912; complete 500 ppi U of T Fisher scan with `_jp2.zip`; not in PG, Standard Ebooks, Wikisource, Faded Page, OBP, or CWW; Open Library and web search show only 1912 Bell & Cockburn, 1997 CIHM microfiche, and modern POD scan reprints.

## Status
Stage reached: Published v1 (`books/white-passion-teetgen/`) | Next step: none.

## Page map
`p0000` colour card (`hidden_leaves: [0, 355]`) · `p0001` red cloth front cover blocked in gold (`images/cover.jpg`) · `p0002` U of T bookplate · `p0003`–`p0004` inscribed flyleaf (excluded) · `p0005`–`p0006` half-title + blank verso · `p0007`–`p0008` title page + blank verso · `p0009`–`p0010` Dedication (`'FINLAY' ALBERTA. Dec. 1912`) + blank verso · `p0011`–`p0012` Contents · `p0013`–`p0014` Epigraph poem (G. J. Lively) + blank verso · `p0015`–`p0020` Preface (`TO THE READER—CANADIAN AND ENGLISH`, pp. `11` [sic]–`xv`) + blank verso · `p0021`–`p0349` body text pp. `1`–`329` (Ch. I–XVII, ending `THE END` + Wells Gardner imprint on `p0349`) · `p0350`–`p0354` blank endpapers & back cover · `p0355` colour card (`hidden_leaves`).
Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), 45 full-size leaves, and `scandata.xml` checked 2026-12-03; problems: none (0 missing, 0 duplicated, 0 `Delete` leaves; minor pencil underline on `p0117` ignored).

## Decisions
- Front cover `p0001` (oxblood-red cloth with crisp gold title/author) used for `images/cover.jpg`.
- Transcribe `p0005`–`p0349` (345 leaves, incl. 5 internal blank versos).
- No illustrations or pictorial ornaments in book text.
- `keep_hyphens`: `p0120` (`half-a-mile`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Scan check | 2026-12-03 | Gemini Pro | 356 leaves (9 sheets + 45 full) | 0 gaps, 0 deletes, 345 leaves to transcribe (`p0005`–`p0349`) |
| Draft | 2026-12-03 | Gemini Pro | 341 direct + 4 `ocr_fallback.py` (`p0076`–`p0079`) | 0 skipped fallback patches; normalized clean (`345/345`) |
| Verify | 2026-12-03 | Gemini Flash | 345 (`14` batches) | 7 corrections applied (`3` punctuation, `4` markup), `0` skipped; `p0110` roman `milieu` & `p0268`/`p0269` paragraph breaks confirmed on scans; `p0063` `[[cont]]` restored after verifying flush-left scan |
| Judge | 2026-12-03 | Gemini Pro (blind) | 3 spots on 3 pp (`p0033`, `p0035`, `p0145`) | `3` draft / `0` verified (all 3 confirmed original-print quote errors marked `[[corr]]` in Stage 4) |
| Spot checks & worddiff | 2026-12-03 | Gemini Pro | `worddiff.py` across 79,948 words + 45+ magnified crops | `0` dropped lines; fixed `p0187` `Major Benoît`; HTML TOC check caught running head `# Contents` on `p0012` (removed); `39` `[[corr]]` marks total (`missing-stop`: `0`, `quote-balance`: `0`) |
| Blind audit | 2026-12-03 | Gemini Pro (blind) | 7 pp (`p0070`, `p0077` [fallback], `p0187`, `p0196`, `p0198`, `p0200`, `p0230`) | `35/35` (`100%`) planted-error recall, `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-03 | `preflight PASS: white-passion-teetgen v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, folios 1, verse-joins 1, accents 2, rare-forms 12, serial-commas 1, lowercase-after-stop 1, catchwords 1 — tools@0389aa47 2026-12-03` | `35/35` (`100%`), `0` real errors | First publication (34th novel on site; first Canadian novel) |
