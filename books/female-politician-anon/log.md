# The Female Politician: or, The Statesman Unmask’d — Anonymous (1733)

IA: `bim_eighteenth-century_the-female-politician-o_author-of-the-prude_1733` (Internet Archive / Harvard College Library microfilm; 103 leaves, 800 ppi).
Drive cache: folder `female-politician-anon` (`1vAKLPqq-UU-udfUCzdHn3HDq-rFnfGX8`), 4 parts (27.2 MB).
Eligibility: 1733 English novel (“By the Author of The Prude”), complete 800 ppi scan with `_jp2.zip`, no free digital reading edition, no post-1914 non-POD print edition.

## Status
Stage reached: Stage 4 QA complete (Python preflight checks clean: 0 to fix, 0 waived; all judge/Flash/OOV/f↔s/rare-form/worddiff spots verified on zoomed crops; HTML preview compiled and inspected) | Next step: `@coordinator` serialized `tools/preflight.py` (with `epubcheck` + LibreOffice ODT) and publication (`tools/publish.py female-politician-anon`).

## Page map
- `p0000` half-title (*THE Female Politician: OR THE STATESMAN Unmask’d. A NOVEL.*, typographic fleuron bands top and bottom; omit manuscript shelfmarks at top right)
- `p0001` blank verso (`[[blank]]`)
- `p0002` title page (*THE Female Politician: OR THE STATESMAN UNMASK’D. A NOVEL. By the Author of THE PRUDE.*, 4-line epigraph from Dryden and 4-line epigraph from *Hudibras*, `LONDON: Printed for S. HUDDLESTONE, at the Bible and Crown in St. Martin’s-Court, near Leicester-Fields; and sold by J. WILFORD, behind the Chapter-House near St. Paul’s. [Price 1s. 6d.]`; omit pencilled `[1733]` at bottom)
- `p0003` blank verso (Harvard College Library Dexter Fund stamp `June 5, 1925` and pencil shelfmarks only — omit stamps/annotations, transcribe `[[blank]]`)
- `p0004`–`p0006` Dedication (*TO THE RIGHT HONOURABLE THE Countess of Cardigan.*, 3 unnumbered pages; decorative woodcut eagle/floral headpiece `p0004-1.jpg` and framed initial `I` on `p0004`; running head `DEDICATION.` on `p0005`–`p0006`; signed `The AUTHOR.`)
- `p0007` blank verso (`[[blank]]`)
- `p0008`–`p0011` *A LETTER From a Gentleman to the Bookseller, upon his desiring his Opinion of the Copy.* (4 pages, unnumbered `[i]` on `p0008`, printed `[ ii ]`–`[ iv ]` on `p0009`–`p0011`; decorative woodcut framed medallion headpiece `p0008-1.jpg` and framed initial `I` on `p0008`; decorative woodcut floral bouquet tailpiece `p0011-1.jpg` on `p0011`; body text set in italic with proper names in roman; unsigned)
- `p0012`–`p0101` *The Female Politician* body text, printed pp. [1]–90 (continuous pagination `leaf_num - 11` across all 90 pages, no chapter divisions; decorative woodcut floral scrollwork headpiece `p0012-1.jpg` and framed initial `M` on `p0012`, signature `B`; inset letters on `p0029`–`p0031` [*Beaufly to Flavia*] and `p0070` [*Bellmont to Amiana*]; running head `The FEMALE POLITICIAN.`; ends p. 90 / `p0101` with `F I N I S.` and decorative woodcut urn/cornucopias tailpiece `p0101-1.jpg`)
- `p0102` blank trailing rear verso (excluded from transcription range)

Scan check: all 3 contact sheets (`sheet-01.jpg`–`sheet-03.jpg`), interior pixel-extent height/width check across all 103 leaves (widths 1043–1084 px; body `p0013`–`p0100` median text width 0.647, text height 0.784, zero outliers), and 20 full-size leaves (`p0000`, `p0002`–`p0006`, `p0008`–`p0012`, `p0014`, `p0026`, `p0030`, `p0052`, `p0069`–`p0070`, `p0084`, `p0100`–`p0102`) checked 2026-12-08; hidden leaves in `scandata.xml`: none (`[]`); problems: none (printed pagination runs continuously `[i]`–`[iv]` and `[1]`–`90` ending with `FINIS.`, zero missing, duplicated, torn, clipped, or illegible leaves; slight ink smudges on `p0052` are completely legible).

## Decisions
- Cover image (`images/cover.jpg`, 541×1000, 95 KB): cropped from full-res `p0002.jpg` (1733 title page, `--gray --max 1000`).
- Decorative woodcut headpieces and tailpieces cropped from full-res leaves (`--gray --max 600`) and listed in `book.json` `ornaments` (descriptive alt text set on all five `[[image: …]]` tags):
  - `images/p0004-1.jpg` (600×185, 32 KB) — eagle and floral scrolls headpiece opening Dedication.
  - `images/p0008-1.jpg` (600×199, 33 KB) — framed medallion and floral scrolls headpiece opening *A Letter from a Gentleman to the Bookseller*.
  - `images/p0011-1.jpg` (600×545, 73 KB) — floral bouquet tailpiece closing *A Letter from a Gentleman to the Bookseller*.
  - `images/p0012-1.jpg` (600×223, 38 KB) — floral scrollwork and urn headpiece opening *The Female Politician*.
  - `images/p0101-1.jpg` (600×450, 48 KB) — urn and floral cornucopias tailpiece below `FINIS.`.
