# Fallen Fortunes: A Novel — James Payn (1878)

IA: `fallenfortunesno00payn` (University of Illinois Urbana-Champaign; 454 leaves, 650 ppi).
Eligibility: re-checked 2026-12-29 via queue entry (`data/queue.json`).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, 0 to fix, 0 waived); ready for `@verifier`. | Next step: Independent verification and publication.

## Page map
- `p0000`: colour card (`addToAccessFormats="false"`, hidden)
- `p0001`: front cover (dark navy embossed cloth; skipped for `cover.jpg` because black-stamped title lettering is low-contrast)
- `p0002`–`p0004`: blank/endpapers
- `p0005`: half-title (`reading: false`)
- `p0006`: advertisement ("The Piccadilly Novels", facing title page; `reading: false`)
- `p0007`: title page (`kind: "titlepage"`; also used for `images/cover.jpg`, 634×1000, and vignette `images/p0007-1.jpg`, 491×600)
- `p0008`: printer's imprint verso
- `p0009`: dedication (`kind: "dedication"`)
- `p0010`: blank (`[[blank]]`, with IA digitization stamp)
- `p0011`–`p0012`: Contents (`kind: "contents"`, `p0012` printed `viii`; Chapters I–LI; JSON only)
- `p0013`–`p0412`: novel body, printed pp. 1–400 (Chapters I–LI, ending `THE END.` and printer colophon on `p0412`)
- `p0413`–`p0448`: Chatto & Windus's List of Books, printed pp. 1–36 (omitted from transcription)
- `p0449`–`p0451`: blank/endpapers
- `p0452`: back cover
- `p0453`: colour card (`addToAccessFormats="false"`, hidden)

Note on `source.hidden_leaves`: strictly `[0, 453]` (matching IA `_scandata.xml` `addToAccessFormats="false"`).
Scan check: all 12 contact sheets (`sheet-01.jpg`–`sheet-12.jpg`) and 14 full-size leaves (`p0001`, `p0007`, `p0009`, `p0011`, `p0012`, `p0013`, `p0050`, `p0100`, `p0150`, `p0200`, `p0250`, `p0300`, `p0350`, `p0412`) visually inspected 2026-12-29; PIL ink-bbox height scan across all 400 body leaves (`p0013`–`p0412`): median 1719 px, 0 leaves < 85% median. Problems: none.
Illustrations/ornaments: `images/cover.jpg` (title page `p0007`, 634×1000), `images/p0007-1.jpg` (Chatto & Windus floral vignette `p0007`, 491×600, visually verified); no body illustrations.

## Decisions
- Used title page (`p0007`) for `images/cover.jpg` because the dark navy cloth front cover (`p0001`) has low-contrast black-stamped lettering.
- Transcribed `p0006` (front advertisement, `reading: false`) and added `[[blank]]` for `p0010` so `p0005`–`p0412` (408 leaves) is continuous with zero gaps.
- Removed drop-head `FALLEN FORTUNES.` on `p0013` and demoted `Contents.` heading on `p0012` to `[[center]]` so printed contents stay in JSON only.
- Set `keep_hyphens: ["p0250", "p0349"]` (`second-class`, `to-morrow`).
- Verified all 17 unjudged Flash inline-markup edits and 1 `[[cont]]` edit (`p0386`) on scans; restored stripped italics on `p0034`, `p0062`, `p0076`, `p0154`, `p0177`, `p0178`, `p0218`, `p0266`, `p0382`.
- 16 confirmed `[[corr]]` printed misprints (all verified on strip crops):
  - `p0016`: `[[corr w s|was]]`
  - `p0101`: `[[corr repeatd|repeated]]`
  - `p0120`: `[[corr cost|coast]]`
  - `p0127`: `[[corr scence|scene]]`
  - `p0139`: `[[corr it|its]]`
  - `p0161`: `[[corr It’s|Its]]`
  - `p0177`: `[[corr mine.|mine,]]`
  - `p0204`: `[[corr “This|This]]`
  - `p0277`: `[[corr is|it]]`
  - `p0329`: `[[corr imperturbabie|imperturbable]]`
  - `p0343`: `[[corr at|an]]`
  - `p0360`: `[[corr to.|to]]`
  - `p0363`: `[[corr answerd|answered]]`
  - `p0363`: `[[corr Indeed!|Indeed!”]]`
  - `p0378`: `[[corr slated,.|slated,]]`
  - `p0394`: `[[corr doos|does]]`
- Non-errors verified and kept as printed: `p0042` `mal-á-propos`, `p0176` `sailings`, `p0183` `suspicion—so`, `p0259` `and with me.`, `p0286` `snow.`, `p0287` `and John Bates`, `p0353` `pour prendre conge`, `p0358` `Fate she was`, `p0407` `him.`.
- `worddiff.py`: `djvu=192983 ours=176762 flagged=37` (all omitted ads `p0007`/`p0412`, IA notice `p0011`, or running headers; 0 dropped body lines).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Fetch & prep | 2026-12-29 | script | 454 | `ia.py fetch` + `prep_pages.py` (144.1 MB) |
| Drive cache | 2026-12-29 | script | 454 | 19 parts -> folder `1UNJ0fTdCCpZgPY4FvDy9ZivQZnq1TK5M` |
| Draft (direct) | 2026-12-29 | pro | 5 | `p0005`, `p0007`, `p0008`, `p0009`, `p0011` (recitation filter blocked `p0012`+) |
| Draft (fallback) | 2026-12-29 | tesseract+pro | 401 | `p0012`–`p0412` (8 JSONL chunks; 26 skipped patches reviewed/fixed) |
| Verify | 2026-12-29 | flash | 406 | 116 corrections applied (`words: 12, punctuation: 44, markup: 60`), 0 skipped |
| Blind judge | 2026-12-29 | pro | 48 | 56 spots (`draft: 9, verified: 47`); 17 `report.txt` + 20 crop reads |
| Front/blank add | 2026-12-29 | session | 2 | `p0006` (Piccadilly Novels ad, `reading: false`), `p0010` (`[[blank]]`) |
| Preflight | 2026-12-29 | script | 408 | `PASS` (0 to fix, 0 waived; `epubcheck` 0/0/0, LibreOffice ODT OK) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `preflight PASS: fallen-fortunes-payn v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, quote-balance 12, accents 2, rare-forms 1, serial-commas 1, missing-stop 5, catchwords 2 — tools@d374453e8 2026-12-29` | corpus audit | Ready for `@verifier` |
