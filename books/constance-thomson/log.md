# Constance: A Novel — Katherine Thomson (1833)

IA: `constancenovel01thom`, `constancenovel02thom`, `constancenovel03thom` (University of Illinois Urbana-Champaign; 1,100 prepared leaves across 3 volumes, 500 ppi).
Eligibility: re-checked 2026-12-04: complete 3-volume UIUC scans (`_jp2.zip` for all 3); original 1833 English novel (London: Richard Bentley, 3 vols.; Katherine Byerley Thomson, 1797–1862); not in PG, Standard Ebooks, Wikisource, Faded Page, OBP, or CWW; only 1833 Bentley edition and Forgotten Books POD replicas.

## Status
Stage reached: Published v1 | Next step: done

## Page map
- **Volume I (`p0000`–`p0367`, 368 leaves; 342 active):**
  - `p0000`–`p0006` platen, untitled marbled board, UIUC bookplate, blank flyleaves, IA stamp (omitted)
  - `p0007`–`p0008` Vol. I title page (`images/cover.jpg` source) & Ibotson and Palmer imprint verso
  - `p0009`–`p0010` Author’s `ADVERTISEMENT.` (pp. `[iii]`–`iv`; `kind: "preface"`)
  - `p0011`, `p0014`–`p0153`, `p0156`–`p0307`, `p0310`–`p0321`, `p0324`–`p0356` Body pp. `[1]`–`338`, Chapters I–XVI ending `END OF VOL. I.` + colophon
  - Omitted duplicate/blurry `Delete` retakes: `p0012`–`p0013` (pp. 2–3), `p0154`–`p0155` (pp. 142–143), `p0308`–`p0309` (pp. 294–295), `p0322`–`p0323` (pp. 304–305)
- **Volume II (`p1000`–`p1373`, 374 leaves; 350 active):**
  - `p1000`–`p1006` platen, marbled board, bookplate, flyleaves, IA target (omitted)
  - `p1007`–`p1008` Vol. II title page & imprint verso (`reading: false`)
  - `p1009`–`p1059`, `p1062`–`p1345`, `p1348`–`p1360` Body pp. `[1]`–`348`, Chapters I–VIII, VIII (duplicated in print), IX, XII (X–XI skipped in print; pagination continuous), ending `END OF VOLUME II.` + colophon
  - Omitted duplicate/blurry `Delete` retakes: `p1060`–`p1061` (pp. 52–53), `p1346`–`p1347` (pp. 336–337), plus `p1364`–`p1365` (hand-turning blank back flyleaf)
- **Volume III (`p2000`–`p2357`, 358 leaves; 336 active):**
  - `p2000`–`p2004` platen, marbled board, bookplate, flyleaves (omitted)
  - `p2005`–`p2008` Vol. III half-title, blank verso (IA stamp), title page, imprint verso (`reading: false`)
  - `p2009`–`p2039`, `p2042`–`p2255`, `p2258`–`p2309`, `p2312`–`p2344` Body pp. `[1]`–`330`, Chapters I–XV ending `THE END.` + colophon
  - `p2345`–`p2346` 2-page Richard Bentley publisher’s advertisements (`reading: false`)
  - Omitted duplicate/blurry `Delete` retakes: `p2040`–`p2041` (pp. 32–33), `p2256`–`p2257` (pp. 246–247), `p2310`–`p2311` (pp. 298–299)

Scan check: all 28 contact sheets and 100+ full-size leaves (including all 18 internal `Delete` leaves and neighbors) visually inspected 2026-12-04; problems: none.

## Decisions
- `images/cover.jpg` (`599 × 1000` px) cropped from Vol. I title page `p0007` (marbled library bindings have no cover title).
- Omit Vol. I/II/III drop-head `CONSTANCE.` above `# Chapter I.` on `p0011`, `p1009`, `p2009`.
- Preserve Vol. II printed chapter numbering (`CHAPTER VIII.` printed twice on `p1236` and `p1261`, followed by `CHAPTER IX.` and `CHAPTER XII.`, skipping X–XI) and explain in `notes_on_text`.
- Trailing Richard Bentley publisher’s ad leaves `p2345`–`p2346` (JSON-only) triggered an automated recitation filter during direct drafting and were drafted via `tools/ocr_fallback.py` (`0` skipped patches) plus independent Gemini Flash verification.
- Stage 4 magnified 5×–10× crops overturned blind judge on 4 spots (`p0268` `rest!”`, `p1188` broken-tailed comma `female, for,`, `p2292` 1-em dash `this—this—”`, `p2297` speck `extreme`), verified 61 `[[corr]]` marks total across all three volumes, confirmed `keep_hyphens: ["p0056", "p0279", "p1202"]`, and fixed title-page details on `p0007` & `p2007`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-04 | Gemini Pro | 1,026 direct + 2 `ocr_fallback.py` (`p2345`–`p2346`) | 2 trailing ad leaves fell back (`0` skipped patches); 1,026/1,026 novel pages drafted directly |
| Second pass | 2026-12-04 | Gemini Flash | 1,028 | 19 corrections applied, `0` skipped; `p2242` flush-left `[[cont]]` and `p1043` 4 restored bottom lines confirmed on scans |
| Blind judge | 2026-12-04 | Gemini Pro | 14 (14 spots) | 6 draft / 8 verified; Stage 4 5×–10× crops overturned 4 picks (`p0268`, `p1188`, `p2292`, `p2297`) |
| Stage 4 checks | 2026-12-04 | Gemini Pro + tools | 1,028 | `worddiff.py` 0 dropped lines across 186,192 words in all 3 vols.; 61 `[[corr]]` marks; 3 `keep_hyphens`; title pages, colophons, and footnote `p1070` spot-read |
| Blind audit | 2026-12-04 | Gemini Pro | 6 (`p0217`, `p1111`, `p1324`, `p2101`, `p2163`, `p2238`) | `30/30` (`100%`) planted-error recall; 2 spacing/kerning candidates (`p1111` `was made.`, `p1324` `confidence,`) confirmed clean on 5× crops; `0` real residual errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-04 | `preflight PASS: constance-thomson v1 — 0 to fix, 0 waived; to look at: hyphen-joins 12, folios 10, accents 1, rare-forms 7, serial-commas 4, catchwords 2 — tools@0b40c330 2026-12-04` | `30/30` (100%), 0 real errors | First publication (53rd published novel; `blog_2021` #41); 47 reading divisions (Title Page, Advertisement, 3 Volumes, 42 Chapters) |
