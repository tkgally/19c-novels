# Prophet’s Landing — Edwin Asa Dix (1907)

IA: `prophetslandingn00dixe` (Boston Public Library; 274 leaves in `_jp2.zip` / `_scandata.xml`, 500 ppi; New York: Charles Scribner’s Sons, April 1907, printed by the De Vinne Press).
Eligibility: checked 2026-12-14: original English novel by Edwin Asa Dix (1860–1911), first published April 1907 (Rule 2 & Rule 5 met); complete 500 ppi BPL scan with `_jp2.zip` (Rule 1 met); not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, or Penn Online Books Page, and no post-1914 trade/scholarly print edition or free digital reading text found (Rules 3 & 4 met).

## Status
Stage reached: Published v1 (2026-12-14) | Next step: none.

## Page map
- `p0000`: dark/delete card (`hidden_leaves: [0, 269, 270, 271, 272, 273]`)
- `p0001`: olive-green cloth front cover with river/hill landscape illustration and gold lettering (`images/cover.jpg`)
- `p0002`: Boston Public Library bookplate on inside front board (excluded)
- `p0003`–`p0004`: blank front flyleaves (excluded)
- `p0005`–`p0006`: first half-title (`PROPHET’S LANDING`) + blank verso
- `p0007`–`p0008`: title page (`PROPHET’S LANDING / A Novel / BY / EDWIN ASA DIX … / NEW YORK / CHARLES SCRIBNER’S SONS / 1907`) + copyright verso (`Copyright, 1907, by Edwin Asa Dix / Published April, 1907 / THE DE VINNE PRESS`, with pencilled BPL call number `*PZ3 .D641Pr` ignored)
- `p0009`–`p0010`: printed `CONTENTS` (Ch. I–XIX, pp. 3–241) + blank verso
- `p0011`–`p0012`: second half-title (`PROPHET’S LANDING`) + blank verso
- `p0013`–`p0264`: body text pp. `3`–`254` (constant offset `leaf - page = 10`, all 19 chapters continuous, ending `THE END` on `p0264` / p. 254):
  - Ch. I (`The Rigor of the Game`): `p0013`–`p0030` (pp. 3–20)
  - Ch. II (`The Landing`): `p0031`–`p0040` (pp. 21–30)
  - Ch. III (`On the Point`): `p0041`–`p0048` (pp. 31–38)
  - Ch. IV (`Footlights`): `p0049`–`p0064` (pp. 39–54; boxed Programme Part I & II on `p0050`–`p0051` dated November 26, 1874; inline sheet music on `p0056` / p. 46 cropped as `images/p0056-1.jpg`; footnote on `p0057` / p. 47)
  - Ch. V (`Branching Out`): `p0065`–`p0076` (pp. 55–66)
  - Ch. VI (`Love in Idleness`): `p0077`–`p0087` (pp. 67–77)
  - Ch. VII (`The Law of Contract`): `p0088`–`p0102` (pp. 78–92)
  - Ch. VIII (`New and Old Roads`): `p0103`–`p0120` (pp. 93–110)
  - Ch. IX (`Links and Chains`): `p0121`–`p0131` (pp. 111–121)
  - Ch. X (`By the Gray River`): `p0132`–`p0144` (pp. 122–134)
  - Ch. XI (`Hallowe’en`): `p0145`–`p0157` (pp. 135–147)
  - Ch. XII (`Poison Ivy`): `p0158`–`p0168` (pp. 148–158)
  - Ch. XIII (`Stress and Storm`): `p0169`–`p0186` (pp. 159–176)
  - Ch. XIV (`Stocks in Trade`): `p0187`–`p0205` (pp. 177–195)
  - Ch. XV (`Home Truths`): `p0206`–`p0215` (pp. 196–205)
  - Ch. XVI (`The Gage of Battle`): `p0216`–`p0225` (pp. 206–215)
  - Ch. XVII (`“Out of the Mouths of Babes”`): `p0226`–`p0238` (pp. 216–228)
  - Ch. XVIII (`The Prophet Speaks`): `p0239`–`p0250` (pp. 229–240)
  - Ch. XIX (`Two in Council`): `p0251`–`p0264` (pp. 241–254, ends `THE END`)
- `p0265`: blank rear flyleaf (excluded)
- `p0266`: BPL barcode sticker on rear flyleaf (excluded)
- `p0267`–`p0269`: blank rear endpapers / inside back board (`p0269` hidden)
- `p0270`–`p0273`: back cover, colour cards, white cards (all hidden)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), full Pillow pixel-extent/ink-height/dark-area scan across all 274 leaves, `_scandata.xml`, and 19 full-size leaves (`p0001`, `p0005`, `p0007`, `p0008`, `p0009`, `p0011`, `p0013`, `p0022`, `p0049`, `p0050`, `p0051`, `p0056`, `p0057`, `p0132`, `p0153`, `p0185`, `p0251`, `p0260`, `p0264`) checked 2026-12-14; problems: none (0 missing, 0 duplicated, 0 clipped, 0 torn corners, 0 internal `Delete` leaves; continuous printed pagination pp. 3–254).

