# Mey Wing: A Romance of Cathay — Thomas W. Houston (1912)

IA: `meywingromanceof00hous` (The Library of Congress; 202 leaves, 300 ppi, Topeka, Kansas: Crane & Company, 1912).
Eligibility: re-checked 2026-12-07 (queue ledger): complete 1-volume 300 ppi Library of Congress scan with `_jp2.zip`; original American novel in English (1912); not in Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, Online Books Page, or quoted-phrase web search; Open Library and web search show only the 1912 Crane & Company edition and modern POD scan reprints; published before 1914.

## Status
Stage reached: Stage 4 QA complete (`0 to fix, 0 waived` on all pure-Python preflight checks; HTML preview rendered and inspected) | Next step: full `preflight.py` (`epubcheck` + LibreOffice ODT -> `PASS`) and publication by `@coordinator`.

## Page map
`p0000` colour card (`hidden_leaves: [0, 201]`) · `p0001` burgundy cloth front cover stamped in black (`images/cover.jpg`) · `p0002` Library of Congress bookplate (`PZ3 H8186M`, excluded) · `p0003`–`p0004` blank front flyleaf (excluded) · `p0005`–`p0006` title page (with Crane & Company emblem `images/p0005-1.jpg`; perforated `LC` stamp omitted) + copyright verso (`Copyright 1912 / By Thomas W. Houston`; LC marks omitted) · `p0007`–`p0008` half-title (`MEY WING`, `reading: false`) + blank verso · `p0009`–`p0010` `TABLE OF CONTENTS.` (p. `(5)`) + blank verso · `p0011`–`p0195` body text pp. `7`–`191` (`leaf = printed_page + 4`, zero gaps, zero duplicates):
- Ch. I (`The Story of Chao Ju.`): `p0011`–`p0028` (pp. `7`–`24`; drop-head title `MEY WING: A ROMANCE OF CATHAY` over double rule on `p0011` omitted)
- Ch. II (`San Dsi’s Thanksgiving.`): `p0029`–`p0044` (pp. `25`–`40`)
- Ch. III (`The Mother Love.`): `p0045`–`p0061` (pp. `41`–`57`)
- Ch. IV (`Mey Wing and the Lady.`): `p0062`–`p0082` (pp. `58`–`78`)
- Ch. V (`The Betrothal and the Disappearance.`): `p0083`–`p0103` (pp. `79`–`99`)
- Ch. VI (`Christmas Joy and Sorrow.`): `p0104`–`p0120` (pp. `100`–`116`)
- Ch. VII (`The Shadow of the Buddhist and the Beggar King.`): `p0121`–`p0139` (pp. `117`–`135`)
- Ch. VIII (`The Riot and the Rescue.`): `p0140`–`p0157` (pp. `136`–`153`)
- Ch. IX (`Li Si Huing Intercedes.`): `p0158`–`p0175` (pp. `154`–`171`)
- Ch. X (`The End, Which Can Be Read.`): `p0176`–`p0195` (pp. `172`–`191`, ending `THE END` on `p0195`)
`p0196`–`p0197` blank back flyleaves (excluded) · `p0198`–`p0199` blank back endpapers with LC deposit stamps (`FEB 27 1912`; note `scandata.xml` auto-numbered `p0196`–`p0199` as `192`–`195`, though all four are blank rear leaves) · `p0200` back cover · `p0201` colour card (`hidden_leaves`).

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`), pixel-extent height/width/dark-corner check across all 202 prepared leaves (`width 1071..1200`, `height 1800`, 0 dimension outliers, 0 dark corners, all 8 short body pages confirmed as chapter endings), and 14 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0009`, `p0011`, `p0012`, `p0029`, `p0045`, `p0083`, `p0099`, `p0121`, `p0176`, `p0195`) checked 2026-12-08; problems: none (0 missing, 0 duplicated, 0 torn or clipped pages).

