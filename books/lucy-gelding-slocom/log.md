# Lucy Gelding: A Tale of Land and Sea — Mary S. F. Slocom (1862)

IA: `lucygeldingtaleo00sloc` (The Library of Congress; 298 leaves, 300 ppi).
Eligibility: Checked 2026-12-16: Rule 1: complete 300 ppi Library of Congress scan on IA with `_jp2.zip` (`lucygeldingtaleo00sloc`: 298 images, continuous pp. [5]–285 with 0 gaps, `_scandata.xml` 0 Deletes, ending cleanly on p. 285; visually verified crisp typography). Rule 2: original English domestic and maritime novel published 1862 (Chicago: E. B. Myers, 1 vol., under the pseudonym “Willa West”; copyright by Mary S. F. Slocom). Rule 3: not in Project Gutenberg (`/tmp/pg_catalog.csv`), Standard Ebooks, English Wikisource, Faded Page, Penn Online Books Page, A Celebration of Women Writers, or Google quoted-phrase search. Rule 4: Open Library (`OL7864520W`) and Google Search show only the 1862 E. B. Myers edition, no post-1914 reprint. Rule 5: published before 1914 (pre-1914 rule met).

## Status
Stage reached: Stage 4 complete (preflight PASS, 0 waivers, HTML inspected) | Next step: Stage 5 (publish)

## Page map
- `p0000`: colour card (hidden)
- `p0001`: front cover (plain dark cloth, no readable title)
- `p0002`–`p0004`: blank front endpapers / flyleaves
- `p0005`: title page (*Lucy Gelding: A Tale of Land and Sea; … By Willa West. Chicago: Published by E. B. Myers, 1862.*)
- `p0006`: copyright page (*Entered … 1862, by Mary S. F. Slocom … Fulton & Co. Printers and Binders, Chicago, Ill.*; `reading: false`, JSON only)
- `p0007`–`p0008`: Preface (pp. [iii]–iv, dated `Delavan, Ill., 1860.`)
- `p0009`–`p0284`: Novel body, Chapters I–LVIII (pp. [5]–280; continuous printed folios, 0 gaps)
- `p0285`–`p0289`: Conclusion (pp. [281]–285, ending cleanly on p. 285)
- `p0290`–`p0295`: blank rear flyleaves / endpapers (library pencil mark on `p0290`, Bookkeeper deacidification sticker on `p0294`)
- `p0296`: rear cover (Library of Congress barcode)
- `p0297`: colour card (hidden)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), 13 full-size leaves (`p0001`, `p0005`–`p0009`, `p0044`, `p0097`, `p0148`, `p0200`, `p0248`, `p0285`, `p0289`), scandata folio sequence (282 consecutive numbered leaves from `p0008` to `p0289`, 0 gaps), and PIL ink bounding-box heights across all body leaves (median ink box 833×1594 px, 0 outliers) checked 2026-12-16; problems: none (crisp, complete, unclipped throughout).

## Decisions
- Cover image (`images/cover.jpg`) extracted from full-colour title page `p0005` because the original dark cloth front cover (`p0001`) has no readable title. No illustrations or decorative ornaments in the volume.
- Removed drop-head book title above `# Chapter I.` on `p0009` so it does not fall into the Preface division.
- Supplied dropped page-break hyphen on `p0163` (`con` / `curred` → `con-` / `[[cont]]curred`) so `compile_book.py` joins `concurred` cleanly.
- Fixed nicked em-dash on `p0268` (`three persons--—a` → `three persons—a`) on magnified scan crop.
- Verified `p0188` chapter opening (`M<sc>rs</sc>. A<sc>lton</sc>’s`), `p0197` new paragraph (unjudged `[[cont]]` removal confirmed), `p0218` `peaching` (19th-c. slang for informing, kept as printed), `p0062`/`p0104`/`p0271`–`p0272` multi-paragraph quotations (kept as printed), and all 10 reverential `He`/`His` `missing-stop` flags.
- Marked 29 scan-verified unmistakable 1862 printer’s errors with `[[corr printed|corrected]]`:
  - Misspelled / wrong-sort words (4): `p0054` `çoats`→`coats`, `p0138` `excitment`→`excitement`, `p0177` `softy`→`softly`, `p0285` `welware`→`welfare`.
  - Stray periods (3): `p0026` `of.`→`of`, `p0080` `to.`→`to`, `p0257` `after.`→`after`.
  - Omitted, stray, or turned quotation marks (22): `p0019` `;” what`→`; “what`, `p0069` `mother.`→`mother.”`, `p0070` `rest.’`→`rest.’”` and `conflagration.”`→`conflagration.`, `p0099` `exemplified.`→`exemplified.”`, `p0136` `that`→`“that`, `p0139` `My`→`“My`, `p0169` `A`→`“A`, `p0170` `he`→`“he`, `p0188` `‘Thank`→`“Thank`, `p0201` `for`→`“for`, `p0204` `I`→`“I`, `p0206` `there`→`“there`, `p0208` `That`→`“That`, `p0218` `the`→`“the`, `p0221` `when`→`“when`, `p0226` `Fire!”`→`“Fire!”`, `p0228` `and`→`“and`, `p0241` `will,`→`will,”`, `p0243` `death.`→`death.”`, `p0250` `on.”`→`on.`, `p0251` `but`→`“but`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, inspect, Drive cache, cover, prepare-draft) | 2026-12-16 | — | p0005–p0289 (285) | 7 Drive parts (`1OpTABQQ5y6-UW5U77zsqQE4HFe56nd7l`), 12 draft batches |
| Stage 2 (Pro direct draft) | 2026-12-16 | gemini-pro | p0005–p0289 (285) | 285/285 Pro direct (0 recitation blocks) |
| Stage 3 (Flash verify + blind Pro judge) | 2026-12-16 | gemini-flash / gemini-pro | p0005–p0289 (285) | 9 Flash edits (0 skipped); 7 blind Pro judge spots on 7 pp. (7 verified) |
| Stage 4 (spot-reads, `worddiff.py`, `preflight.py`, HTML check) | 2026-12-16 | — | p0005–p0289 (285) | 29 `[[corr]]` + 3 direct fixes; `worddiff.py` 0 dropped lines/words across 61,476 reading words; HTML verified; preflight PASS (0 waivers) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: lucy-gelding-slocom v1 — 0 to fix, 0 waived; to look at: hyphen-joins 5, quote-balance 4, rare-forms 1, serial-commas 1, missing-stop 10 — tools@4f27605d7 2026-12-16` | — | Ready to publish (61 reading divisions, 61,476 words, 29 `[[corr]]`) |
