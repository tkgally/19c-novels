# A Bush Girl’s Romance: A Novel — Hume Nisbet (1895)

IA: `bushgirlsromance00nisb` (Fisher - University of Toronto; 330 leaves, 360 ppi, 2nd ed., London: F. V. White & Co., 1895).
Eligibility: re-checked 2026-12-03: original English novel by James Hume Nisbet (1849–1923), published 1894/1895; complete 360 ppi U of T Fisher scan with `_jp2.zip`; not in PG, PG Australia, Standard Ebooks, Wikisource, Faded Page, OBP, AustLit/SETIS, or Roy Glashan; Open Library and web search show only 1894–1895 F. V. White editions and British Library Historical Print Editions POD.

## Status
Stage reached: Published v1 (`books/bush-girls-romance-nisbet/`) | Next step: none.

## Page map
`p0000` colour card (`hidden_leaves: [0, 329]`) · `p0001` pictorial yellowback front cover (`images/cover.jpg`) · `p0002`–`p0004` commercial endpaper/flyleaf ads (excluded) · `p0005` title page `[i]` · `p0006` title verso `[ii]` (Kelly & Co. printer imprint) · `p0007` Dedication `[iii]` · `p0008`–`p0010` Preface `[iv]`–`vi` (dated 1894) · `p0011`–`p0012` Contents `[vii]`–`viii` · `p0013`–`p0324` body text pp. `1`–`312` (Ch. I–XXXII + `ENVOI.`, ending `THE END` on `p0324`) · `p0325`–`p0328` rear commercial endpaper/wrapper ads (excluded) · `p0329` colour card (`hidden_leaves`).
Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), 28 full-size leaves, full-colour `p0001`, full-res header/footer strips across all 312 body pages, and `scandata.xml` checked 2026-12-03; problems: none (0 missing, 0 duplicated, 0 `Delete` leaves; minor contemporary pencil notes ignored).

## Decisions
- Front cover `p0001` (pictorial yellowback in colour) has clearly readable title and author (`A BUSH GIRL’S ROMANCE. by Hume Nisbet.`), used for `images/cover.jpg`.
- Transcribe `p0005`–`p0324` (320 leaves); omit third-party commercial yellowback endpaper/wrapper ads (`p0002`–`p0004`, `p0325`–`p0328`).
- No illustrations or pictorial ornaments in book text; plain/swelled typographic rules not cropped.
- `keep_hyphens`: `p0102` (`half-turned`), `p0240` (`life-long`), `p0243` (`brandy-loving`), `p0244` (`heavy-jowled`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Scan check | 2026-12-03 | Gemini Pro | 330 leaves (9 sheets + 28 full + 312 strips) | 0 gaps, 0 deletes, 320 leaves to transcribe (`p0005`–`p0324`) |
| Draft | 2026-12-03 | Gemini Pro | 35 direct + 285 `ocr_fallback.py` | 0 skipped fallback patches across all 285 pages; normalized (`320/320`) |
| Verify | 2026-12-03 | Gemini Flash | 320 (`13` batches) | 18 corrections applied (`3` words, `8` markup, `7` punctuation), `0` skipped, `0` `[[cont]]` diffs |
| Judge | 2026-12-03 | Gemini Pro (blind) | 10 spots on 10 pp | `1` draft / `9` verified (`4` flagged in `report.txt`) |
| Spot checks & worddiff | 2026-12-03 | Gemini Pro | `worddiff.py` across 89,689 words + 35+ magnified crops | `0` dropped lines; overturned 2 judge picks (`p0260` `.`, `p0266` `,`) + 2 misreads (`p0028` `countenance`, `p0069` `fish,`); fixed `p0012` `T<sc>urro-side</sc>` and `p0307` `[[corr torgery|forgery]]`; `43` `[[corr]]` marks total (`quote-balance`: `0`) |
| Blind audit | 2026-12-03 | Gemini Pro (blind) | 6 random fallback pp (`p0013`, `p0025`, `p0071`, `p0086`, `p0317`, `p0322`) | `28/30` (`93%`) planted-error recall, `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-03 | `preflight PASS: bush-girls-romance-nisbet v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, accents 3, rare-forms 6, serial-commas 1, missing-stop 1, lowercase-after-stop 1 — tools@649ac4fe 2026-12-03` | `28/30` (`93%`), `0` real errors | First publication (33rd novel on site; first Australian novel) |
