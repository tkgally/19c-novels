# Wooing and Warring in the Wilderness: A Story of Canetuckey — Charles D. Kirk (1860)

IA: wooingwarringinw00kirkuoft (Robarts - University of Toronto; 304 leaves, `0001`–`0305` with `0301` absent). Note: `_scandata.xml` is malformed/absent on IA; all 8 contact sheets and full-size samples inspected carefully.
Eligibility: queued by coordinator.

## Status
Stage reached: Stage 4 complete (`preflight PASS`, 0 to fix, 0 waived) | Next step: publish by `@coordinator`.

## Page map
- `p0001`: plain dark cloth library rebinding cover (no title)
- `p0002`: blank endpaper
- `p0003`: IA/Microsoft digitization notice (2007)
- `p0004`–`p0006`: blank leaves
- `p0007`: Title page ("A STORY OF CANETUCKEY. / WOOING AND WARRING / IN THE WILDERNESS. / BY / CHAS. D. KIRK / (SE DE KAY). / ... / NEW YORK: / DERBY & JACKSON, PUBLISHERS. / LOUISVILLE, KY.: F. A. CRUMP. / 1860.") — used for `images/cover.jpg`
- `p0008`: Copyright notice (1860, Chas. D. Kirk, District of Kentucky), stereotyper (W. H. Tinson) and printers (Geo. Russell & Co.), library call no. and University of Toronto stamp
- `p0009`: Dedication ("TO / MY MOTHER ... C. D. K.")
- `p0010`: blank
- `p0011`: Preface ("TO THE READER.", dated "LOUISVILLE, February, 1860.")
- `p0012`: blank
- `p0013`: Contents (printed p. ix; Chapters I–XX)
- `p0014`: Contents continued (printed p. x; Chapters XXI–XLII)
- `p0015`–`p0292`: Main body, printed pp. 11–288 (`printed = leaf - 4`; continuous, 278 pages, Chapters I–XLII; Chapter XLII ends `THE END.` on `p0292`/p. 288; p. 234 misnumbered `334`)
  - `p0210` (p. 206): Geometric right-angle diagram (B—A, A—C, dotted D...C) — cropped to `images/p0210-1.jpg`
- `p0293`: blank
- `p0294`: Knox College Toronto library stamp (`049000-3`)
- `p0295`–`p0297`: blank
- `p0298`: Binding stamp (`BINDING SECT. OCT 9 1973`)
- `p0299`: blank
- `p0300`: University of Toronto Library card pocket
- (`p0301`: absent in IA `_jp2.zip`, between library pocket and colour cards)
- `p0302`–`p0303`: colour calibration cards
- `p0304`–`p0305`: blank

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), pure-PIL pixel-extent height scan (all 304 images h=1800, w=1067–1145, 0 dimension outliers; short ink-span pages are chapter openings/endings), and full-size inspection of `p0001`, `p0007`, `p0008`, `p0009`, `p0011`, `p0013`, `p0014`, `p0015`, `p0040`, `p0075`, `p0110`, `p0116`, `p0145`, `p0180`, `p0210`, `p0211`, `p0212`, `p0215`, `p0250`, `p0275`, `p0292` checked 2026-12-30. Problems: none in printed text; all printed pages 11–288 continuously present. Only `p0301` is absent in the IA zip (after the end of the text, between library pocket and colour cards).

## Decisions
- `images/cover.jpg` cropped from `p0007` (title page) because `p0001` is a plain dark cloth rebinding cover with no title.
- `images/p0210-1.jpg` (renamed from `fig_p0210.jpg` in Stage 4) cropped from `p0210` (p. 206) with `--gray --max 800` for the geometric diagram in Ch. XXXIV ("The Water-Wizard and His Philosophy").
- Drive cache uploaded to folder `1ElZGFJCEy7lQIxfARHzVJCkHILjFF4zA` (8 parts, 58.1 MB, including `ia_metadata.json` and `_djvu.txt`).
- Draft range: `p0007-p0292` (286 leaves -> 12 batches in `draft/batches/batch-01.md`..`batch-12.md`; includes 2 blank versos `p0010`, `p0012`).
- Stage 4 structure: `divisions` = `titlepage` (`p0007`), `dedication` (`p0009`), `preface` (`p0011`, "To the Reader"), `contents` (`p0013`, `reading: false`). Repeating drop-head `WOOING AND WARRING.` removed from `p0015.txt`. `keep_hyphens: ["p0016", "p0072"]` (`ill-bode`, `life-blood`).
- Stage 4 spot/crop checks:
  - `p0024` judge spot (`D<sc>obson hardy</sc>`): confirmed drop cap + small caps.
  - `p0251` (`[[cont]]`): removed (`He pointed it out` is a new paragraph after `p0250`'s period).
  - `p0133` (mid-page `[[cont]]` after centered Greek quote) and `p0280` (top-of-page `[[cont]]` after `<verse>`): removed.
  - 20 `[[corr]]` markers applied after verifying on scans: `p0061` (`comfortaable`, `familes`), `p0063` (`ad`→`had`), `p0073` (`hav-`→`having`), `p0075` (`whc`→`who`), `p0076` (`composnre`), `p0108` (`etymologist?”`→`etymologist?`), `p0150` (`wearinees`), `p0152` (`where`→`were`), `p0173` (`deilbe-`→`delibe-`), `p0183` (`longer.”`→`longer.`), `p0206` (`ali`→`all`), `p0234` (`must must`→`must`), `p0237` (`opportuuity`, `negiigent`), `p0249` (`unfortnate`), `p0252` (`disovered`), `p0270` (`fce`→`foe`), `p0277` (`sucsuccesses`), `p0287` (`epithalmium`).
  - Retained as printed (non-errors/variants/dialect/Latin/French/verse): `p0026` (`plyed`), `p0084` (`rapin`), `p0137` (`duced`), `p0164` (`sating His`), `p0200` (`straggles`), `p0226` (`talc`, `blende`), `p0238` (misnumbered folio `334`), `p0263` (`sometin`), `p0279` (`traine`), `p0281` (`gossippers`), `p0291` (`deorum`).
- Worddiff (`p0` vs `wooingwarringinw00kirkuoft_djvu.txt`): `djvu=52405 ours=50715 flagged=45` — all 45 flags are running headers, Knox College Toronto library stamps, or end-matter library card text; 0 dropped lines.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-30 | — | 304 fetched, 286 drafted | Drive cache uploaded (8 parts); cover + diagram cropped; 12 draft batches prepared |
| Stage 4 finalize | 2026-12-30 | — | 286 | Crop checks, 20 `[[corr]]` markers, `fig_p0210.jpg` → `p0210-1.jpg`, `book.json` completed, worddiff clean, `preflight PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: wooing-and-warring-in-the-wilderness-kirk v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, joins 1, folios 2, quote-balance 1, openings 1, accents 1, rare-forms 9, missing-stop 1 — tools@9a8d6fd19 2026-12-30` | — | 286 pages, ~52,066 raw words, 20 `[[corr]]`, `epubcheck` 0/0/0, ODT OK |
