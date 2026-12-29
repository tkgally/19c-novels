# His Prison Bars; and The Way of Escape — Alphonso A. Hopkins (1874)

IA: `hisprisonbarsway00hopk` (The Library of Congress; 272 leaves, 300 ppi).
Eligibility: re-checked 2026-12-29: original English temperance novel (Rochester, N.Y.: Rural Home Publishing Co.; New York: Hurd and Houghton, 1874, 1 vol., 256 pp.). Complete LC scan with `_jp2.zip` (272 leaves, `hidden_leaves` strictly `[0, 271]` color cards with `addToAccessFormats="false"`, numbered pp. 10–256 with 0 scandata gaps). Not in Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, or UPenn Online Books Page. Only Forgotten Books / HardPress POD scan replicas found online; no post-1914 trade or scholarly print edition. Author Alphonso Alva Hopkins (1843–1918), pre-1914 publication satisfies Rule 5.

## Status
Stage reached: preflight PASS | Next step: verifier review and publish

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (blank cloth board, no title)
- `p0002`–`p0006`: blank endpaper and flyleaves
- `p0007`: title page (`cover.jpg` source; LC copyright stamp 1874, penciled `[1875].`)
- `p0008`: copyright verso (`Entered, according to Act of Congress, in the year 1874...`; Riverside, Cambridge imprint)
- `p0009`: dedication (`To One Whom a Few of Us Know as Geraldine`)
- `p0010`: blank verso (`[[blank]]`)
- `p0011`: Prefatory (p. [v])
- `p0012`: blank verso (`[[blank]]`)
- `p0013`–`p0014`: Contents (pp. [vii]–viii, Chapters I–L)
- `p0015`: Chapter I opening (p. [9], drop-head title omitted)
- `p0016`–`p0262`: body text, pp. 10–256 (Chapters I–L, ending cleanly on p. 256)
- `p0263`: advertisement (*The American Rural Home*)
- `p0264`: advertisement (*Asleep in the Sanctum, and Other Poems*)
- `p0265`–`p0269`: blank flyleaves/endpapers
- `p0270`: back cover (LC barcode)
- `p0271`: colour card (`hidden_leaves`)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), pixel-extent height check across all 272 leaves (only `p0000`, `p0271` dimension outliers; only blank `p0267` short ink-span outlier), and 16 full-size leaves (`p0001`, `p0007`, `p0008`, `p0009`, `p0011`, `p0013`, `p0014`, `p0015`, `p0040`, `p0077`, `p0140`, `p0185`, `p0220`, `p0262`, `p0263`, `p0264`) checked 2026-12-29; problems: none.

## Decisions
- `images/cover.jpg` cropped from full-colour title page `p0007` (610×1000, 42 KB) because front cloth board `p0001` has no printed title (carousel kind: `title`).
- Transcribe range: `p0007`–`p0264` (258 leaf files total; `p0010` and `p0012` are internal blank versos marked `[[blank]]`).
- No illustrations or decorative head-pieces/tail-pieces present.
- Imprint has no printed year on the title page; `year` set to `1874` from the copyright verso (`p0008`) and LC stamp.
- `keep_hyphens: ["p0108"]` for `play-spell` (hyphenated on `p0065` and `p0157`).
- Drive cache uploaded: 7 zip parts in dedicated subfolder `his-prison-bars-hopkins` (`1EPkP_TlAyHMrLbDBFsyHSt3Bryp7diV7`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft (direct) | 2026-12-29 | Gemini Pro | 10 | `p0007`–`p0010`, `p0012`–`p0015`, `p0017`, `p0019`; fast-bailed on recitation blocks at `p0011`, `p0016`, `p0018`, `p0020`, `p0021` |
| Draft (OCR fallback) | 2026-12-29 | Tesseract + Gemini Pro | 248 | `p0011`, `p0016`, `p0018`, `p0020`–`p0264`; 0 blocked, 0 skipped patches |
| Second pass | 2026-12-29 | Gemini Flash | 258 | 44 corrections applied, 0 skipped, 0 length outliers |
| Blind judge | 2026-12-29 | Gemini Pro | 6 (7 spots) | `{'verified': 6, 'draft': 1}`; 3 `medium` report spots (`p0008`, `p0053`, `p0060`) confirmed on magnified crops (`p0053` broken-arch `m` in `homes`; `p0060` speck not comma after `FRIEND`) |
| Spot & observe-list checks | 2026-12-29 | main worker | — | Removed spurious `[[cont]]` on `p0169`, `p0191`, `p0192` (all indented paragraphs); kept `<blockquote>` tags around letters; fixed `p0032`/`p0036` possessive `’s` inside `<sc>`; omitted repeated drop-head title on `p0015`; confirmed `p0163` broken comma (`Chickahominy, they`); kept `p0032` dialect `amazin’`; confirmed `p0078` 3\|2 verse join; added 3 `[[corr]]` (`p0049` stray `”`, `p0172` missing `“`, `p0179` `ooking`→`looking`). |
| Worddiff | 2026-12-29 | `worddiff.py` | 258 | `djvu=71529 ours=69628 flagged=11` — all cover/running-header/endpaper OCR noise; 0 dropped body lines. |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-29 | `preflight PASS: his-prison-bars-hopkins v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, verse-joins 1, rare-forms 1, serial-commas 4, missing-stop 11 — tools@7f6d7e163 2026-12-29` | — | EPUBCheck 0/0/0, LibreOffice ODT OK |