- Typographic fleuron bands on `p0000` half-title are treated as printer’s rules rather than separate image crops; `p0000`–`p0001` half-title is transcribed in full and marked `"reading": false` (JSON only).
- Transcribed range: `p0000`–`p0101` (102 leaves, 5 draft batches at `--batch-size 25`; trailing blank rear leaf `p0102` omitted).
- Main division heading on `p0012`: kept `# The <i>Female Politician.</i>` directly below ornament `p0012-1.jpg`, matching `constant-lovers-costeker` and `book.json` `divisions` title `"The Female Politician"`.
- Judge and Flash verification on zoomed crops:
  - Confirmed 8 of 10 judge decisions (`p0012`, `p0036` #2 `time`, `p0060` #1–#4 semicolons, `p0067` `When I reflected`, `p0074` `Amiana;`) and the 1 unjudged Flash edit (`p0045` roman `Favourite`).
  - Overrode 2 judge errors on zoomed crops: `p0036` #1 `overtaking them.` → `overtaking them:` (clear colon on scan; judge had guessed `.` at medium confidence) and `p0075` #1 `’Tho’` → `Tho’` (no leading apostrophe on scan; Flash was right).
- Front matter and inset-letter spot-reads (`p0000`–`p0012`, `p0029`–`p0031`, `p0070`, `p0101`) fixed typography details: `p0009` `W<sc>hat</sc>` → full-cap italic `WHAT`; `p0029` `M<sc>ay</sc>` → `<i>MAY` and `<i>Countess</i> De Plumb’s<i>!</i>`; `p0030` `Flavia <i>Adieu.` and roman `Masquerade.`; `p0031` removed erroneous `[[cont]]` from postscript `<i>In the Habit of an</i> Harlequin <i>you’ll find your faithful Admirer.</i>` after `BEAUFLY.` signature; `p0070` `<i>T</i><sc>ho</sc>’` → `<i>THO’` and roman closing lines `Your eternally devoted,` / `Humble Servant,`.
- Eight unmistakable printer’s errors verified on zoomed crops and marked `[[corr printed|corrected]]`: `p0014` (`Chalot|Charlot`), `p0024` (`petfectly|perfectly`), `p0037` (`poiite|polite`), `p0040` (`mnch|much`), `p0049` (`cteates|creates`), `p0061` (`rhe|the`), `p0082` (`unsupecting|unsuspecting`), `p0101` (`Ladies,|Ladies.`).
- Magnified crops verified `<i>Françe</i>` (`p0025`, genuine cast cedilla sort), `Singers` (`p0044`), `lest` (`p0098`), and authentic 1733 forms (`persue`/`persued`/`persues`, `oftner`, `softned`, `wearisom`, `rased`, `alass`, `charg’d`, `Heroe`, `De Aviline`/`De Aveline`) — all preserved unmarked. All 14 page-break hyphen joins confirmed ordinary single-word splits (`keep_hyphens` not needed).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-08 | Worker (`politician`) | 103 (102 in range) | IA fetch, 103 greyscale leaves, 3 contact sheets + pixel-extent check + 20 full-size leaves verified; Drive folder `1vAKLPqq-UU-udfUCzdHn3HDq-rFnfGX8` (4 parts, 27.2 MB); `cover.jpg` + 5 ornaments cropped & verified; 5 draft batches prepared (`p0000-p0101`) |
| Draft (direct) | 2026-12-08 | Gemini Pro | 102/102 | 5 batches (`batch-01`–`batch-05`); 0 recitation blocks, 0 fallback pages |
| Verify | 2026-12-08 | Gemini Flash | 102/102 | 11 edits applied, 0 skipped; 10 spots on 6 pages queued for blind judge + 1 unjudged inline-markup edit (`p0045` `Favourite`, confirmed roman on crop) |
| Blind judge | 2026-12-08 | Gemini Pro | 6 (10 spots) | 7 verified / 3 draft; 2 judge errors caught & fixed on zoomed crops (`p0036` colon `:`, `p0075` `Tho’`) |
| Stage 4 QA | 2026-12-08 | Worker (`politician`) | 102/102 | `worddiff.py` + per-page word counts (19,323 words, 0 dropped lines/words), `f↔s` + corpus OOV sweep, 24 zoomed crops checked, 8 `[[corr]]` verified & marked, front matter + inset letters + ending spot-read, Python preflight checks 0 to fix / 0 waived, HTML preview compiled & inspected |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-08 | `preflight PASS: female-politician-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 1, accents 1, rare-forms 7, serial-commas 3 — tools@801c1d1e 2026-12-08` | Corpus sampled audits (`data/audits.json`) | First publication (92nd published novel); carousel thumbnail added (`--kind title`) |