## Decisions
- Front cover `p0001` (olive-green cloth with landscape illustration and crisp gold title/author) cropped cleanly inside the hinge to `images/cover.jpg` (641×1000, 152 KB).
- Inline piano sheet music on `p0056` (p. 46, opening bars of “My Grandfather’s Clock”) cropped cleanly in greyscale to `images/p0056-1.jpg` (1000×586, 78 KB); no other illustrations or decorative ornaments in book.
- Chapter openings use a drop initial followed by FULL CAPITALS (`JOEL HARNEY’S`, `IT`, `GEORGE BURROUGHS`, `THE`), transcribed in full capitals per `notes/lessons.md`.
- Note on period: Chapter IV programme (`p0050`, p. 40) is explicitly dated `Thursday Evening, November 26, 1874`; setting period set to `1870s`.
- Transcribe `p0005`–`p0264` (260 leaves, including 3 internal blank versos `p0006`, `p0010`, `p0012`).
- Drive cache uploaded to folder `1Y6fOE_F92JAwH9ORxTD1CjZZcxuuZ77I` (`prophets-landing-dix`, 8 zip parts).
- `keep_hyphens`: `["p0221"]` (`speech-makin’`). Kept `sub-contract` on `p0089` matching mid-line `sub-contractors`/`sub-contracts` on `p0094`.
- Restored spaced two-word dialect forms over-closed by `normalize.py`: `Ef ’s` (`p0054`), `know ’s` (`p0090` ×2), `say ’s` (`p0194`), `to ’ve` (`p0196` ×2, `p0223`).
- Nine printer’s errors confirmed on zoomed crops/scans and marked `[[corr]]`: `p0054` (`cannonnaded`→`cannonaded`), `p0055` (`”`→`“`), `p0073` (`’`→`”`), `p0083` (`Maybe`→`“Maybe`), `p0102` (`about`→`“about`), `p0117` (`‘`→`“`), `p0151` (`mine.`→`mine,`), `p0217` (`could.`→`could`), `p0228` (`influences.`→`influences,`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Scan check & prep | 2026-12-14 | book5-dix | 274 leaves (7 sheets + 19 full) | 0 gaps, 0 defects; Drive folder `1Y6fOE_F92JAwH9ORxTD1CjZZcxuuZ77I` (8 parts); `cover.jpg` & `p0056-1.jpg` cropped and verified; 11 Pro draft batches prepared (`p0005`–`p0264`) |
| Draft | 2026-12-14 | Gemini Pro | 36 direct (`p0005`–`p0040`) + 224 `ocr_fallback.py` (`p0041`–`p0264`) | Fixed 5 skipped `.corr` patches on 4 pp (`p0105`, `p0122`, `p0152`, `p0196`) against `.raw.txt` + scans → 0 skipped; `check-draft` 260/260 complete; normalized clean; 11 Flash verify batches prepared |
| Verify | 2026-12-14 | Gemini Flash | 260 (`11` batches) | 9 corrections applied (`2` markup, `7` punctuation), `0` skipped; `p0056` `[[cont]]` confirmed on scan; `p0055` wrong-direction quote marked `[[corr ”|“]]` |
| Judge | 2026-12-14 | Gemini Pro (blind) | 7 spots on 7 pp | `6` verified / `1` draft (`p0089` low-sure `subcontract` overridden to `sub-contract` matching `p0094`; `p0151`/`p0217`/`p0228` printed periods confirmed on zoomed crops and marked `[[corr]]`) |
| Spot checks & worddiff | 2026-12-14 | book5-dix | `worddiff.py` + 1-to-1 word diff (47,274 words) + crops + spot-reads | 0 dropped lines/words; restored 7 spaced dialect `’s`/`’ve` forms; added `[[cont]]` on `p0243`; 9 `[[corr]]` total; Python-only `preflight.py` `0 to fix, 0 waived` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-14 | `preflight PASS: prophets-landing-dix v1 — 0 to fix, 0 waived; to look at: hyphen-joins 10, quote-balance 1, verse-joins 1, rare-forms 4, serial-commas 2, catchwords 1 — tools@ef3980e66 2026-12-14` | — (periodic corpus audit) | First publication (160th novel; 260 transcribed leaves, 47,410 reading words, 36 Pro direct + 224 `ocr_fallback.py`, 9 `[[corr]]`, inline sheet music `p0056-1.jpg`, rendered HTML inspected). |
