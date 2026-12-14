# Ernest Carroll: Or, Artist-Life in Italy — Henry Greenough (1858)

IA: `ernestcarrollora00gree` (The Library of Congress; 366 leaves, 300 ppi).
Eligibility: re-checked 2026-12-05:
- Rule 1: complete, crisp single-volume LOC scan (`_jp2.zip`, 366 images). Every printed page from title page through p. 344 (Note) is present, sharp, and unclipped; zero missing, duplicated, or obscured leaves.
- Rule 2: original novel in English, 1858 (`1700 <= year <= 1913`). Front title page (`p0007`) is dated `M DCCC LVIII.` (“Author’s Edition”); original tinted paper wrapper bound at rear (`p0351`) is dated `M DCCC LIX.`.
- Rule 3: no digital reading edition found on Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, Online Books Page, Wright American Fiction, CWW, or quoted-phrase Google searches (`"Count Poignard" "Ernest Carroll"`, `"leaving Count Poignard and his associates masters of the field"` → 0 hits).
- Rule 4: no post-1914 non-POD print edition found (only 1858–1859 Ticknor & Fields printings and POD scan reprints).
- Rule 5: Henry Greenough (1807–1883), published before 1914.

## Status
Stage reached: Stage 5 complete (`preflight PASS`, blind sampled audit 29/30 [97%], all 4 rear-wrapper punctuation items fixed, built HTML preview verified) | Next step: Publication (`tools/publish.py ernest-carroll-greenough` + `tools/carousel.py add ernest-carroll-greenough --kind cover`).

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: modern library front cover (untitled green-grey cloth)
- `p0002`–`p0003`: Library of Congress patterned endpapers
- `p0004`–`p0006`: blank front flyleaves
- `p0007`: Title page (`ERNEST CARROLL, OR ARTIST-LIFE IN ITALY. A NOVEL. IN THREE PARTS. BOSTON: TICKNOR AND FIELDS. M DCCC LVIII.`, unnumbered [i]; library pencil attribution and perforated stamp omitted)
- `p0008`: Title page verso (`AUTHOR’S EDITION.` / `RIVERSIDE, CAMBRIDGE: STEREOTYPED AND PRINTED BY H. O. HOUGHTON AND COMPANY.`, unnumbered [ii]; library gift stamp omitted)
- `p0009`–`p0010`: Contents (pp. [iii]–iv)
- `p0011`–`p0012`: Preface (pp. [5]–6, signed `Athenæum Club, London, July 1, 1858.`)
- `p0013`: Part I half-title (`PART I. / VENICE.`, unnumbered [7])
- `p0014`: blank ([8])
- `p0015`–`p0098`: Part I body, pp. [9]–92 (offset +6: leaf = page + 6)
  - `p0015` (p. [9]): Ch. I, The Art Student in Venice (has drop-head title above Chapter I)
  - `p0024` (p. 18): Ch. II, Palazzo Zerlinski
  - `p0038` (p. 32): Ch. III, The Portrait
  - `p0067` (p. 61): Ch. IV, The Secret Chamber
  - `p0084` (p. 78): Ch. V, The Denouèment
- `p0099`: Part II half-title (`PART II. / LIFE IN FLORENCE.`, unnumbered [93])
- `p0100`: blank ([94])
- `p0101`–`p0234`: Part II body, pp. [95]–228
  - `p0101` (p. [95]): Ch. I, Caffé Doney
  - `p0129` (p. 123): Ch. II, The Academy
  - `p0144` (p. 138): Ch. III, Allston
  - `p0172` (p. 166): Ch. IV, A Challenge
  - `p0187` (p. 181): Ch. V, An Apology
  - `p0199` (p. 193): Ch. VI, The Man of Feeling and Humor
  - `p0213` (p. 207): Ch. VII, Art Gossip
