# Marquis and Merchant — Mortimer Collins (1871)

IA: `marquismerchant01coll`, `marquismerchant02coll`, `marquismerchant03coll` (University of Illinois Urbana-Champaign; 342 + 330 + 348 = 1,020 prepared leaves; 500 ppi).
Eligibility: re-checked 2026-12-02: original English novel first published in 1871 (London: Hurst and Blackett, 3 vols., first ed.; Mortimer Collins, 1827–1876; note `blog_2021.json` misprints year as 1868, whereas all three UIUC title pages and the Jan. 1871 catalogue confirm 1871). Complete 500 ppi UIUC scans with `_jp2.zip` for all 3 volumes; zero missing body pages and zero internal `Delete` leaves (only Vol. III half-title recto skipped in scanning, omitted from reading editions anyway). Not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books Page; no post-1914 non-POD print edition (only Forgotten Books / BoD / Antigonos / Creative Media Partners POD scan replicas). Author died 1876 (>70 years ago).

## Status
Published as `books/marquis-and-merchant-collins` v1 on 2026-12-02.

## Page map
- **Volume I (`marquismerchant01coll`, `p0000`–`p0341`, 342 leaves; transcribe `p0005`–`p0331` = 327 leaves):**
  - `p0000` black (`Delete`) · `p0001` dark blind-stamped cover · `p0002`–`p0004` endpapers/library notes
  - `p0005` Half-title (`VOL. I.`) · `p0006` blank verso · `p0007` Title page · `p0008` colophon verso · `p0009` Dedication · `p0010` blank verso
  - `p0011`–`p0331` Chapters I–X (printed pp. `1`–`321`, `END OF THE FIRST VOLUME.` + colophon; `leaf = 10 + folio`)
  - `p0332`–`p0341` blank verso/flyleaves/cover/targets
- **Volume II (`marquismerchant02coll`, `p1000`–`p1329`, 330 leaves; transcribe `p1005`–`p1320` = 316 leaves):**
  - `p1000` black (`Delete`) · `p1001` dark cover · `p1002`–`p1004` endpapers
  - `p1005` Half-title (`VOL. II.`) · `p1006` blank verso · `p1007` Title page · `p1008` colophon verso
  - `p1009`–`p1320` Chapters I–X (printed pp. `1`–`312`, `END OF THE SECOND VOLUME.` + colophon; `leaf = 1008 + folio`; note `p1150` misprints folio `106` for actual p. `142`, text continuous)
  - `p1321`–`p1329` flyleaves/cover/targets
- **Volume III (`marquismerchant03coll`, `p2000`–`p2347`, 348 leaves; transcribe `p2005`–`p2321` = 317 leaves):**
  - `p2000` black (`Delete`) · `p2001` dark cover · `p2002`–`p2004` endpapers & blank verso of skipped Vol. III half-title recto
  - `p2005` Title page · `p2006` colophon verso
  - `p2007`–`p2321` Chapters I–XIV (printed pp. `1`–`315`, `THE END.`; `leaf = 2006 + folio`)
  - `p2322` blank verso · `p2323`–`p2338` 16-page Jan. 1871 Hurst and Blackett catalogue (excluded) · `p2339`–`p2347` endpapers/cover/targets

Total leaves transcribed: **960** (`p0005`–`p0331`, `p1005`–`p1320`, `p2005`–`p2321`, including 3 blank versos `p0006`, `p0010`, `p1006`; 957 non-blank pages).

Scan check: all 26 contact sheets (`sheet-01.jpg`–`sheet-26.jpg`) and 86 full-size leaves (all covers, all front matter, all 34 chapter openings, volume endings, and 18+ mid-volume/special pages) visually checked 2026-12-02; problems: none in body text (Vol. III half-title recto skipped in scanning; Vol. II p. 142 `p1150` misprints folio `106` with continuous text).

