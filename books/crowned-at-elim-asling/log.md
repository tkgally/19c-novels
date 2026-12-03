# Crowned at Elim — Stella Eugénie Asling (1903)

IA: `crownedatelim00asli` (Boston Public Library; 282 prepared leaves; 269 transcribed leaves incl. 2 blank versos).
Eligibility: checked and visually verified 2026-12-03: original English-language novel by Stella Eugénie Asling (New York: Smith & Wilkins, 1903, 1 vol.); complete 500 ppi BPL scan on IA (`_jp2.zip`); not in PG, Standard Ebooks, Wikisource, Faded Page, Online Books Page, or CWW; no post-1914 non-POD print edition.

## Status
Stage reached: Stage 5 complete (preflight PASS, blind audit 26/29 = 90%, 0 real errors) | Next step: Publish v1

## Page map
- `p0000`: color card (omitted)
- `p0001`: front cloth cover (`CROWNED / AT / ELIM / STELLA E. ASLING` with embossed maple-leaf wreath; cropped for `images/cover.jpg`)
- `p0002`–`p0004`: bookplate pastedown, blank flyleaf, IA stamp (omitted)
- `p0005`: Half-title (`CROWNED AT ELIM`); `p0006`: blank verso
- `p0007`–`p0008`: tipped-in bookseller’s slip (`Smith & Wilkins`) and blank verso (transcribed in JSON only)
- `p0009`: Title page; `p0010`: copyright & printer imprint verso (`THE RECORD PRESS`)
- `p0011`: Dedication; `p0012`: blank verso
- `p0013`–`p0275`: Novel text, Ch. I–XXVI, pp. [1]–263 (`leaf = page + 12`; chapters run on mid-page with 2-line drop caps followed by full-cap opening word; asterisk footnotes on `p0020`, `p0085`, `p0207`; embedded letters, journal entries, and verse)
- `p0276`–`p0281`: blank verso, rear flyleaves, rear board, color card (omitted; no rear ads)

Scan check: all 8 contact sheets (`sheet-01`–`sheet-08`) and 25+ full-size leaves checked 2026-12-03 by a Gemini Pro inspection subagent; problems: none.

## Decisions
- Used full-colour front cloth cover (`p0001`) for `images/cover.jpg` (clearly legible title, author, and embossed maple-leaf wreath).
- Transcribed tipped-in bookseller’s slip (`p0007`–`p0008`) into JSON-only front matter (`leaves` continuity); omitted small title-page leaf ornament pierced by BPL perforation stamp.
- Applied 2-line drop initial + full capitals rule (`notes/lessons.md`): chapter-opening words in full capitals (`RIVERSIDE`, `AFTER`, `IT WAS`), not `X<sc>…</sc>`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| 1 Scan check | 2026-12-03 | Gemini Pro | 282 (8 sheets) | Spotless; 269 main leaves + 2 slip leaves selected |
| 2 Draft | 2026-12-03 | Gemini Pro (4 direct + 7 fallback subagents) | 269 (24 direct + 245 fallback) | 245 pages (`p0011`, `p0015`–`p0056`, `p0074`–`p0275`) via `ocr_fallback.py` (`0` skipped patches after disambiguating `p0145`); normalized cleanly |
| 3 Verify & judge | 2026-12-03 | Gemini Flash (3 subagents) + Gemini Pro (blind judge) | 269 | Flash applied `20` corrections (`0` skipped, `2` `[[cont]]` diffs on `p0138`/`p0190`); blind Pro judge settled `8` spots (`5` draft, `3` verified) |
| 4 Spot-check & structure | 2026-12-03 | Gemini Pro | 271 | `worddiff.py` confirmed `0` dropped lines (4 drop-cap DjVu false alarms); transcribed `p0007`–`p0008` slip; removed spurious `[[cont]]` on `p0138`/`p0190`; 6× crop overturned judge on `p0275` (`one another,`); marked 14 printed errors with `[[corr]]`; added `keep_hyphens: ["p0021"]` |
| 5 Blind audit | 2026-12-03 | Gemini Pro (fresh blind auditor) | 6 fallback (`p0085`, `p0094`, `p0095`, `p0154`, `p0242`, `p0253`) | `26/29` (`90%`) recall, `0` candidates, `0` real errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| v1 | 2026-12-03 | `preflight PASS: crowned-at-elim-asling v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, accents 1, rare-forms 14, serial-commas 1, missing-stop 3 — tools@2443e281 2026-12-03` | `6 fallback pp, 26/29 (90%), 0 real errors` | First publication (42nd novel) |

