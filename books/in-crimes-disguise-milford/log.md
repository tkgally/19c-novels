# In Crime’s Disguise: A Novel — Fred C. Milford (1890)

IA: `incrimesdisguise00milf` (University of Toronto / Thomas Fisher Rare Book Library; 234 leaves, 360 ppi).
Eligibility: checked 2026-12-08 (recorded in `data/queue.json`): complete 1-volume 360 ppi University of Toronto scan on IA (`_jp2.zip`, `_scandata.xml`, `_djvu.txt`; London: Trischler and Company, 1890, Fifth Thousand); original 1890 English crime/mystery novel; not in PG, Standard Ebooks, Wikisource, Faded Page, CWW, OBP, or Google quoted-phrase search; no post-1914 non-POD print edition; published before 1914.

## Status
Stage reached: Published v1 (2026-12-08) | Next step: none

## Page map
- `p0000` colour card (hidden, omitted)
- `p0001` front pictorial colour wrapper cover (“IN CRIME’S DISGUISE / BY F. C. MILFORD. / TRISCHLER AND CO., LONDON”, source for `images/cover.jpg`; omitted from text pages)
- `p0002`–`p0004` inside front wrapper & inserted front commercial ad leaf (Beecham’s Pills with U of T stamp, Blenkiron’s British Argosy Braces, Whelpton’s Pills; omitted from text pages)
- `p0005` half-title (“IN CRIME’S DISGUISE.” with handwritten Victorian library pencil note at top, `[1]`; `front`, `reading: false`)
- `p0006` half-title verso commercial ads (Hayman’s Balsam, Matthews’s Fuller’s Earth, etc., `[2]`; `advertisements`, `reading: false`)
- `p0007` title page (“FIFTH THOUSAND. / IN CRIME’S DISGUISE. / A Novel. / BY / FRED. C. MILFORD, ... / LONDON: / TRISCHLER AND COMPANY, / 18, NEW BRIDGE STREET, E.C. / 1890.”, `[3]`; `titlepage`)
- `p0008` title verso commercial ad (“Cream of Magnolia”, John Steedman, `[4]`; `advertisements`, `reading: false`)
- `p0009` Contents (`[5]`; `contents`)
- `p0010` Contents verso publisher’s ad (F. C. Burnand, *A New Light Thrown Across the Keep-it-Quite Darkest Africa*, Trischler and Co.’s, `[6]`; `advertisements`, `reading: false`)
- `p0011` Introductory (author’s 1-page introduction/dedication, `[7]`; `preface`)
- `p0012` Introductory verso commercial ads (Vogt’s New Perfumes, The Aurophone, `[8]`; `advertisements`, `reading: false`)
- `p0013`–`p0053` Part I.—The Crime—1875, Chapters I–III, pp. `[9]`–`49` (signature `B` on `p0013`; `p0013` = Ch. I, `p0027` = Ch. II, `p0043` = Ch. III)
- `p0054` blank verso (`[50]`)
- `p0055` Part II half-title (“PART II. / IN ITS DISGUISE—1885.”, `[51]`; `part`)
- `p0056` blank verso (`[52]`)
- `p0057`–`p0228` Part II.—In Its Disguise—1885, Chapters I–XI, pp. `53`–`224`, ending “THE END.” and printer’s imprint (“W. WILFRED HEAD & MARK, PRINTERS, FLEET LANE, OLD BAILEY, E.C.”) plus manuscript date “Stirling, December 1894—” on `p0228` (`p0057` = Ch. I, `p0072` = Ch. II, `p0091` = Ch. III, `p0104` = Ch. IV, `p0123` = Ch. V, `p0136` = Ch. VI, `p0150` = Ch. VII, `p0169` = Ch. VIII, `p0180` = Ch. IX, `p0204` = Ch. X, `p0224` = Ch. XI)
- `p0229`–`p0231` rear commercial advertisements (Izod’s Patent Corsets, Keating’s Powder, Oetzmann & Co. furniture; unnumbered in print, labeled 225–227 in IA scandata; `advertisements`, `reading: false`)
- `p0232` outer back wrapper (Pears’ Soap ad; omitted)
- `p0233` colour card (hidden, omitted)

Scan check: all 6 contact sheets (`sheet-01.jpg`..`sheet-06.jpg`), full PIL pixel-extent/corner-darkness/width scan across all 216 body leaves (`p0013`–`p0228`), and 20 full-size leaves (`p0001`, `p0005`, `p0007`, `p0008`, `p0009`, `p0010`, `p0011`, `p0012`, `p0013`, `p0053`, `p0055`, `p0057`, `p0059`, `p0104`, `p0113`, `p0180`, `p0228`, `p0229`, `p0230`, `p0231`) checked 2026-12-08; problems: none. Continuous printed pagination `[9]`–`224` (with blank versos `[50]` and `[52]` flanking Part II half-title `[51]`), zero missing, duplicated, clipped, torn, or illegible leaves. Note: IA `scandata.xml` mislabels `p0013` (Ch. I opening) as `Title`; the actual title page is `p0007`.

## Decisions
- Transcribe contiguous book block `p0005`–`p0231` (227 leaves): gathering A (`p0005`–`p0012`: half-title, title page, contents, Introductory, and interspersed verso ads), narrative (`p0013`–`p0228`), and rear ad leaves (`p0229`–`p0231`). Exclude colour cards (`p0000`, `p0233`), outer wrappers (`p0001`, `p0232`), and front wrapper/inserted ads before the half-title (`p0002`–`p0004`).
- `images/cover.jpg` cropped from full-size colour front pictorial wrapper `p0001` (crisp red display title “IN CRIME’S DISGUISE / BY F. C. MILFORD.” and colour sea-boat illustration). No illustrations or decorative ornaments occur in the novel text (`p0007`–`p0228`).
- Omit handwritten reader/librarian notes (`p0005` pencil note, `p0228` “Stirling, December 1894—”), running headers, drop-head title above Part I on `p0013`, commercial-advertisement engravings on non-reading leaves, and bottom printer’s signatures (`B`, `C`, etc.).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-08 | Gemini Pro + `ocr_fallback.py` | 227 (`p0005`–`p0231`) | 220 Pro direct + 7 `ocr_fallback.py` (`p0223`–`p0229` after recitation blocks on `p0223`–`p0224`, 0 skipped patches); `check-draft` 227/227; normalized (92 files) |
| Verify | 2026-12-08 | Gemini Flash (`flash`, 10 batches) | 227 (`p0005`–`p0231`) | `27` corrections applied (`0` skipped); `4` unjudged inline-markup edits verified on scans (`p0101` reverted to roman `the`; `p0113`, `p0147`, `p0228` kept) |
| Judge | 2026-12-08 | Gemini Pro (`pro`, blind) | 4 pp (`5` spots) | `p0006`, `p0007` (×2), `p0017`, `p0034`; Stage 4 full-scan inspection standardized uniform small-size capitals on `p0007` |
| Structure & verification | 2026-12-08 | Coordinator + worker | 227 | `worddiff.py` across 45,333 reading words confirmed `0` dropped lines/words; `8` crop-verified `[[corr]]` marks; `2` `keep_hyphens` (`p0028`, `p0034`); `18` reading divisions; rendered HTML verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-08 | `preflight PASS: in-crimes-disguise-milford v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, accents 3, rare-forms 3, serial-commas 2 — tools@d91e9727 2026-12-08` | Corpus sampled audits (`data/audits.json`) | First publication (97th published novel). |
