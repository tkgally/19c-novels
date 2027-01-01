# The Loyalty of Langstreth: A Novel — John R. V. Gilliat (1892)

IA: `loyaltyoflangstr00gill` (Library of Congress; 286 leaves; 300 ppi).
Eligibility: re-checked 2027-01-01: English novel in one volume by John R. V. Gilliat (Chicago: Morrill, Higgins & Co.; copyright 1892; LC stamp Jan. 16, 1893). Not in `data/queue.json` duplicates or `rejected`. `check_duplicate.py` PASS: 0 matches ≥ 10.0% across 426 published novels (highest: `agnes-cheswick-haymond`, 0.02%, 4/22910 shared 8-word sequences).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, 0 to fix, 0 waived; epubcheck 0/0/0; ODT OK) | Next step: Publish (`tools/publish.py the-loyalty-of-langstreth-gilliat`).

## Page map
- `p0000` colour card (hidden)
- `p0001` front cover (grey cloth with gilt lettering; cropped to `images/cover.jpg`)
- `p0002` pastedown with LC stamp
- `p0003`–`p0004` blank endpapers/flyleaf
- `p0005` title page (unnumbered; LC copyright stamp Jan. 16, 1893, pencil marks `9646 Y`, `(1893)`)
- `p0006` copyright verso (`COPYRIGHT, 1892. MORRILL, HIGGINS & CO.`; printer `W. B. CONKEY COMPANY, CHICAGO`)
- `p0007` dedication (`To Hugh Weguelin and Albert Stopford, In Remembrance of Many Pleasant English Days. 1888—1892.`)
- `p0008` epigraph (from “*Notre Dame des Sept Douleurs.*”)
- `p0009`–`p0277` printed pp. 5–273 (Chapters I–XX; chapter openings at `p0009` Ch. I [p. 5], `p0023` Ch. II [p. 19], `p0036` Ch. III [p. 32], `p0048` Ch. IV [p. 44], `p0053` Ch. V [p. 49], `p0066` Ch. VI [p. 62, misprinted `VII.`], `p0085` Ch. VII [p. 81], `p0093` Ch. VIII [p. 89], `p0108` Ch. IX [p. 104], `p0122` Ch. X [p. 118], `p0139` Ch. XI [p. 135], `p0149` Ch. XII [p. 145], `p0171` Ch. XIII [p. 167], `p0188` Ch. XIV [p. 184], `p0195` Ch. XV [p. 191], `p0206` Ch. XVI [p. 202], `p0219` Ch. XVII [p. 215], `p0239` Ch. XVIII [p. 235], `p0251` Ch. XIX [p. 247], `p0265` Ch. XX [p. 261]; ends `THE END. / New York, 1892.` on p. 273)
- `p0278`–`p0283` blank endpapers (`p0282` has Bookkeeper deacidification sticker)
- `p0284` back cover (LC barcode)
- `p0285` colour card (hidden)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`) and 8 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0008`, `p0009`, `p0140`, `p0277`) inspected 2027-01-01; problems: none. Continuous pagination 5–273 verified in `scandata.xml` and contact sheets; no missing, duplicated, clipped, or torn leaves. No illustrations or ornaments.

## Decisions
- Year recorded as `1892` (copyright 1892 on verso, `New York, 1892.` at end; LC deposit stamp on title page is Jan. 16, 1893).
- Working pages cached in Google Drive folder `the-loyalty-of-langstreth-gilliat` (`1KQyt1X6Fo9Tpuv0XIEtvU1uU59WenUP9`), 7 zip parts.
- Cover cropped from full-colour `p0001` (`734×1000`, 161 KB).
- Confirmed printer’s error: `p0066` (printed p. 62) prints `CHAPTER VII.` instead of `CHAPTER VI.`, and `p0085` (printed p. 81) also prints `CHAPTER VII.` Corrected to `# Chapter [[corr VII|VI]].` on `p0066` and noted in `notes_on_text`.
- `keep_hyphens: ["p0063"]` for `self-denial` across `p0063`→`p0064`.
- Scan-verified 13 printer’s errors (14 `[[corr]]` markers): `p0043` (`firmiy`→`firmly`), `p0047` (`[[corr |”]]`), `p0066` (`VII`→`VI`), `p0074` (`[[corr |“]]`), `p0087` (`preplexed`→`perplexed`), `p0102` (`echoed.[[corr ”|]] [[corr |“]]Why,`), `p0122` (`‘`→`“`), `p0158` (`‘`→`“`), `p0167` (`[[corr |“]]`), `p0218` (`[[corr |“]]`), `p0231` (`[[corr |”]]`), `p0269` (`‘`→`“`), `p0275` (`pockct`→`pocket`).
- Kept printed forms: `p0165` (`silènce`), `p0181` (`saïd`), `p0261` (`‘chicest’`); `p0174`→`p0175` `Mrs. Flodden-Field` is normal prose (not a catchword).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2027-01-01 | Gemini Pro | 273 (`p0005`–`p0277`) | 11 batches, 0 recitation blocks; `normalize.py` changed 111 files |
| Verify | 2027-01-01 | Gemini Flash | 273 (`p0005`–`p0277`) | 11 batches, 7 corrections applied across 6 pages, 0 skipped; `normalize.py` 0 changed |
| Judge | 2027-01-01 | Gemini Pro (blind) | 4 spots / 4 pages | 2 `draft`, 2 `verified` (all `high`); `p0231` `<i>that!</i>` confirmed on scan |
| Worddiff | 2027-01-01 | — | 273 | `djvu=48325`, `ours=46550`, 0 dropped words/lines (17 flagged = running headers / cover / LC stamp OCR noise) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: the-loyalty-of-langstreth-gilliat v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, accents 10, rare-forms 1, serial-commas 2, catchwords 1 — tools@e5ab36037 2027-01-01` | — | First publication |
