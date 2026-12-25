# The Soul of the Bishop — John Strange Winter [Henrietta Eliza Vaughan Stannard] (1893)

IA: `soulofbishopnove01wint` (Vol. I; 262 leaves) and `soulofbishopnove02wint` (Vol. II; 256 leaves); University of Illinois Urbana-Champaign, 500 ppi.
Eligibility: Checked 2026-12-25 in `data/queue.json`: original English novel (1893, London: F. V. White & Co., 2 vols., first ed.; by Henrietta Eliza Vaughan Stannard, 1856–1911; distinct from H. G. Wells’s unrelated 1917 novel *The Soul of a Bishop*). Complete UIUC `_jp2.zip` scans for both volumes; no free digital reading edition elsewhere; no post-1914 trade/scholarly print edition; Rule 5 met.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, `0 to fix`, `0 waived`, ready for publication) | Next step: Stage 5 (`publish.py`, carousel, metrics/sessions, commit & push).

## Page map
- **Volume I (`soulofbishopnove01wint`, offset 0, `p0000`–`p0261`, 262 leaves):**
  - `p0000`: Delete (hidden)
  - `p0001`: Front cover (black stamping on dark purple cloth; low contrast, so Vol. I title page used for `images/cover.jpg`)
  - `p0002`–`p0006`: UIUC bookplate, blank flyleaves, first half-title, IA stamp (skip)
  - `p0007`: Title page (`VOL. I.`, London: F. V. White & Co., 1893) · `p0008`: blank (`[[blank]]`)
  - `p0009`–`p0012`: Preface (4 pp., signed `JOHN STRANGE WINTER.`)
  - `p0013`: Contents (Vol. I: Ch. I–X; JSON only; printed TOC lists Ch. X as p. 212 while Ch. X opens on p. 213) · `p0014`: blank (`[[blank]]`)
  - `p0015`: second half-title (JSON only) · `p0016`: blank (`[[blank]]`)
  - `p0017`–`p0251`: Body, pp. [1]–235 (Ch. I `p0017`, II `p0033`, III `p0060`, IV `p0078`, V `p0097`, VI `p0139`, VII `p0159`, VIII `p0180`, IX `p0209`, X `p0229`; ends `END OF VOL. I.` on `p0251`)
  - `p0252`–`p0261`: Kelly & Co. colophon, blank flyleaves, back cover, Delete/Color/White Cards (skip)
- **Volume II (`soulofbishopnove02wint`, offset 1000, `p1000`–`p1255`, 256 leaves):**
  - `p1000`–`p1006`: Delete, cover, bookplate, blank, IA stamp, first half-title, blank (skip)
  - `p1007`: Title page (`VOL. II.`, JSON only) · `p1008`: Kelly & Co. printer’s colophon (JSON only)
  - `p1009`: Contents (Vol. II: Ch. I–XI; JSON only; printed TOC lists Ch. VII as p. 106 while Ch. VII opens on p. 107) · `p1010`: blank (`[[blank]]`)
  - `p1011`: second half-title (JSON only) · `p1012`: blank (`[[blank]]`)
  - `p1013`–`p1115`: Body, pp. [1]–103 (Ch. I `p1013`, II `p1029`, III `p1043`, IV `p1063`, V `p1082`, VI `p1097`)
  - `p1116`–`p1117`: Delete pair (hidden in `scandata.xml`; uncropped out-of-order re-shoots of pp. 112–113; pp. 103 and 104 are continuous across `p1115` → `p1118`)
  - `p1118`–`p1238`: Body, pp. 104–224 (Ch. VII `p1121`, VIII `p1151`, IX `p1161`, X `p1181`, XI `p1210`; ends `THE END.` on `p1238`)
  - `p1239`–`p1255`: 8 pp. F. V. White & Co. publisher’s advertisements, blank endpapers, back cover, Delete/Color/White Cards (skip)

Total pages in `pages/`: **475** (467 transcribed pages + 8 internal blank/half-title/colophon leaves `p0008`, `p0014`–`p0016`, `p1008`, `p1010`–`p1012`), **69,349 reading words** (69,527 total JSON words; 30 divisions / 25 reading: Title Page, Preface, Volume I [Ch. I–X], Volume II [Ch. I–XI]).

Scan check: All 13 contact sheets (`sheet-01.jpg`–`sheet-13.jpg`), 15 full-size leaves across both volumes, and a full-corpus PIL width/ink-extent scan across all 518 images checked 2026-12-25; problems: none.

