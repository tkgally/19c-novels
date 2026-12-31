# The King of the Peak — William Bennet (1823)

IA: `kingofpeakromanc00benn` (Vol. I, 366 leaves), `kingofpeakromanc00benn_0` (Vol. II, 428 leaves), `kingofpeakromanc00benn_1` (Vol. III, 392 leaves); Harry Ransom Center, University of Texas at Austin. Total: 1,186 leaves.

## Status
Stage reached: **Preflight PASS** (ready to publish) | Next step: `@coordinator` publish (`publish.py king-of-the-peak-bennet`).

## Page map

### Volume I (`kingofpeakromanc00benn`, offset 0, `p0000`–`p0365`, 366 leaves)
- `hidden_leaves` (strictly from IA `_scandata.xml` `addToAccessFormats="false"`): `[0, 365]`
- `p0000`: colour card (hidden)
- `p0001`: front cover (plain dark leather/cloth; skipped)
- `p0002`: front flyleaf with ms. notes ("3 vols", "William Bennet"; skipped)
- `p0003`–`p0005`: blank endpapers (skipped)
- `p0006`: IA digitization leaf (skipped)
- `p0007`: Volume I title page (draft; also used as `images/cover.jpg`)
- `p0008`: blank verso of title page (`[[blank]]`)
- `p0009`–`p0021`: Dedication to the Mayor of Liverpool, signed "LEE GIBBONS.", pp. [iii]–xvi (draft)
- `p0022`: blank verso after Dedication (`[[blank]]`)
- `p0023`–`p0355`: text, pp. [1]–333, Ch. I–XV, ends "END OF THE FIRST VOLUME." (draft)
- `p0356`: printer's colophon ("London: Printed by A. & R. Spottiswoode, New-Street-Square.") (draft; `reading: false`)
- `p0357`–`p0358`: publisher's advertisements ("POPULAR NOVELS, April, 1823."; skipped)
- `p0359`–`p0363`: blank endpapers (skipped)
- `p0364`: back cover (skipped)
- `p0365`: colour card (hidden)

### Volume II (`kingofpeakromanc00benn_0`, offset 1000, `p1000`–`p1427`, 428 leaves)
- `hidden_leaves` (strictly from IA `_scandata.xml` `addToAccessFormats="false"`): `[0, 427]`
- `p1000`: colour card (hidden)
- `p1001`: front cover (plain; skipped)
- `p1002`–`p1005`: blank endpapers (skipped)
- `p1006`: IA digitization leaf (skipped)
- `p1007`: Volume II title page (draft; `reading: false`)
- `p1008`: blank verso of title page (`[[blank]]`)
- `p1009`–`p1420`: text, pp. [1]–412, Ch. I–XV, ends "END OF THE SECOND VOLUME." + Spottiswoode imprint (draft)
- `p1421`–`p1425`: blank endpapers (skipped)
- `p1426`: back cover (skipped)
- `p1427`: colour card (hidden)

### Volume III (`kingofpeakromanc00benn_1`, offset 2000, `p2000`–`p2391`, 392 leaves)
- `hidden_leaves` (strictly from IA `_scandata.xml` `addToAccessFormats="false"`): `[0, 391]`
- `p2000`: colour card (hidden)
- `p2001`: front cover (plain; skipped)
- `p2002`–`p2005`: blank endpapers (skipped)
- `p2006`: IA digitization leaf (skipped)
- `p2007`: Volume III title page (draft; `reading: false`)
- `p2008`: blank verso of title page (`[[blank]]`)
- `p2009`–`p2384`: text, pp. [1]–376, Ch. I–XV, ends "THE END." + Spottiswoode imprint (draft)
- `p2385`–`p2389`: blank endpapers (skipped)
- `p2390`: back cover (skipped)
- `p2391`: colour card (hidden)

Scan check: all 30 contact sheets (`sheet-01.jpg`–`sheet-30.jpg`), pure-PIL geometry/ink-height scan across all 1,186 leaves, and 17 full-size leaves checked 2026-12-31. Problems: **none** (zero missing, duplicated, torn, or clipped leaves; zero numeric jumps in IA `_scandata.xml`).

## Typographical observations
- No long `ſ` (modern round `s` throughout); no printed catchwords.
- Printer's signatures and drop-head running titles (`THE KING OF THE PEAK.` above `CHAPTER I.`) omitted.
- Blackletter `A Romance.` on all three title pages.
- Period spellings retained: `surprize`, `enquiries`, `fœtus`, `scite`, `Hospi’ler’s`, `familiarised`, `cloke`.
- Wide pre-punctuation spacing normalized per `notes/style.md`.
- Epigraphs at chapter openings, embedded verse, and footnotes (some spanning pages, e.g., `p1105`→`p1106`).
- Handwritten owner inscriptions on title pages / Vol. II–III Ch. I heads and pencilled `Wm Bennet` ignored.
- Minor rubbing/smudging on `p2009` (still legible).
- Zero plates or illustrations; plain cover so `images/cover.jpg` uses full-size colour Vol. I title page (`p0007`, 562×1000 px, 45 KB).

## Decisions
- Published anonymously ("By the Author of 'The Cavalier,' &c."), Dedication signed pseudonymously "LEE GIBBONS."; author is William Bennet.
- Drafted `p0356` (Vol. I printer's colophon, `reading: false`); skipped `p0357`–`p0358` (publisher's advertisements).
- 16 unmistakable printer's errors marked `[[corr printed|corrected]]` after magnified scan-crop verification:
  `p0018` `bnt`→`but`, `p0045` `bnt`→`but`, `p0122` `esape`→`escape`, `p0152` `instanatneous`→`instantaneous`, `p0257` stray `.` removed, `p0291` `faternal`→`fraternal`, `p1054` `speakng`→`speaking`, `p1064` `“`→`”`, `p1090` `advantge`→`advantage`, `p1126` `“`→`”`, `p1255` `consqeuent`→`consequent`, `p1272` `ntending`→`intending`, `p1368` `precints`→`precincts`, `p2038` `domesties`→`domestics`, `p2158` `conntenance`→`countenance`, `p2377` `motionles`→`motionless`.
- `p2297` `Thóu` confirmed printed with acute accent for emphasis (retained). `p0236` `Εις` confirmed without breathing mark (retained). `p1276` `d—d` confirmed single em-dash (retained). `p1033` `condition.”` confirmed no trailing apostrophe. `p0191` `〓faith,` resolved to `’faith,`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-31 | gemini-pro | 1,138 (+4 `[[blank]]`) | 46 batches, 0 recitation blocks; 773 normalized |
| Verify | 2026-12-31 | gemini-flash | 1,142 | 46 batches, 25 corrections applied, 0 skipped, 1 normalized |
| Judge | 2026-12-31 | gemini-pro | 20 spots / 20 pp. | `{'draft': 11, 'verified': 9}`; 0 normalized |
| Scan/worddiff/preflight | 2026-12-31 | main (`book-king`) | 1,142 | 0 dropped lines across all 3 vols; 16 `[[corr]]`; 0 waivers; Drive `11jSTGuH84GSG2tinoEL6hHIZVcdmeiLC` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-31 | `preflight PASS: king-of-the-peak-bennet v1 — 0 to fix, 0 waived; to look at: hyphen-joins 19, joins 1, folios 2, quote-balance 29, verse-joins 6, accents 4, rare-forms 19, serial-commas 2 — tools@ec6895f7c 2026-12-31` | — | Ready to publish |