- `p0235`: Part III half-title (`PART III. / AUSTRIA AND ITALY IN 1847–8.`, unnumbered [229])
- `p0236`: blank ([230])
- `p0237`–`p0348`: Part III body, pp. [231]–342
  - `p0237` (p. [231]): Ch. I, Vienna
  - `p0249` (p. 243): Ch. II, Life at Graefenberg
  - `p0273` (p. 267): Ch. III, A Literary Marchesa
  - `p0288` (p. 282): Ch. IV, Regeneration of Italy
  - `p0318` (p. 312): Ch. V, Vienna Revisited
  - `p0340` (p. 334): Ch. VI, Conclusion (ends p. 342)
- `p0349`–`p0350`: Note, pp. [343]–344 (referenced by footnote on p. 15 / `p0021`)
- `p0351`–`p0354`: Original Ticknor & Fields printed paper wrapper bound in at the rear:
  - `p0351`: Front paper wrapper (`ERNEST CARROLL, OR ARTIST-LIFE IN ITALY. A NOVEL. IN THREE PARTS. BOSTON: TICKNOR AND FIELDS. M DCCC LIX.`, red letterpress on taupe rag paper with Greek-key corner borders)
  - `p0352`: Inside front wrapper (blank; library stamps `RD 146`, `LB Fe '07`)
  - `p0353`: Inside back wrapper (blank)
  - `p0354`: Back paper wrapper (Ticknor & Fields advertisement for the Household Edition of the Waverley Novels)
- `p0355`–`p0361`: blank rear flyleaves
- `p0362`–`p0363`: Library of Congress patterned rear endpapers (with preservation/binding stamps)
- `p0364`: modern library back cover (with LOC barcode)
- `p0365`: colour card (`hidden_leaves`)

Scan check: all 10 contact sheets (`sheet-01.jpg`–`sheet-10.jpg`) and 16 full-size leaves (`p0007`, `p0008`, `p0009`, `p0010`, `p0011`, `p0012`, `p0013`, `p0015`, `p0099`, `p0169`, `p0201`, `p0235`, `p0285`, `p0348`, `p0349`, `p0350`, `p0351`, `p0352`, `p0353`, `p0354`) checked 2026-12-05; problems: none.