## Decisions & Stage 4 verification
- `images/cover.jpg` cropped from full-colour Vol. I title page (`p0007`, 632×1000 px) because the dark purple front cloth cover (`p0001`) has low-contrast black stamping; carousel kind: `title`.
- Generic type-foundry chapter-end tail-piece rules (`p0059`, `p0096`, `p1042`, `p1120`, `p1150`, `p1180`, `p1209`) omitted consistently across both volumes.
- Drop-head titles (`THE SOUL OF THE BISHOP.`) removed on `p0017` and `p1013`; `keep_hyphens` set for `p0032` (`heart-broken`), `p0092` (`dining-room`), and `p0183` (`well-dowered`).
- **Magnified scan-crop checks:**
  - Judge spots: `p0055` (`ante-room`) and `p1059` (`to-night`) confirmed; `p1025` fixed nicked single em-dash (`“Oh——Oh—Well,` → `“Oh—Oh—Well,`); `p1102` fixed unhyphenated `fitting rooms`; `p1042` generic tail-piece omitted.
  - Unjudged `[[cont]]` (`p0174`): confirmed flush-left continuation from `p0173`.
  - Unjudged inline markup (2): `p1112` restored roman `“But` (Flash wrongly italicized); `p1228` confirmed roman `that`.
  - `worddiff.py`: Vol. I (`djvu=38500 ours=37320 flagged=34`) and Vol. II (`djvu=38146 ours=34305 flagged=38`) — all flagged spans are running headers, UIUC stamps, colophons, or rear ads; 0 dropped lines/sentences.
  - **27 `[[corr]]` marks + 2 `[[supplied]]` marks** (every single one confirmed on magnified scan crops):
    - `[[supplied]]` (2): `p0012` (`Chr[[supplied i]]stians`), `p0249` (`[[supplied c]]ould`).
    - `[[corr]]` (27): `p0036` (`Maria,”`→`Maria,`), `p0063` (`curlings`→`curling`), `p0123` (`uot`→`not`), `p0129` (`quickly.”`→`quickly.`), `p0130` (`He`→`The`), `p0131` (`nor`→`not`), `p0178` (`opportunties`→`opportunities`, `So.`→`So,`), `p0189` (`yout hink`→`you think`), `p0198` (`any anywhere`→`anywhere`), `p0216` (`their`→`there`), `p1018` (`as`→`at`), `p1031` (`qnickly`→`quickly`), `p1045` (`bishop.`→`bishop,`), `p1046` (`it.`→`it.”`), `p1063` (`1`→`I`), `p1085` (`the the`→`the`), `p1109` (`acceptence`→`acceptance`), `p1129` (`attemped`→`attempted`, `widespead`→`widespread`, `how. ever`→`however`), `p1156` (`someting`→`something`), `p1215` (`bad`→`bade`), `p1217` (`alone`→`alone.`), `p1221` (`currrants`→`currants`), `p1222` (`tell,”`→`tell,`), `p1236` (`tgahered`→`gathered`).
    - Kept unmarked after crop verification: `p0071` (`A1.`), `p0225` (`most`), `p1094` (`’eartily` Cockney dialect).
  - Rendered HTML (`index.html`, `01.html` title page, `02.html` preface, `03.html` Volume I, `13.html` Ch. X) checked cleanly.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (prep & cache) | 2026-12-25 | — | 518 leaves (467 to transcribe) | IA fetch, prep_pages, contact sheets + ink scan PASS, 11 parts to Drive, cover.jpg verified |
| Stage 2–3 (draft, verify, judge) | 2026-12-25 | Pro + Flash + Pro | 467 pages | 6 direct Pro + 461 `ocr_fallback.py`, 10 Flash edits, 6 judge spots |
| Stage 4 (spot-checks & preflight) | 2026-12-25 | — | 475 leaves | 30+ magnified crops, worddiff 0 drops, 27 `[[corr]]` + 2 `[[supplied]]`, preflight PASS (0 to fix, 0 waived) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-25 | `preflight PASS: soul-of-the-bishop-winter v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, folios 1, accents 1, rare-forms 2, serial-commas 2, missing-stop 1, lowercase-after-stop 1 — tools@d52f1825c 2026-12-25` | — | Stage 4 complete; 69,349 reading words; 27 `[[corr]]` + 2 `[[supplied]]`; 0 waivers; carousel kind `title` |
