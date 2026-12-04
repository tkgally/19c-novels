# The Life and Death of Silas Barnstarke: A Story of the Seventeenth Century — Talbot Gwynne [Josepha Heath Gulston] (1853)

IA: `lifedeathofsilas00gwyn` (University of Illinois Urbana-Champaign; 376 leaves, 650 ppi).
Eligibility: checked 2026-12-04: complete 650 ppi UIUC scan on IA (`_jp2.zip`; continuous pp. [1]–342 ending `THE END.`; `p0096`–`p0097` verified as uncropped duplicate retakes of pp. 88–89); original 1853 English novel by Josepha Heath Gulston under the pseudonym Talbot Gwynne (London: Smith, Elder, & Co.); not on PG, Standard Ebooks, Wikisource, Faded Page, OBP, or CWW; no post-1914 print edition.

## Status
Stage reached: Published v1 | Next step: done

## Page map
- `p0000`–`p0004` colour card, untitled dark cloth board, UIUC bookplate, blank front flyleaves (omitted)
- `p0005`–`p0006` Title page (`images/cover.jpg` source) and Bradbury & Evans printer’s imprint verso
- `p0007`–`p0008` Dedication (`MY DEAR MOTHER,`, signed `TALBOT GWYNNE.`, `BELGRAVIA, 1853.`) and blank verso
- `p0009`–`p0095`, `p0098`–`p0352` Continuous undivided body text pp. `[1]`–`342`, ending `THE END.` + colophon (omitting duplicate retakes `p0096`–`p0097` of pp. 88–89)
- `p0353`–`p0354` Integral 2-page publisher’s advertisement for Talbot Gwynne’s earlier novels (`reading: false`)
- `p0355`–`p0375` Separate 16-page June 1853 Smith, Elder catalogue, blank rear endpapers, rear cloth cover, rear colour card (omitted)

Scan check: all 10 contact sheets and 67 full-size leaves visually verified 2026-12-04; problems: none.

## Decisions
- `images/cover.jpg` (`564 × 1000` px) cropped from title page `p0005` (front cloth board has no readable title).
- Pseudo-17th-century antique Caslon revival with long `ſ` (`ſ` → `s`); preserve archaic spellings (`antient`, `accompt`, `burthen`, `waggon`, `musquet`, `corslet`, `clipt`, `100l.`, `Knt.`) and closing `ét` (`p0352`, verified genuine Caslon `é` sort on 650 ppi crop) verbatim; omit descriptive recto running heads and verso `Silas Barnstarke.` running heads.
- Undivided continuous narrative (`p0009` opens with `# The Life and Death of Silas Barnstarke.` as the sole body heading; no chapter breaks). HTML check caught `kind: "front"` omitting Dedication from reading editions; updated to `kind: "dedication"`.
- Marked 3 unmistakable printer’s errors (`p0044` `home..`, `p0052` `Silas heart`, `p0195` `p utunder`) with `[[corr]]`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-04 | Gemini Pro | 348 (`p0005`–`p0095`, `p0098`–`p0354`) | 0 recitation blocks, 0 fallback pages |
| Second pass | 2026-12-04 | Gemini Flash | 348 | 2 corrections applied (`p0044` `home..`, `p0290` paragraph break), 0 skipped |
| Blind judge | 2026-12-04 | Gemini Pro | 1 (1 spot) | Confirmed `p0044` printed `home..` (marked `[[corr home..|home.]]` in Stage 4) |
| Stage 4 checks | 2026-12-04 | Gemini Pro + tools | 348 | `worddiff.py` 0 dropped lines across 73,860 words; full long-`ſ` `f↔s` sweep 0 errors; 10 magnified crops incl. 650 ppi JP2 zooms; 3 `[[corr]]` marks; front/verse/end spot-read |
| Blind audit | 2026-12-04 | Gemini Pro | 6 (`p0038`, `p0058`, `p0132`, `p0137`, `p0149`, `p0246`) | `29/30` (`97%`) planted-error recall, `0` candidates, `0` real residual errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-04 | `preflight PASS: silas-barnstarke-gwynne v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, openings 1, accents 3, rare-forms 5, serial-commas 2 — tools@b11e2536 2026-12-04` | `29/30` (97%), 0 real errors | First publication (51st published novel); 3 reading divisions (Title Page, Dedication, continuous narrative) |
