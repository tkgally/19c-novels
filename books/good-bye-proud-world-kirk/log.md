# Good-bye, Proud World — Ellen Olney Kirk (1903)

- **Slug:** `good-bye-proud-world-kirk`
- **IA identifier:** `goodbyeproudworl00kirk` (Boston Public Library, 386 leaves, 500 ppi)
- **Check duplicate:** PASS — 0 matches >= 10.0% across 441 published novels (highest: `marcia-kirk` at 0.11%, 99/86,196 shared 8-word sequences)
- **Hidden leaves (strictly `_scandata.xml` `addToAccessFormats="false"`):** `[0, 385]`

## Leaf / page map

| Leaves | Content | Transcribed? |
|---|---|---|
| `p0000` | Colour card (`hidden_leaves`) | no |
| `p0001` | Front cover (red cloth with gilt ornament; small white sticker over `E`/`O` of author name) | no (used for `images/cover.jpg`) |
| `p0002`–`p0003` | Houghton Mifflin library stamps / bookplate | no |
| `p0004`–`p0007` | Blank endpapers/flyleaves | no |
| `p0008` | Works by Ellen Olney Kirk (front list) | yes (`front`, `reading: false`) |
| `p0009` | Half-title (`GOOD-BYE, PROUD WORLD`) | yes (`front`, `reading: false`) |
| `p0010` | Blank verso | no |
| `p0011` | Title page (Riverside Press woodcut extracted as `images/p0011-1.jpg`) | yes (`titlepage`) |
| `p0012` | Copyright page (`Published September, 1903`) | yes |
| `p0013` | Dedication (`TO THE BELOVED MARIANA`) | yes (`dedication`) |
| `p0014` | Blank verso | no |
| `p0015`–`p0016` | Contents (printed pp. vii–viii) | yes (`contents`) |
| `p0017` | Part I half-title (`PART I / NEXT OF KIN`) | yes |
| `p0018` | Blank verso | no |
| `p0019`–`p0083` | Part I, Ch. I–IV (printed pp. 3–67) | yes |
| `p0084` | Blank verso | no |
| `p0085` | Part II half-title (`PART II / WINDYBANK`) | yes |
| `p0086` | Blank verso | no |
| `p0087`–`p0146` | Part II, Ch. V–IX (printed pp. 71–130) | yes |
| `p0147` | Part III half-title (`PART III / GAINING AND LOSING EDEN`) | yes |
| `p0148` | Blank verso | no |
| `p0149`–`p0317` | Part III, Ch. X–XX (printed pp. 133–301) | yes |
| `p0318` | Blank verso | no |
| `p0319` | Part IV half-title (`PART IV / AN INDIAN SUMMER IDYL`) | yes |
| `p0320` | Blank verso | no |
| `p0321`–`p0340` | Part IV, Ch. XXI (printed pp. 305–324) | yes |
| `p0341` | Part V half-title (`PART V / MEMENTO HORÆ`) | yes |
| `p0342` | Blank verso | no |
| `p0343`–`p0378` | Part V, Ch. XXII–XXIV (printed pp. 327–362, ends "the young moon was shining in the western sky.") | yes |
| `p0379` | Blank leaf | no |
| `p0380` | Colophon (The Riverside Press) | yes (`back`, `reading: false`) |
| `p0381` | Blank leaf | no |
| `p0382` | BPL barcode sticker | no |
| `p0383` | Blank leaf | no |
| `p0384` | Back cover | no |
| `p0385` | Colour card (`hidden_leaves`) | no |

## Transcribed range

`8,9,11-13,15-17,19-83,85,87-147,149-317,319,321-341,343-378,380` (363 leaves).

## Scan inspection

- Inspected all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`), adaptive ink-extent height scan across body leaves `p0019`–`p0378`, and full-size leaves `p0001`, `p0008`, `p0011`, `p0012`, `p0015`, `p0016`, `p0019`, `p0199`, `p0378`, `p0379`, `p0380`.
- Complete, sharp, readable scan; zero missing, damaged, or clipped pages.

## Transcription, verification, and preflight

- **Drive cache:** subfolder `good-bye-proud-world-kirk` (`1mboYynQr5Zj12hjAoK1ZYtaw8U4lhXiC`), 9 zip parts, 68.9 MB.
- **Draft (Pro):** 11 direct pages (`p0008`, `p0009`, `p0011`–`p0013`, `p0015`–`p0017`, `p0020`, `p0021`, `p0023`); 4/7 body probe pages (`p0019`, `p0022`, `p0024`, `p0025`) triggered automated recitation filter. Switched remaining 352 pages to `ocr_fallback.py` (parallel Tesseract OCR + Gemini Pro JSONL corrections). 9 skipped patches resolved (`p0022` `any-\nthing`, `p0059` `portitres`→`portières`, `p0111` `Lover-\ning`, `p0085` blank line aligned); 1,236 + 2 + 7 soft line breaks unwrapped across prose and `[[cont]]` paragraphs. `check-draft`: 363/363 complete.
- **Verify (Flash):** 363/363 pages, 65 corrections applied, 0 skipped, `missing=[]`; `normalize.py`: 0 files changed. `review.py`: `changes by kind: {'words': 9, 'markup': 55, 'punctuation': 1}`, 10 spots on 6 pages (`p0052`, `p0154`, `p0155`, `p0156`, `p0170`, `p0293`), 0 `[[cont]]` unjudged, 1 inline markup unjudged (`p0064`).
- **Blind judge (Pro):** 10 spots on 6 pages: `{'draft': 3, 'verified': 7}`.
- **Magnified scan-crop checks:**
  - `p0052`: printed `said Vivian.` (judge right; kept `Vivian.`).
  - `p0064`: printed roman `“The public taste!”` (removed erroneous `<i>` added by Flash).
  - `p0170`: dust speck between `degrees` and `the` (removed stray period -> `degrees the`).
  - `p0293`: printed `curiosity get-` / `ing` across line break (marked `[[corr geting|getting]]`).
  - `p0327`: printed comma `ask his help,` (fixed `help. and` -> `help, and`).
  - `p0031`: printed `blank bag pad` (kept as printed).
  - `p0061`: printed faint comma `when she would, turn, look at` (kept as printed).
  - `p0275`: printed comma `ravine,”` (kept as printed).
  - `p0151`: `one-sided` kept hyphenated via `keep_hyphens: ["p0151"]`.
- **Blank versos:** Added 10 `[[page ?]]\n\n[[blank]]` files (`p0010`, `p0014`, `p0018`, `p0084`, `p0086`, `p0148`, `p0318`, `p0320`, `p0342`, `p0379`).
- **Worddiff:** `djvu=86815 ours=84375 flagged=37` — 0 dropped lines or sentences (all 37 flags are running heads, OCR noise on blank/title pages, or BPL library stamp).
- **Preflight stamp:** `preflight PASS: good-bye-proud-world-kirk v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, accents 1, serial-commas 4, catchwords 3 — tools@7bd7271ab 2027-01-02`
  - `epubcheck`: 0 fatals / 0 errors / 0 warnings; `odt`: LibreOffice PDF conversion OK.
  - Note on observe items: 6 `hyphen-joins` checked (all ordinary closed compounds; `p0151` `one-sided` in `keep_hyphens`); `accents` (`p0311` `vis-à-vis`); `catchwords` (all 3 are dialogue repetitions across page breaks: `p0032→p0033`, `p0230→p0231`, `p0295→p0296`).