## Decisions
- **Cover image (`images/cover.jpg`):** cropped from the clean original 1859 publisher’s front paper wrapper (`p0351`, full color, unclipped Greek-key corners, 562×1000 px, 54 KB) rather than the front title page (`p0007`), which has heavy library pencil writing (“By Horatio (or Henry?) Greenough”) and a perforated library stamp.
- **Publication year:** `1858`, following the front title page (`p0007`, `M DCCC LVIII.`, “Author’s Edition”) and Preface (`July 1, 1858`). The 1859 paper wrapper bound at the back (`p0351`–`p0354`) is transcribed in `back` / `advertisements` (`reading: false`) and noted in `notes_on_text`.
- **Transcribe range:** `p0007`–`p0354` (348 leaves; leaves `p0000`–`p0006` and `p0355`–`p0365` are colour cards, library boards, endpapers, and blank flyleaves).
- **Illustrations/ornaments:** none in the text (only plain printer’s rules); `images/cover.jpg` is the sole image file.
- **Chapter openings:** printed with initial capital + true small capitals (e.g. `T<sc>he</sc>` on `p0015`, `A<sc>n</sc>` on `p0011` and `p0349`).
- **Drive cache:** uploaded 9 zip parts (`pages-001.zip`–`pages-009.zip`, 366 leaves + `leaves.json`) into subfolder `ernest-carroll-greenough` (`1jkRBZll_VH-gEKgOh-vvhVtqiyDeKhxJ`) under “19C Novels”.
- **Page-break hyphens kept (`keep_hyphens`):** `p0266` (`dinner-table`, consistent with `dinner-time`, `side-table`, `centre-table`) and `p0350` (`life-like`, consistent with `life-size`, `home-like`, `owl-like`, `gypsy-like`).
- **Printer’s errors (`[[corr]]`, 10 total):** 8 quotation-mark errors caught by `quote-balance` and verified on scan crops (`p0092`, `p0094`, `p0125`, `p0147`, `p0153`, `p0178`, `p0310`, `p0321`), 1 missing paragraph-end period (`p0333` `them`→`them.`), and 1 dropped letter on the rear Waverley ad (`p0354` `th`→`the`). All 9 `[[supplied]]` marks are on the binder-trimmed right edge of the rear 1859 wrapper ad (`p0354`, `reading: false`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-05 | Gemini Pro | 348 (`p0007`–`p0354`) | 348/348 complete, 0 recitation blocks, 0 `〓`; `normalize.py` updated 159 files; early `worddiff.py` clean (21 flagged runs all noise/running heads/drop-head/Waverley OCR; 0 dropped lines). |
| Verify | 2026-12-05 | Gemini Flash | 348 (`p0007`–`p0354`) | 348/348 applied, 6 corrections, 0 skipped, 0 length outliers, 0 `[[cont]]` changes. All 4 unjudged edits checked on crops: `p0247` (para split) and `p0269` (`<i>pizzant;</i>`) confirmed; `p0354` false italics on `Now Ready` and `Volumes in Press.` reverted. |
| Judge | 2026-12-05 | Gemini Pro (blind) | 2 (`p0129`, `p0354`) | 2 spots on 2 pages: `{'verified': 2}` (`p0129` `F–I–G` en-dashes and `p0354` `P<sc>rinted by</sc>` both confirmed on crops); 0 items in `judge/report.txt`. |
| Stage 4 checks | 2026-12-05 | Main session (crops) | Full book | `worddiff.py` 0 dropped lines across 63,637 words; all `preflight.py` observe lists checked on magnified crops (8 quote `[[corr]]` added, existing `p0333`/`p0354` `[[corr]]` verified, all Italian/French accents verified verbatim as printed); spot-read front matter (`p0007`–`p0013`), footnotes (`p0021`, `p0054`, `p0169`, `p0201`–`p0202`), all verse/sonnets (`p0067`, `p0071`, `p0126`–`p0128`, `p0202`–`p0203`, `p0238`, `p0290`), Note (`p0349`–`p0350`), and 1859 wrapper (`p0351`, `p0354`); fixed `AUTHOR’S EDITION.` caps (`p0008`), `To Tim.` title & sonnet-separator `[[break]]` (`p0202`). |
| Audit | 2026-12-05 | Gemini Pro (blind) | 6 (`p0044`, `p0139`, `p0149`, `p0161`, `p0231`, `p0354`) | 29/30 planted errors found (97%: capital 5/5, dropped word 6/6, letter 6/6, modernized 1/1, punctuation 5/6, real word 6/6); 0 real errors on all 5 body prose pages; 4 candidates on rear 1859 wrapper ad `p0354` (`reading: false`) verified on 4x crops and fixed (1 period `Count Robert of Paris.` + 3 binder-trimmed edge commas `[[supplied ,]]`). |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-05 | `preflight PASS: ernest-carroll-greenough v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, quote-balance 8, contents 1, accents 11, rare-forms 8, serial-commas 3 — tools@d4c0db08 2026-12-05` | 6 pp, 29/30 (97%), 4 real errors (all minor punctuation on rear wrapper ad `p0354`), 4 fixed | `epubcheck` 0/0/0, LibreOffice ODT OK; built HTML preview inspected (`index.html`, title page, Part I, Ch. VI sonnets + continued footnote, Note). Ready to publish. |
| 2 | 2026-12-14 | `preflight PASS: ernest-carroll-greenough v2 — 0 to fix, 0 waived; to look at: hyphen-joins 8, quote-balance 8, contents 1, accents 11, rare-forms 2, serial-commas 3 — tools@e4fbc3ace 2026-12-14` | Quality audit #10 (`data/audits.json`) | Quality audit #10 (`audit-010`): moved printed italic question mark inside italics `<i>Specola?</i>` on `p0212` (p. 206). |
