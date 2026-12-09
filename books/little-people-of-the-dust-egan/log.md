# Little People of the Dust — Joseph Burke Egan (1913)

IA: `littlepeopleofdu00egan` (The Library of Congress; 308 leaves, 300 ppi, `_jp2.zip`).
Eligibility: re-checked 2026-12-09: English novel published in 1913 (Boston/New York/Chicago, The Pilgrim Press; copyright 1913 by Luther H. Cary, printed by The Plimpton Press, Norwood, Mass.; author Joseph Burke Egan, 1879–1952). Not in Project Gutenberg (`pg_catalog.csv`), Standard Ebooks, Wikisource (`en.wikisource.org` API), Faded Page, Online Books Page (curated), or Google quoted-phrase searches (`"They obeyed at once and the man and the woman faced each other in silence"`). No post-1914 trade or scholarly print edition found (checked Open Library and Google). Complete Library of Congress scan with `_jp2.zip`.

## Status
Stage reached: Stage 4 QA complete (magnified crop verification, full-volume `_djvu.txt` worddiff, `book.json` finalized, HTML preview verified, pure-Python preflight 0 to fix) | Next step: full `preflight.py` (with `epubcheck` + LibreOffice ODT) and `publish.py` by `@coordinator`.

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (dark green cloth, gilded `LITTLE PEOPLE OF THE DUST` / `JOSEPH BURKE EGAN`, tinted campfire pastedown) → `images/cover.jpg`
- `p0002`: inside front cover (Library of Congress bookplate: `Class PZ3 / Book .E2797`)
- `p0003`–`p0004`: blank front endpapers
- `p0005`: first half-title (*Little People of the Dust*, italic)
- `p0006`: blank verso
- `p0007`: blank back of frontispiece
- `p0008`: frontispiece (`JIMMIE PULLED OUT THE PEARLS AND HELD THEM UP JOYFULLY`, signed `Grace Hackett`) → `images/p0008-1.jpg`
- `p0009`: title page (`Little People / of the Dust / A NOVEL / BY / JOSEPH BURKE EGAN / [Pilgrim Press ship emblem] / THE PILGRIM PRESS / BOSTON NEW YORK CHICAGO`) → ornament `images/p0009-1.jpg`
- `p0010`: copyright verso (`COPYRIGHT, 1913 / BY LUTHER H. CARY` and `THE · PLIMPTON · PRESS / NORWOOD · MASS · U · S · A`, plus LoC pencil/stamp markings)
- `p0011`: dedication (`TO / MY WIFE / WHOSE LIFE HAS BEEN MY / INSPIRATION`)
- `p0012`: blank verso
- `p0013`: `ILLUSTRATIONS` (Frontispiece; facing p. 86; facing p. 128)
- `p0014`: blank verso
- `p0015`: second half-title (`Little People of the Dust`, roman, printed p. `[1]`)
- `p0016`: blank verso (`[2]`)
- `p0017`–`p0100`: body pp. 3–86 (`printed = leaf - 14`): Ch. I `p0017` (p. 3), Ch. II `p0029` (p. 15), Ch. III `p0039` (p. 25), Ch. IV `p0052` (p. 38), Ch. V `p0064` (p. 50), Ch. VI `p0076` (p. 62), Ch. VII `p0090` (p. 76)
- `p0101`: tipped-in tinted illustration plate facing p. 86 (`“HE DIDN’T GIVE ME NOTHIN’, HE JUST PUT THESE FRECKLES ON MY FACE AND PRETTY NEAR RUINED ME”`, signed Grace Hackett) → `images/p0101-1.jpg`
- `p0102`: blank back of plate
- `p0103`–`p0144`: body pp. 87–128 (`printed = leaf - 16`): Ch. VIII `p0106` (p. 90), Ch. IX `p0116` (p. 100), Ch. X `p0126` (p. 110), Ch. XI `p0137` (p. 121)
- `p0145`: tipped-in tinted illustration plate facing p. 128 (`“NOW YOU JES’ WATCH THAT SPRING AND SEE WHAT HAPPENS”`, signed `Grace Hackett`) → `images/p0145-1.jpg`
- `p0146`: blank back of plate
- `p0147`–`p0302`: body pp. 129–284 (`printed = leaf - 18`): Ch. XII `p0151` (p. 133), Ch. XIII `p0163` (p. 145), Ch. XIV `p0175` (p. 157), Ch. XV `p0186` (p. 168), Ch. XVI `p0196` (p. 178), Ch. XVII `p0205` (p. 187), Ch. XVIII `p0214` (p. 196), Ch. XIX `p0227` (p. 209), Ch. XX `p0240` (p. 222), Ch. XXI `p0254` (p. 236), Ch. XXII `p0265` (p. 247), Ch. XXIII `p0278` (p. 260), Ch. XXIV `p0287` (p. 269), Ch. XXV `p0296` (p. 278), `THE END` on `p0302` (p. 284)
- `p0303`: blank verso
- `p0304`–`p0305`: blank rear endpapers
- `p0306`: back cover with Library of Congress barcode
- `p0307`: colour card (`hidden_leaves`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), 18 full-size leaves (`p0001`, `p0005`, `p0008`–`p0011`, `p0013`, `p0015`, `p0017`, `p0052`, `p0101`, `p0102`, `p0145`, `p0146`, `p0200`, `p0254`, `p0295`, `p0302`), and a pixel-extent / text-height scan across all 282 body text leaves checked 2026-12-09; problems: none. Printed pagination runs continuously from p. 3 (`p0017`) through p. 284 (`p0302`, `THE END`) with zero missing, duplicated, torn, clipped, or illegible leaves (`scandata.xml` misnumbers the two tipped-in plate pairs and trailing blanks up to 287, so its apparent jumps at `p0103` and `p0147` are purely metadata artifacts).

