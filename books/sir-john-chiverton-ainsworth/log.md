# Sir John Chiverton: A Romance — William Harrison Ainsworth (1826)

IA: `sirjohnchiverton00ains` (Harry Ransom Center, University of Texas at Austin; 338 leaves, 360 ppi, Wolff Collection `WOLFF 69`).
Eligibility: re-checked 2026-12-23: original English historical romance published anonymously in London by John Ebers in 1826 (single volume; William Harrison Ainsworth’s first novel, written in collaboration with John Partington Aston, both 1805–1882). Complete 360 ppi scan on IA (`sirjohnchiverton00ains_jp2.zip`). No free digital reading edition on Project Gutenberg, Standard Ebooks, Wikisource, or Faded Page; no post-1914 trade or scholarly print edition.

## Status
Stage reached: Ready to publish (`preflight.py` PASS, `0 to fix`, `0 waived`; `worddiff.py` 0 dropped; HTML rendered and visually verified) | Next step: `@coordinator` publish (`publish.py`, `carousel.py`, `metrics.md`, commit/push/deploy).

## Page map
- `p0000` colour card (hidden)
- `p0001` front cover (plain dark board, untitled)
- `p0002`–`p0004` front endpapers / blank flyleaves
- `p0005`–`p0006` synthetic Internet Archive digitization leaf (“Digitized by the Internet Archive in 2025”) and blank verso (excluded from transcription)
- `p0007` title page (`SIR JOHN CHIVERTON. / A ROMANCE. / She died before her time. WILLIAM AND MARGARET. / LONDON: JOHN EBERS, OLD BOND STREET. / MDCCCXXVI.`) — also source for `images/cover.jpg`
- `p0008` title-page verso (`SHACKELL, ARROWSMITH, AND HODGES, JOHNSON’S COURT.`)
- `p0009`–`p0011` Dedicatory Stanzas (`p0009` unnumbered [v], Stanza I; `p0010` p. vi, Stanzas II–III; `p0011` p. vii, Stanza IV)
- `p0012` blank verso [viii]
- `p0013` internal half-title (`SIR JOHN CHIVERTON.`, signature `B`, p. [1]; JSON only)
- `p0014` epigraph facing Chapter I (`Eustace.—Is that the merrie old hall?...` / `MERRIE DAIES, OR HIE AWAY FOR HULME HALL.`, p. [2])
- `p0015`–`p0059` Chapter I. The Hall. (`p0015` unnumbered p. [3] with drop-head title `SIR JOHN CHIVERTON.` + rule + signature `B 2`; `p0016`–`p0059` pp. 4–47)
- `p0060`–`p0091` Chapter II. The Physician. (pp. 48–79)
- `p0092`–`p0136` Chapter III. The Old Knight. (pp. 80–124)
- `p0137`–`p0211` Chapter IV. The Men of Death. (pp. 125–199)
- `p0212`–`p0250` Chapter V. [no chapter subtitle] (pp. 200–238)
- `p0251`–`p0286` Chapter VI. The Vaults. (pp. 239–274)
- `p0287`–`p0329` Chapter VII. The Bridal. (pp. 275–317, ending with `THE END.` on `p0329`; compositor folio misprint `290` for `297` on `p0309`; embedded two-stanza `SONG.` on `p0322` / p. 310)
- `p0330`–`p0335` blank back flyleaves / endpapers (pencil shelfmark `880/7` on `p0330`; auto-numbered 318–323 in IA scandata; excluded from transcription)
- `p0336` back cover
- `p0337` colour card (hidden)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`) visually inspected, pixel-extent height/margin scan run across all 338 leaves, and 21 full-size leaves inspected (`p0007`–`p0011`, `p0013`–`p0015`, `p0060`, `p0089`, `p0092`, `p0137`, `p0212`, `p0251`, `p0254`, `p0258`, `p0287`, `p0322`, `p0328`, `p0329`, `p0330`) on 2026-12-23; problems: none. Pagination runs continuously (`vi`–`vii`, `[1]`–`[3]`, `4`–`317`, with original folio typo `290` for `297` on `p0309`) with zero gaps, duplicates, torn corners, or clipped lines.

## Drive cache
Folder: `19C Novels / sir-john-chiverton-ainsworth` (`1jXHjBV_LHqNzdQpvvjZQqSsdhrkZigl1`), 7 parts (49.7 MB total, `pages-001.zip`–`pages-007.zip`, all uploaded 2026-12-23).

## Decisions
- Transcription range: `p0007-p0329` (323 leaves; 13 draft/verify batches of 25 pages). Excludes colour cards, untitled boards, blank endpapers, synthetic IA leaf `p0005`–`p0006`, and blank back flyleaves `p0330`–`p0335`.
- Cover image: `images/cover.jpg` (595×1000 px, JPEG q75) cropped from full-colour title page `p0007` (front board is plain and untitled). No illustrations, plates, head-pieces, or tail-pieces appear in the volume.
- Divisions: `p0007` (`titlepage`, including verso `p0008`), `p0009` (`front`, `reading: true`, `Dedicatory Stanzas`), `p0013` (`front`, `reading: false`, `Half-title`), `p0014` (`front`, `reading: true`, `Epigraph`), followed by Chapters I–VII (`p0015`–`p0329`).
- `keep_hyphens`: `["p0020"]` (`semi-|oval`, matching `semi-circular` on `p0045` and `p0301`).
- Judge & scan-crop verification: all 3 judge spots (`p0101`, `p0127`, `p0143`), `p0176` `[[cont]]` addition (verified flush-left continuation), `p0309` folio (`290` printed as-is), all 12 `quote-balance` spots, all 6 `misprints`/`rare-forms` spots, `p0014` `aketh`, `p0287` epigraph, and `p0308` checked on zoomed scan crops (`crop_spot.py`). Fixed 2 transcription errors (`p0127` removed spurious period before `——”` after medium-confidence judge error; `p0287` removed spurious italics on epigraph text) and centered Song stanza numbers `I.`/`II.` on `p0322` to match `p0322.jpg`. Marked 17 confirmed printer’s errors with `[[corr]]` (`p0014`, `p0018`, `p0041`, `p0066`, `p0118`, `p0147`, `p0155`, `p0231`, `p0238`, `p0239`, `p0241`, `p0242`, `p0270`, `p0281`, `p0282`, `p0284`, `p0287`). Kept authentic 1826 forms (`God’s santy`, `nighly`, `razing`, `shew`, `chesnut`, `banquetting-room`, `wainscotting`, `Jerubbäal`).
- Completeness & HTML inspection: `tools/worddiff.py` + full-body word-level diff against `sirjohnchiverton00ains_djvu.txt` confirmed 0 dropped lines or words. Visually inspected rendered HTML via headless Chrome screenshots (`index.html`, `01.html` title page, `02.html` Dedicatory Stanzas, `03.html` Epigraph, `04.html` Ch. I, `08.html` Ch. V, `10.html` Ch. VII + Song/`THE END.`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, QA, Drive cache, cover, prepare-draft) | 2026-12-23 | worker `chiverton` | `p0007-p0329` (323) | 7 Drive parts; 13 draft batches (`batch-01.md`..`batch-13.md`) |
| Stage 2 (Pro draft, check-draft, normalize, prepare-verify) | 2026-12-23 | Gemini Pro (`pro`) | `p0007-p0329` (323) | 323/323 direct, 0 recitation blocks; 211 normalized; 13 verify batches |
| Stage 3a (Flash verify, apply-verify, normalize, review) | 2026-12-23 | Gemini Flash (`flash`) | `p0007-p0329` (323) | 4 edits applied (3 punct, 1 `[[cont]]` on `p0176` confirmed on scan), 0 skipped |
| Stage 3b (blind Pro judge + crop verification) | 2026-12-23 | Gemini Pro (`pro`) + worker `chiverton` | 3 spots (3 pp.) + 23 crops | Judge 1 draft / 2 verified; crop check overrode `p0127` medium-conf period, fixed `p0287` epigraph italic, centered `p0322` Song numerals, added 17 `[[corr]]` |
| Stage 4 (worddiff, preflight, HTML visual inspection) | 2026-12-23 | worker `chiverton` | `p0007-p0329` (323) | `worddiff` 0 dropped; 50,239 reading words; `preflight` PASS (0 fix, 0 waived); 7 HTML screenshots visually verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | `preflight PASS: sir-john-chiverton-ainsworth v1 — 0 to fix, 0 waived; to look at: hyphen-joins 10, folios 2, rare-forms 3, serial-commas 3 — tools@f7b57e96c 2026-12-23` | periodic corpus audit | First publication (323 leaves, 50,239 words, 17 `[[corr]]`) |
