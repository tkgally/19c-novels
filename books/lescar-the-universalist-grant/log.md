# Lescar, the Universalist — Maria M. Grant (1874)

IA: `lescaruniversali01gran` (Vol. I, 308 leaves), `lescaruniversali02gran` (Vol. II, 326 leaves), `lescaruniversali03gran` (Vol. III, 346 leaves) — University of Illinois Urbana-Champaign; 980 leaves total (941 leaves to transcribe: 938 printed leaves + 3 blank half-title versos).
Eligibility: re-checked 2026-12-01: original English novel by Maria Margaret Grant (1841–1928), published anonymously in 3 vols. by Chapman and Hall (London, 1874) and reissued by Tauchnitz (1875) as *Victor Lescar*; neither title appears in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Celebration of Women Writers, or post-1914 reset print editions (only Palala/Kessinger POD scan replicas). Complete UIUC scans with `_jp2.zip` verified visually across all 25 contact sheets.

## Status
Published as `v1` on 2026-12-01 (`books/lescar-the-universalist-grant/`); carousel thumbnail added (`21/21`).

## Page map
- **Volume I (`lescaruniversali01gran`, `p0000`–`p0307`, 308 leaves, `hidden_leaves: [0, 303, 304, 305, 306, 307]`):**
  - `p0000` Delete (dark board edge) · `p0001` front blind-stamped dark cloth cover (untitled) · `p0002` pastedown publisher ad (Charles Lever) · `p0003` half-title · `p0004` facing epigraph (*Blackwood*, March, 1873) · `p0005` title page (used for `images/cover.jpg`) · `p0006` printer’s imprint (Virtue & Co.) + UIUC bookplate · `p0007`–`p0298` body text pp. `[1]`–`292` (Ch. I–XVIII, `END OF VOL. I.` + colophon on `p0298`) · `p0299` blank flyleaf · `p0300`–`p0301` rear endpaper ads (Trollope / Craik) · `p0302` rear cover · `p0303`–`p0307` Delete/color/white cards.
  - Transcribe range: `p0003`–`p0298` (296 leaves).
- **Volume II (`lescaruniversali02gran`, `p1000`–`p1325`, 326 leaves, `hidden_leaves: [0, 321, 322, 323, 324, 325]`):**
  - `p1000` Delete · `p1001` front cover · `p1002` pastedown ad (Charles Lever) · `p1003` half-title (`VOL. II.`) · `p1004` blank verso + UIUC bookplate · `p1005` title page (`VOL. II.`) · `p1006` printer’s imprint · `p1007`–`p1316` body text pp. `[1]`–`310` (Ch. I–XXII, `END OF VOL. II.` + colophon on `p1316`) · `p1317` blank flyleaf · `p1318`–`p1319` rear endpaper ads · `p1320` rear cover · `p1321`–`p1325` Delete/color/white cards.
  - Transcribe range: `p1003`–`p1316` (314 leaves).
- **Volume III (`lescaruniversali03gran`, `p2000`–`p2345`, 346 leaves, `hidden_leaves: [0, 46, 47, 341, 342, 343, 344, 345]`):**
  - `p2000` Delete · `p2001` front cover · `p2002` pastedown ad (Charles Lever) · `p2003` half-title (`VOL. III.`) · `p2004` blank verso + UIUC bookplate · `p2005` title page (`VOL. III.`) · `p2006` printer’s imprint · `p2007`–`p2045` body text pp. `[1]`–`39` · `p2046`–`p2047` `Delete` (uncropped duplicate scans of pp. 42–43 taken accidentally before turning back; excluded) · `p2048`–`p2335` body text pp. `40`–`327` (Ch. I–XXV, `VICTOR LESCAR.` / `THE END.` + colophon on `p2335`) · `p2336`–`p2337` blank leaves · `p2338`–`p2339` rear endpaper ads · `p2340` rear cover · `p2341`–`p2345` Delete/color/white cards.
  - Transcribe range: `p2003`–`p2045`, `p2048`–`p2335` (331 leaves).
- **Scan check:** All 25 contact sheets (`sheet-01.jpg`–`sheet-25.jpg`, 980 leaves) and 30+ full-size leaves inspected 2026-12-01; problems: none (zero missing, clipped, or illegible leaves; `p2046`–`p2047` confirmed as uncropped duplicate retakes of pp. 42–43).

## Decisions
- Cover image: Vol. I front cover (`p0001`) is dark blind-stamped cloth with no readable title, so `images/cover.jpg` is cropped from Vol. I’s colour title page (`p0005`).
- Endpaper pastedown publisher ads (`p0002`, `p0300`–`p0301`, `p1002`, `p1318`–`p1319`, `p2002`, `p2338`–`p2339`) are excluded; transcription covers half-title through final novel page in each volume (`941` leaves total, including 2 blank versos `p1004`, `p2004` and the facing *Blackwood* epigraph on `p0004`).
- No illustrations or decorative ornaments in the novel text (only plain rules on Ch. I openings and end colophons).
- Typography: chapter openings begin with an indented first word in small caps (no drop initials); Virtue & Co. 1874 punctuation uses double curly quotes (`“…”`) with single nested quotes (`‘…’`) and French/German/Latin epigraphs and phrases.
- `keep_hyphens`: `["p0225", "p0295", "p1171", "p2296"]` (`wine-party`, `writing-table`, `night-breezes`, `heart-rending`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-01 | Gemini Pro | 307 | 38 batches (`batch-01`–`batch-38`); fast-bail after 2 consecutive recitation blocks |
| Draft (fallback) | 2026-12-01 | Tesseract + Gemini Pro | 634 | `ocr_fallback.py` across 20 chunks + 4 small remainder chunks; 0 skipped patches after fixing 9 `.corr` mismatches; `check-draft` 941/941 complete, normalized |
| Verify (2nd pass) | 2026-12-01 | Gemini Flash | 941 | 24 batches (`batch-01`–`batch-24`); 185 corrections applied (152 markup, 23 punctuation, 10 words); 1 real skipped (`p1051` `ho` -> `[[corr ho|he]]` verified on scan); 4 `[[cont]]` changes (`p0128`, `p0194`, `p2273`, `p2292`) all confirmed on scans |
| Blind Judge | 2026-12-01 | Gemini Pro | 31 | 33 spots (`7` draft, `26` verified, `0` neither); all 9 `judge/report.txt` items verified on scans (overturned `p0133` leftover mid-line running quotes and marked compositor errors `p1252`, `p2011`, `p2087`, `p2225` with `[[corr]]`) |
| Spot checks & Preflight | 2026-12-01 | Gemini Pro + tools | 941 | `worddiff.py` across 187,465 words confirmed 0 dropped lines; all 15 `quote-balance`, 15 `rare-forms`, accents, `verse-joins`, and `p2196` verse dividers checked on scans; 39 verified `[[corr]]` marks |
| Blind Audit | 2026-12-01 | Gemini Pro | 6 | `p0088`, `p0196`, `p2192`, `p2210`, `p2255`, `p2334` (incl. 4 fallback pages); `29/29` (`100%`) recall, `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-01 | `preflight PASS: lescar-the-universalist-grant v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, folios 2, quote-balance 3, verse-joins 1, accents 25, rare-forms 14, serial-commas 6, missing-stop 6, lowercase-after-stop 2 — tools@a464a44b 2026-12-01` | 6 pp (4 fallback), `29/29` (`100%`), `0` real errors | First publication (combined 3-vol. edition, 69 reading divisions, 39 `[[corr]]` marks, rendered HTML & carousel verified) |