## Decisions
- Cover image (`images/cover.jpg`, 662×1000 px) cropped from full-size colour front cover (`p0001`), where the gilded title and author and campfire pastedown are crisp and clearly readable.
- All three two-colour tinted illustrations by Grace Hackett cropped in colour excluding printed captions (`images/p0008-1.jpg` 811×1000 px, `images/p0101-1.jpg` 659×1000 px, `images/p0145-1.jpg` 808×1000 px); Pilgrim Press title-page emblem cropped in greyscale as ornament (`images/p0009-1.jpg` 403×600 px). All 5 verified visually with `view_file` and passed `crop_image.within_limits`.
- Drive cache uploaded to subfolder `little-people-of-the-dust-egan` (`1I976toIISRikW3UAQ5ZvOKAIWVJi0Lq1`, 9 zip parts, 69.1 MB).
- Transcription range set to `p0005-p0302` (298 leaves, 12 draft batches of 25), excluding colour cards, boards/bookplate, and blank front/rear endpapers.
- Note for Stages 2–4: (1) Every chapter opens with a 2-line drop initial followed by FULL CAPITALS for the rest of the first word (`THE`, `DURING`, etc. — transcribe in full capitals, not `<sc>`). (2) `p0017` has drop-head title `LITTLE PEOPLE OF / THE DUST` above `CHAPTER I`. (3) Plate captions on `p0101` and `p0145` print `AND` (and comma after `NOTHIN’` on `p0101`) whereas `ILLUSTRATIONS` on `p0013` prints `an’` (and period after `nothin’.`) — transcribe each leaf faithfully as printed. (4) Heavy colloquial American dialect (`an’`, `jes’`, `’em`, `a-goin’`, `nothin’`, `’cause`, etc.) throughout dialogue — preserve faithfully.
- Stage 4 magnified scan-crop QA (`qa-dust`, 2026-12-09):
  - Fixed 5 transcription errors directly on magnified crops: `p0061` (`frowsy` → `frowzy`), `p0144` (`They’re` → `They’s`), `p0171` (`orchads` → `orchards`), `p0183` (restored `[[cont]]` where line 1 is unindented continuation of Black Peter’s monologue from `p0182`), `p0259` (`condemnned` → `condemned`; judge misread single `n` as `nn`).
  - Marked 8 confirmed 1913 printer’s errors with `[[corr printed|corrected]]`: `p0148` (`beauty.”` → `beauty.`), `p0152` (`tell.` → `tell.”`), `p0171` (`cream—“` → `cream—” “`), `p0189` (`blossons` → `blossoms`), `p0246` (`yum!’` → `yum!’”`), `p0267` (`month` → `mouth`), `p0272` (`understand.` → `understand.”`), `p0275` (`’an` → `an’`).
  - Confirmed verbatim on scans: `p0099` (`“Tain’t blue,”`), `p0301` (`old desert again. The Beaver Creek desert, I mean?”`), `p0239` (`may His judgment`), all 3 unsettled `hyphen-joins` (`p0048` `addressing`, `p0134` `excursions`, `p0198` `seventeen` — no `keep_hyphens` needed), and all 27 `rare-forms` dialect/prose forms.
  - Fixed priest’s surname in `book.json` summary (`Father Gillis` → `Father Gillin`, 61 occurrences in text). Verified front matter (`p0005`, `p0008`, `p0009`, `p0010`, `p0011`, `p0013`, `p0015`), plates and continuations (`p0100`/`p0101`/`p0103`, `p0144`/`p0145`/`p0147`), `p0302`, and rendered HTML preview (27 reading HTML files, title page + frontispiece + dedication + Ch. I–XXV, seamless plate joins, verified `hidden_leaves: [0, 307]` IA leaf URLs).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, inspect, cache, crops, draft prep) | 2026-12-09 | prep-dust | p0000–p0307 (prep p0005–p0302) | 308 leaves, 9 Drive parts (`1I976toIISRikW3UAQ5ZvOKAIWVJi0Lq1`), 5 crops verified, 12 draft batches |
| Stage 4 (QA, crop verification, `worddiff`, `book.json`, HTML preview, pure-Python preflight) | 2026-12-09 | qa-dust | p0005–p0302 (298 leaves) | `worddiff.py`: 0 dropped lines/words (59,641 words); 5 transcription fixes, 8 `[[corr]]` marked; pure-Python preflight `0 to fix, 0 waived` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-09 | preflight PASS: little-people-of-the-dust-egan v1 — 0 to fix, 0 waived — tools@33f5a9f5 2026-12-09 | corpus audits | First publication (113th novel; 3 colour plates by Grace Hackett) |
