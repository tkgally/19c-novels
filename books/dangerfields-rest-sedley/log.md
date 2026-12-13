# Dangerfield’s Rest; or, Before the Storm — Henry Sedley (1864)

IA: `dangerfieldsrest00sedl` (University of California Libraries; 414 leaves, 400 ppi, `scribe2`).
Eligibility: checked 2026-12-07 (recorded in `data/queue.json`): complete 1-volume UC Libraries scan with `_jp2.zip`, `_scandata.xml`, and `_djvu.txt`; original 1864 American novel in English (published anonymously by Sheldon & Company, New York); no free digital reading edition elsewhere; no non-POD print edition after 1914; Henry Sedley (1835–1899) died over 70 years ago.

## Status
Stage reached: Published v1 | Next step: —

## Page map
- `p0000` front cloth cover (dark embossed cloth, no readable title; hidden/Delete in `scandata.xml`)
- `p0001` inside front board / pastedown
- `p0002` California State Library Discarded bookplate
- `p0003` dark front endpaper
- `p0004`–`p0007` blank flyleaves
- `p0008` Microsoft / IA digitization notice
- `p0009` title page (*Dangerfield’s Rest; or, Before the Storm. A Novel of American Life and Manners.*, New York: Sheldon & Company, 1864; used for `images/cover.jpg`)
- `p0010` copyright verso (1864, Sheldon & Company)
- `p0011` Chapter I opening (unnumbered p. [5], drop-head title omitted)
- `p0012`–`p0398` body text, printed pp. 6–392 (constant leaf−page offset = 6; 54 chapters numbered I–XXVII and XXIX–LV, skipping XXVIII in print; ends cleanly on p. 392 with “Here we rest.”)
- `p0399`–`p0402` Sheldon & Company publisher’s advertisements (4 unnumbered pages, JSON only)
- `p0403`–`p0405` blank rear flyleaves
- `p0406`–`p0407` rear endpaper and UCLA / SRLF library slip
- `p0408`–`p0409` rear cloth cover (`p0409` hidden/Delete in `scandata.xml`)
- `p0410`–`p0411` colour cards (hidden in `scandata.xml`)
- `p0412`–`p0413` white cards (hidden in `scandata.xml`)

Scan check: all 11 contact sheets (`sheet-01.jpg`–`sheet-11.jpg`), 17 full-size leaves (`p0000`, `p0009`–`p0011`, `p0050`, `p0120`, `p0187`, `p0224`, `p0334`–`p0335`, `p0370`, `p0384`, `p0398`–`p0402`), `scandata.xml` pagination continuity (387 numbered pp. 6–392, 0 gaps, 0 internal Deletes), and full-volume pixel-extent/ink-height + 1.5% outer-edge clip scans checked 2026-12-07; problems: none (0 torn corners, 0 clipped lines, 0 missing or duplicated pages; shortest body page `p0384` is the natural end of Chapter LIII).

## Decisions
- `images/cover.jpg`: full-colour title page (`p0009`, 588×1000 px, 42.5 KB, JPEG q75) because the dark embossed cloth cover (`p0000`) has no readable title. No plates, illustrations, or pictorial ornaments in the volume.
- Transcription range: `p0009`–`p0402` (394 leaves: title page, copyright verso, body pp. [5]–392, and 4 publisher’s advertisement leaves marked `"kind": "advertisements", "reading": false`).
- Drive cache: 14 zip parts (`pages-001.zip`–`pages-014.zip`, 103.1 MB) uploaded to subfolder `dangerfields-rest-sedley` (`1fVKvZtkkFa7lZ66E_sa2ooG9vVdyjiwa`); all 14 file IDs and folder ID verified verbatim against `gdrive readonly ls` (0 mismatches).
- Judge & Flash verification (all 15 judged spots + 2 unjudged `[[cont]]` + 3 unjudged markup edits inspected on 2×–4× zoomed crops):
  - **3 judge overturns/fixes:** `p0009` confirmed `335 B<sc>roadway</sc>, <sc>cor</sc>.` on 4× full-colour crop (judge read `835` as `neither`); `p0011` removed drop-head title restored by judge per project rules; `p0223` restored Flash’s verified `“First Walking Ladies, and a portion of the light comedy,”` (right-margin ink speck is not `”`).
  - **2 unjudged Flash errors reverted:** `p0032` `<i>implication</i>` → roman `implication`; `p0387` restored `[[cont]]Nearer and nearer` (flush-left continuation from `p0386`). Confirmed verified `p0379` `[[cont]]` and `p0402` `Troy <i>American.</i>` / `<i>Philadelphia</i> Press.`.
  - Confirmed all 5 `185–.` / `185—.` letter dates (`p0252`, `p0254`, `p0255` ×2, `p0258`), `p0225` `a scheme, which`, `p0297` `P— Lyceum`, and `p0400`/`p0402` omitted ad running heads on zoomed crops.
