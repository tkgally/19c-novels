# Agnes Cheswick — Mrs. W. E. Haymond (1901)

IA: `agnescheswicknov00haym` (The Library of Congress; 138 leaves, 300 ppi).
Eligibility: re-checked 2027-01-01: English novel in one volume by Mrs. W. E. Haymond (New York: Isaac H. Blanchard Company, 1901; copyrighted 1901, LC deposit Jan. 13, 1902). Not in `books` or `rejected` under Haymond or alternate titles. `check_duplicate.py --ia agnescheswicknov00haym`: PASS (0 matches >= 10.0% across 421 published novels; highest: `mrs-greville-ursula`, 0.02% [4/23437 shared 8-word sequences]). No free digital reading edition or post-1914 print edition found.

## Status
Stage reached: Preflight PASS (ready to publish) | Next step: `@publisher` runs `tools/publish.py agnes-cheswick-haymond` and `tools/carousel.py add agnes-cheswick-haymond --kind title`.

## Page map
- `p0000` colour card (`addToAccessFormats="false"`, hidden)
- `p0001` front cover (dark cloth, LC barcode/call-number labels)
- `p0002`–`p0004` endpapers / blank flyleaves (LC pencil notation on `p0002`)
- `p0005` title page (unnumbered; also used for `images/cover.jpg`)
- `p0006` copyright page (unnumbered; LC stamp, copyright 1901, Blanchard Press mark cropped as `images/p0006-1.jpg`)
- `p0007`–`p0008` printed contents (unnumbered; Chapters I–XV on `p0007`, XVI–XXII on `p0008`)
- `p0009`–`p0132` text, printed pp. 5–128 (`printed_page = leaf - 4`), ending `(THE END)` on `p0132`
- Chapters: I `p0009` (p. 5), II `p0020` (p. 16), III `p0029` (p. 25), IV `p0032` (p. 28), V `p0037` (p. 33), VI `p0047` (p. 43), VII `p0055` (p. 51), VIII `p0061` (p. 57), IX `p0068` (p. 64), X `p0075` (p. 71), XI `p0078` (p. 74), XII `p0082` (p. 78), XIII `p0086` (p. 82), XIV `p0091` (p. 87), XV `p0094` (p. 90), XVI `p0097` (p. 93), XVII `p0101` (p. 97), XVIII `p0107` (p. 103), XIX `p0111` (p. 107), XX `p0115` (p. 111), XXI `p0120` (p. 116), XXII `p0127` (p. 123).
- `p0133`–`p0135` blank endpapers (LC date stamps `Jan. 14 1902` on `p0133`, `JAN 13 1902` on `p0134`)
- `p0136` back cover
- `p0137` colour card (`addToAccessFormats="false"`, hidden)

Scan check: all 4 contact sheets (`sheet-01.jpg`–`sheet-04.jpg`), adaptive PIL pixel-extent height scan across `p0009`–`p0135` (median ink span 1572 px; only `p0101` Ch. XVII opening and `p0134` blank endpaper flagged), and 13 full-size leaves (`p0001`, `p0005`–`p0009`, `p0040`, `p0075`, `p0101`, `p0127`, `p0132`–`p0134`) checked 2027-01-01; problems: none.

## Decisions
- `images/cover.jpg` extracted from `p0005` (title page, colour, 626×1000) because the front cover (`p0001`) has Library of Congress barcode and call-number stickers obscuring the cloth binding.
- `images/p0006-1.jpg` (191×234, greyscale) cropped for the Blanchard Press printer’s device on `p0006` and listed in `book.json` `ornaments`.
- `source.hidden_leaves` strictly from IA `_scandata.xml` `addToAccessFormats="false"`: `[0, 137]`.
- Draft range: `p0005-p0132` (128 leaves, 0 blank leaves).
- Removed duplicate `# Contents.` heading on `p0008` so both contents pages remain inside the `p0007` `contents` division (JSON only).
- Omitted drop-head book title `AGNES CHESWICK.` above `# Chapter I.` on `p0009`.
- `p0007` Contents prints `The First Bound, 74`; chapter heading on `p0078` prints `THE FIRST ROUND.` (kept as printed on `p0078`).
- Six printer’s errors marked `[[corr printed|corrected]]` after checking magnified scan crops: `p0012` `hostiie|hostile`, `p0022` `come|“come`, `p0030` `to-day.|to-day.”`, `p0035` `You|“You`, `p0036` `Miss|“Miss`, `p0100` `excitment|excitement`.
- `worddiff.py` (`p0`): `djvu=23561 ours=22918 flagged=4` — zero dropped lines or words (all 4 flags are LC stamps and OCR noise on `p0005`, `p0006`, and trailing endpaper garbage after `p0132`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2027-01-01 | gemini-pro | 128 (`p0005`–`p0132`) | 6 batches, 0 recitation blocks; `normalize.py`: 71 files changed |
| Verify | 2027-01-01 | gemini-flash | 128 (`p0005`–`p0132`) | 6 batches, 2 flags (`words: 2`), 0 unapplied, 0 `[[cont]]`, 0 markup |
| Judge | 2027-01-01 | gemini-pro | 2 spots on 2 pages | `{'verified': 2}`; `p0127` `Maybie` & `p0132` `(<sc>The End</sc>)` confirmed on crops |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: agnes-cheswick-haymond v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, contents 1, serial-commas 1 — tools@300d4ffbd 2027-01-01` | — | `epubcheck` 0/0/0, ODT OK, 6 `[[corr]]`, ~22,766 words |
