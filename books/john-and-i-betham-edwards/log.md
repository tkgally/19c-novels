# John and I — Matilda Betham-Edwards (1862)

IA: `johni01beth`, `johni02beth`, `johni03beth` (University of Illinois Urbana-Champaign; 328 + 340 + 356 = 1,024 prepared leaves; 975 leaves in transcription range incl. 1 blank verso `p0006`).
Eligibility: re-checked 2026-12-01 — original 1862 English novel published anonymously in three volumes (London: Hurst and Blackett; by Matilda Betham-Edwards, 1836–1919). Complete 500 ppi UIUC scans with `_jp2.zip` for all 3 volumes; not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Celebration of Women Writers, VWWP, or Online Books Page (HathiTrust page images only); Open Library and web search show only 1862/1876 editions and Kessinger POD scan replicas.

## Status
Stage reached: Published v1 (2026-12-01) | Next step: —

## Page map
- **Volume I (`johni01beth`, `p0000`–`p0327`, 328 leaves, 500 ppi):**
  - `p0000` scanner frame · `p0001` blind-stamped cloth cover (untitled) · `p0002` UIUC bookplate · `p0003`–`p0004` blank front endpaper
  - `p0005`–`p0006` half-title (`JOHN AND I.`) + blank verso
  - `p0007`–`p0008` title page (`VOL. I.`, 4-line epigraph, Hurst and Blackett, 1862) + R. Born printer verso
  - `p0009`–`p0318` body pp. `[1]`–`310` (Ch. I–XIV, ends `END OF VOL. I.` + R. Born colophon; footnotes on `p0026` and `p0048`)
  - `p0319`–`p0327` blank rear endpapers, barcode back cover, color targets, end frames (no ads)
- **Volume II (`johni02beth`, `p1000`–`p1339`, 340 leaves, 500 ppi):**
  - `p1000`–`p1004` scanner frame, untitled blind-stamped cover, UIUC bookplate, blank front endpaper (no half-title)
  - `p1005`–`p1006` Vol. II title page (`VOL. II.`) + R. Born printer verso
  - `p1007`–`p1330` body pp. `[1]`–`324` (Ch. I–XVI, ends `END OF VOL. II.` + R. Born colophon)
  - `p1331`–`p1339` blank rear leaves, barcode back cover, color targets, reference frames (no ads)
- **Volume III (`johni03beth`, `p2000`–`p2355`, 356 leaves, 500 ppi):**
  - `p2000`–`p2004` scanner frame, untitled blind-stamped cover, UIUC bookplate, blank front endpaper (no half-title)
  - `p2005`–`p2006` Vol. III title page (`VOL. III.`) + R. Born printer verso
  - `p2007`–`p2339` body pp. `[1]`–`333` (Ch. I–XX with printed duplicate `CHAPTER VI.` on `p2098` and `p2108`, plus `CONCLUSION.`, ends `THE END.` + R. Born colophon)
  - `p2340` blank verso · `p2341`–`p2346` 6-page Hurst & Blackett Standard Library / Lodge’s Peerage advertisements (excluded) · `p2347`–`p2355` blank flyleaf, Scadding’s Library pastedown, barcode back cover, color targets, reference frames

Scan check: all 26 contact sheets (`sheet-01.jpg`–`sheet-26.jpg`) and 40+ full-size leaves visually verified 2026-12-01; zero missing, duplicated, clipped, blurry, folded, or abraded text pages; zero internal `Delete` leaves; zero illustrations, vignettes, or ornaments.

## Decisions
- Cover image: Volume I’s title page (`p0007`, full-colour extraction) because the blind-stamped cloth cover (`p0001`) has no printed title.
- Chapter openings use full cap + small caps (no drop caps), with centered printed page numbers at top (except unnumbered p. `[1]` of each volume). Omit the drop-head title `JOHN AND I.` and short rule above `CHAPTER I.` on `p0009`, `p1007`, and `p2007`.
- Volume III’s printed duplicate `CHAPTER VI.` (`p2098` and `p2108`) is preserved as printed and noted in `notes_on_text`.
- 6-page bound-in publisher advertisements at the end of Volume III (`p2341`–`p2346`) excluded from transcription (noted in `omitted_from_reading`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, inspect, Drive, cover) | 2026-12-01 | pro (2 subagents) | 1,024 leaves / 26 sheets | All 26 contact sheets verified spotless; 20 zip parts uploaded to Drive subfolder `john-and-i-betham-edwards`; 975 leaves selected (`p0005`–`p0318`, `p1005`–`p1330`, `p2005`–`p2339`) |
| Stage 2 (draft) | 2026-12-01 | pro (39 subagents) | 975/975 leaves | 975/975 Pro direct (`0` recitation blocks, `0` fallback pages); `normalize.py` adjusted 371 files |
| Stage 3 (verify + judge) | 2026-12-01 | flash (39) + pro (judge) | 975 leaves; 9 spots / 7 pp. | 21 Flash corrections (`0` skipped; `6` `[[cont]]` changes checked on scans); blind judge 4 verified / 5 draft; `worddiff.py` across 123,008 words confirmed `0` dropped lines |
| Stage 4 (spot-checks + metadata) | 2026-12-01 | pro (2 subagents) | 23 files edited | Magnified crops verified all 6 Flash `[[cont]]` changes + `p1286`/`p2034` (restoring `p1048` & `p1053` `[[cont]]`), verified all 6 uniform-cap R. Born colophons, fixed `p1043`/`p1072`/`p1101`, resolved all 3 `quote-balance` items (`0` remaining) and `lowercase-after-stop` (`0` remaining), marked 22 `[[corr]]` total, added 3 `keep_hyphens` |
| Stage 5 (blind audit + HTML review) | 2026-12-01 | pro (fresh auditor) | 6 random pp. (`p2183`, `p2231`, `p2244`, `p2282`, `p2303`, `p2327`) | `30/30` recall (100%), `0` candidates, `0` real errors; HTML TOC, title page, and footnotes verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-01 | `preflight PASS: john-and-i-betham-edwards v1 — 0 to fix, 0 waived; to look at: hyphen-joins 12, folios 2, accents 3, rare-forms 3, serial-commas 4, missing-stop 1, catchwords 4 — tools@fb86d34d 2026-12-01` | `30/30` (100%, 6 pp., 0 real errors) | First publication (975 leaves, 3 vols. combined into 56 reading divisions, 0 fallback pages, 22 `[[corr]]` marks) |
| 2 | 2026-12-15 | `preflight PASS: john-and-i-betham-edwards v2 — 0 to fix, 0 waived; to look at: hyphen-joins 12, folios 2, accents 3, rare-forms 2, serial-commas 4, missing-stop 1, catchwords 4 — tools@aaf897d0c 2026-12-15` | `audit-011` | Audit #11 (`audit-011`) fix: added `[[cont]]` across Vol. III pp. 230–231 (`p2237`) |