- Structure & spot-reads:
  - Printed edition skips Chapter XXVIII between Chapter XXVII (`p0224`) and Chapter XXIX (`p0231`); preserved printed numbering (54 chapters, 55 reading divisions including Title Page) and documented in `notes_on_text`.
  - Changed `p0252` `[[subtitle]] Grace Vernon to Elinor Grazebrook.` to `## Grace Vernon to Elinor Grazebrook.` to match the other four letter subheadings in epistolary Chapter XXXII (`p0254`, `p0255` ×2, `p0258`).
  - Spot-read front matter (`p0009`–`p0011`), author’s note (`p0187`), Ch. XXXII letters (`p0252`–`p0258`), verse (`p0274`, `p0276`), political rally & Daniel O’Connell footnote (`p0334`–`p0336`), ending (`p0398`), and ads (`p0399`–`p0402`) against full-size scans: removed hallucinated `”` after verse on `p0276`, added missed printed `”` on `p0402` (`years.”—`), and moved roman parentheses outside `<i>…</i>` on `p0334`–`p0336`.
- Textual marks & joins:
  - Resolved `p0125` `# Chapter XI〓.` → `# Chapter XI[[supplied V]].` (damaged/under-inked `V` confirmed on 3× crop).
  - Supplied omitted page-break hyphen at foot of `p0313` (`We have a pro-` / `p0314` `[[cont]]perty qualification`).
  - Set `keep_hyphens: ["p0267"]` (`clothes-press`); remaining 10 unlisted/11 listed page-break hyphen joins verified as single non-compound words (incl. `mouthpiece` matching `mantelpiece`).
  - Marked **28 unmistakable printer’s errors** with `[[corr printed|corrected]]`, every one confirmed on zoomed crops: `p0062` (`chuch`), `p0077` (missing `.`), `p0081` (missing `.`), `p0114` (missing `.`), `p0120` (`too`→`two`), `p0131` (`misake`), `p0152` (`weary ing`), `p0158` (`goodpeople`), `p0161` (missing `.`), `p0169` (`¿`), `p0188` (`snch`), `p0189` (`lnxury`), `p0208` (`youngf riend`), `p0242` (stray `”`), `p0245` (`‘`→`“`), `p0247` (missing `.`), `p0253` (`liften`), `p0293` (`sou!s`), `p0334` (`conected`, missing `”`), `p0345` (`meditatéd`), `p0350` (`vou`, `ot`), `p0353` (`bnllet`), `p0355` (missing `.`), `p0360` (missing `.`), `p0370` (`presen`), `p0402` (`facillty`).
  - Preserved all genuine 1864 spellings, French loanword accent variations, and colloquial/dialect forms (`ratted`, `ratting`, `lazing`, `peculation`, `tooting`, `b’hoys`, `elusion`, `acquaint<sup>d</sup>`, `recal`, `connexion`, `gallopped`, `trowsers`, `pinter`, `disappintment`, `dressin’`, `leanin’`, etc.) unmarked.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep & Drive cache | 2026-12-07 | — | 414 prepared, 394 to transcribe (`p0009`–`p0402`) | 14 Drive parts (`1fVKvZtkkFa7lZ66E_sa2ooG9vVdyjiwa`); 16 draft batches prepared |
| Stage 2 draft | 2026-12-07 | Gemini Pro | 394 (`p0009`–`p0402`) | 394/394 Pro direct, 0 recitation blocks |
| Stage 3 verify & blind judge | 2026-12-07 | Gemini Flash + Gemini Pro | 394 | Flash verify: 24 changes, 0 skipped; blind Pro judge: 15 spots on 14 pp. (`4` draft, `10` verified, `1` neither) |
| Stage 4 crops, worddiff & preflight | 2026-12-07 | — | 394 | `worddiff.py`: `djvu=137185 ours=133968`, 0 real drops; 3 judge overturns/fixes + 2 Flash reverts + 2 spot-read quote fixes; 28 `[[corr]]`, 1 `[[supplied V]]`, 1 `keep_hyphens`; full `preflight.py`: `PASS` (`0 to fix, 0 waived`, W3C `epubcheck` 0/0/0, LibreOffice ODT ok); rendered HTML (`index.html`, `01.html`, `02.html`, `15.html`, `32.html`, `55.html`) visually checked |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-07 | `preflight PASS: dangerfields-rest-sedley v1 — 0 to fix, 0 waived; to look at: hyphen-joins 11, quote-balance 1, accents 7, misprints 2, rare-forms 24, serial-commas 3, missing-stop 4, catchwords 1 — tools@f9e0a7fd 2026-12-07` | Corpus sampled audits (`data/audits.json`) | First publication (89th novel) |
| 2 | 2026-12-13 | `preflight PASS: dangerfields-rest-sedley v2 — 0 to fix, 0 waived; to look at: hyphen-joins 11, quote-balance 1, accents 7, misprints 2, rare-forms 21, serial-commas 3, missing-stop 4, catchwords 1 — tools@742d7ab6a 2026-12-13` | Audit #9 | Restored printed 19c contraction `havn’t` on `p0269` |