## Decisions
- Burgundy cloth front cover `p0001` (crisp black stamped title, subtitle, and author) used for `images/cover.jpg` (659×1000, visually verified).
- Title-page decorative cross/fleur-de-lis emblem cropped from full-size `p0005` as `images/p0005-1.jpg` (310×322, `--gray --max 600`, visually verified; listed in `book.json` `ornaments`; alt text fixed to `decorative cross ornament`). No body illustrations or other ornaments.
- Transcribe `p0005-p0195` (191 leaves, including 2 internal blank versos `p0008` and `p0010`; 48,100 total words / 48,025 reading words).
- Drive cache: folder `1cgaZ7zlC-TBQ94TMxKq5HWjdGB3nblZN` (`mey-wing-houston`, 6 zip parts, 46.3 MB).
- `keep_hyphens`: `["p0015"]` (`baby-steps`, matching the book’s hyphenation of `baby-girl`, `girl-baby`, and two-noun compounds; remaining page-break hyphens `hesitancy`, `imperfect`, `attraction`, etc. cleanly closed).
- Thirteen printer’s errors confirmed on magnified scan crops and marked inline with `[[corr]]`: `p0026` (`startingly`→`startlingly`), `p0027` (`Jersualem`→`Jerusalem`), `p0066` (stray opening `“` on third-person narration: `“The`→`The`), `p0079` (`disgrunted`→`disgruntled`), `p0097` (`goal,`→`goal.`), `p0098` (`first,”`→`first.”`), `p0129` (`wicked,”`→`wicked.”`), `p0131` (`trees,`→`trees.`), `p0144` (wrong-sort grave accent `ìn`→`in`), `p0151` (`said,`→`said.`), `p0165` (`do do.`→`to do.`), `p0185` (`achives.`→`archives.`), `p0188` (missing closing quote `Wing.`→`Wing.”`).
- Confirmed kept unmarked on magnified scan crops: `p0020` `rest a rest` (literal Chinese verb reduplication), `p0037` `fettle`, `p0097` `fouls`, `p0113` `Jebus` (biblical name of Jerusalem, 2 Sam. 5), `p0117` `candies`, `p0123` `was brick wall`, `p0132` `Tauist`, `p0171` `jeopardy`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Scan check & prep | 2026-12-08 | `meywing` | 202 leaves (6 sheets + 14 full + pixel-extent) | 0 gaps, 0 torn/clipped pages; Drive cached (6 parts); 8 draft batches prepared for `p0005-p0195` (191 leaves) |
| Draft | 2026-12-08 | Gemini Pro | 32 direct (`p0005`–`p0016`, `p0030`–`p0042`, `p0044`, `p0046`, `p0055`–`p0059`) + 159 `ocr_fallback.py` (`p0017`–`p0029`, `p0043`, `p0045`, `p0047`–`p0054`, `p0060`–`p0195`) | 0 skipped fallback patches; normalized clean (`191/191`) |
| Verify | 2026-12-08 | Gemini Flash | 191 (`8` batches) | 4 edits applied (`0` skipped); `p0113` `[[cont]]` addition confirmed flush-left on scan (`p0112`→`p0113`) |
| Judge | 2026-12-08 | Gemini Pro (blind) | 1 spot on 1 p. (`p0171`) | `1` draft / `0` verified (`jeopardy` confirmed on 2.5× crop) |
| Stage 4 QA & worddiff | 2026-12-08 | `meywing` | `worddiff.py` + fine 1-word diff across 48,571 body words + 25 magnified crops + all 10 chapter openings + all 8 fn & 6 verse pp. | 0 dropped lines/words; fixed `p0005` title-page image alt & line wrap; added `keep_hyphens: ["p0015"]` (`baby-steps`); marked 13 crop-confirmed `[[corr]]` errors (`quote-balance: 0`, `accents: 0`, `misprints: 0`, `lowercase-after-stop: 0`, `0 to fix, 0 waived` on pure-Python preflight); rendered & inspected HTML preview (`index.html`, `01.html`, `02.html`, `06.html`, `11.html`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-08 | `preflight PASS: mey-wing-houston v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, rare-forms 3, serial-commas 2, missing-stop 23, catchwords 1 — tools@ce03a8a4 2026-12-08` | Corpus sampled audits (`data/audits.json`) | First publication (93rd published novel); carousel thumbnail added (`--kind cover`) |