## Decisions
- Blind-stamped dark cloth cover (`p0001.jpg`) has near-zero contrast and omits the author’s name; used full-colour Volume I title page (`p0007.jpg`) as `images/cover.jpg` and home-page carousel tile (`283×450`).
- No illustrations or ornaments anywhere in the three volumes.
- Chapter openings use a 2-line drop initial followed by **full capitals** (not `<sc>…</sc>`) for the remainder of the opening word(s), e.g., `EDWARD MOWBRAY`. Omitted drop-head `MARQUIS AND MERCHANT.` above Ch. I of each volume (`p0011`, `p1009`, `p2007`), running heads, and bottom signatures (`B`, `B 2`, etc.).
- Uniform-height full capitals confirmed on magnified crops for all four printer imprints/colophons (`p0008`, `p1008`, `p1320`, `p2006`) as well as `p0331` and `p2321`, overturning blind judge’s small-cap picks on `p1008`, `p1320`, and `p2006`.
- Recitation fallback (`tools/ocr_fallback.py`, local Tesseract OCR + Gemini Pro JSONL corrections against scans) used on 415 of 960 leaves (`p0025–p0029`, `p0036–p0079`, `p0096–p0104`, `p0160`, `p0176`, `p0180`, `p0185`, `p0193`, `p0195`, `p0198`, `p0201`, `p0236–p0255`, `p0262`, `p0276`, `p0300`, `p0316`, `p0321–p0329`, `p1008`, `p1016`, `p1019–p1052`, `p1084`, `p1086`, `p1088`, `p1090–p1103`, `p1105–p1127`, `p1133–p1152`, `p1163–p1177`, `p1218`, `p1220`, `p1223`, `p1227`, `p1253–p1277`, `p2012–p2037`, `p2041–p2061`, `p2072`, `p2075–p2086`, `p2112–p2137`, `p2142–p2161`, `p2217–p2261`, `p2287–p2311`); 0 skipped patches after fixing 3 `.corr` mismatches (`p0050`, `p1142`, `p2076`).
- Special pages visually verified on scans and rendered HTML: polytonic Greek (`p1131`, `p2216`, `p2236`), displayed catenary equation (`p1266`), 2-column 17-move chess table (`p2128`), play-script dialogue (`p1228`–`p1229`, fixing `<i>I</i> should.` on `p1229`), calling card (`p2138`), and verse-stanza page breaks (`p1015`, `p1017`, `p1182`, `p1186`, `p1276` stripped of spurious `[[cont]]`; `p1062` kept `[[cont]]` as 6+2=8 stanza continuation).
- Restored `[[cont]]` erroneously removed by Flash on `p0074`, fixed `scarsely`→`scarcely` transcription error on `p1124` caught on scan inspection, supplied omitted page-break hyphen at foot of `p2215` (`disagree-` / `able`), and marked 31 unmistakable printer’s errors with `[[corr printed|corrected]]`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-02 | `gemini-pro` | 545 | 39 parallel batches with fast-bail on recitation |
| Draft (fallback) | 2026-12-02 | `tesseract` + `gemini-pro` | 415 | `ocr_fallback.py` in 17 parallel chunks; 3 skipped patches (`p0050`, `p1142`, `p2076`) fixed and re-applied (`0` skipped); normalized |
| Verify | 2026-12-02 | `gemini-flash` | 960 | 24 corrections applied (`8` words, `8` punctuation, `8` markup), `0` skipped; `2` `[[cont]]` changes (`p0074` removed, `p1276` added) both overturned on scan inspection |
| Blind Judge | 2026-12-02 | `gemini-pro` | 16 spots (16 pp) | `11` verified, `4` draft, `1` `neither`; magnified crops confirmed `p1200` (`:`) and `p1222` (`These`), overturned uniform-cap colophons `p1008`, `p1320`, `p2006` (plus `p0008`) |
| Worddiff & Stage 4 | 2026-12-02 | `worddiff.py` + `preflight.py` + crops | 960 | `worddiff.py` across 138,527 words: `0` dropped lines; fixed `p1124` `scarcely`, `p1229` `<i>I</i> should.`, 5 verse-stanza breaks, `p2215` dropped page-break hyphen, and 31 total `[[corr]]`; HTML preview inspected |
| Blind Audit | 2026-12-02 | `gemini-pro` | 6 pp (`p1027`, `p1083`, `p1106`, `p1168`, `p2100`, `p2134`; 4 fallback) | `28/30` (`93%`) planted recall (`capital 5/5`, `dropped word 5/6`, `letter 6/6`, `modernized 1/1`, `punctuation 6/6`, `real word 5/6`); `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-02 | `preflight PASS: marquis-and-merchant-collins v1 — 0 to fix, 0 waived; to look at: hyphen-joins 18, folios 4, quote-balance 2, verse-joins 1, accents 9, rare-forms 7, serial-commas 3 — tools@32432474 2026-12-02` | 6 pp (4 fallback), `28/30` (`93%`), `0` real errors | First publication (39 reading divisions; 26th published novel) |
