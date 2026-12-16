# Rose Milton: A Romance — Anonymous (1855)

IA: `rosemiltonromanc00unse` (The Library of Congress; 286 leaves; 300 ppi).
Eligibility: vetted in `data/queue.json` (1855 US novel in English, no free digital reading edition, no post-1914 print edition).

## Status
Stage reached: Stage 4 complete (structure, crop checks, `worddiff.py`, and `--skip-epubcheck --skip-odt` preflight with `0 to fix`) | Next step: full `preflight.py` (with `epubcheck` + LibreOffice ODT), HTML visual inspection, and publication.

## Page map
- `p0000`: colour card (`hidden_leaves`)
- `p0001`: front cover (plain dark library rebinding with LC shelfmark sticker)
- `p0002`–`p0003`: Library of Congress patterned endpapers
- `p0004`: blank flyleaf
- `p0005`: title page (`ROSE MILTON. / A Romance.` — Byron epigraph — `PHILADELPHIA: / PARRY AND McMILLAN, / SUCCESSORS TO A. HART, LATE CAREY AND HART. / 1855.`) [p. iii]
- `p0006`: copyright notice (`Entered according to act of Congress, in the year 1855, by PARRY AND McMILLAN...` / `T. K. AND P. G. COLLINS, PRINTERS.`) [p. iv]
- `p0007`: dedication (`TO THADDEUS SANFORD, OF MOBILE, The Romance of ROSE MILTON IS INSCRIBED WITH AFFECTIONATE RESPECT BY THE AUTHOR.`) [p. v]
- `p0008`: blank verso [p. vi]
- `p0009`–`p0010`: Preface (pp. [vii]–viii, signed `THE AUTHOR.`, dated `June 28, 1855.`)
- `p0011`–`p0277`: novel body, Chapters I–XXXIV, printed pp. [9]–275, ending with `THE END.` on `p0277` (p. 275):
  - Ch. I `p0011` (p. 9) · Ch. II `p0018` (p. 16) · Ch. III `p0036` (p. 34) · Ch. IV `p0042` (p. 40) · Ch. V `p0048` (p. 46) · Ch. VI `p0058` (p. 56) · Ch. VII `p0070` (p. 68) · Ch. VIII `p0079` (p. 77) · Ch. IX `p0084` (p. 82) · Ch. X `p0089` (p. 87) · Ch. XI `p0095` (p. 93) · Ch. XII `p0100` (p. 98) · Ch. XIII `p0107` (p. 105) · Ch. XIV `p0113` (p. 111) · Ch. XV `p0120` (p. 118) · Ch. XVI `p0126` (p. 124) · Ch. XVII `p0133` (p. 131) · Ch. XVIII `p0142` (p. 140) · Ch. XIX `p0148` (p. 146) · Ch. XX `p0163` (p. 161) · Ch. XXI `p0172` (p. 170) · Ch. XXII `p0179` (p. 177) · Ch. XXIII `p0185` (p. 183) · Ch. XXIV `p0192` (p. 190) · Ch. XXV `p0200` (p. 198) · Ch. XXVI `p0209` (p. 207) · Ch. XXVII `p0216` (p. 214) · Ch. XXVIII `p0228` (p. 226) · Ch. XXIX `p0234` (p. 232) · Ch. XXX `p0243` (p. 241) · Ch. XXXI `p0249` (p. 247) · Ch. XXXII `p0255` (p. 253) · Ch. XXXIII `p0264` (p. 262) · Ch. XXXIV `p0269` (p. 267)
- `p0278`: blank verso
- `p0279`: original paper front wrapper bound in at rear (`PRICE 50 CENTS. / ROSE MILTON. / A Romance. / PHILADELPHIA: PARRY & McMILLAN... 1855.`, manuscript copyright deposit `Deposited August 16. 1855`)
- `p0280`: original back paper wrapper publisher's ad (`NOVELS AND TALES, BY CAROLINE LEE HENTZ...`)
- `p0281`: blank rear flyleaf
- `p0282`–`p0283`: Library of Congress patterned endpapers
- `p0284`: back cover (plain dark library rebinding with LC barcode)
- `p0285`: colour card (`hidden_leaves`)

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`), pixel-extent height/width checks, `_scandata.xml` pagination continuity check, and 14 full-size leaves (`p0005`, `p0006`, `p0007`, `p0009`, `p0010`, `p0011`, `p0033`, `p0073`, `p0135`, `p0188`, `p0223`, `p0277`, `p0279`, `p0280`) checked 2026-12-16; problems: none. Printed pagination runs continuously `[9]`–`275` with 0 missing, duplicated, clipped, or obscured leaves.

## Decisions
- Cover image: `images/cover.jpg` cropped from full-colour title page `p0005` (528×1000, quality 75); plain library rebinding front cover has no title, and bound-in rear paper wrapper `p0279` has a clipped left border and manuscript LC deposit stamp.
- No illustrations or decorative ornaments in the text (only plain horizontal rules).
- Transcription range: `p0005`–`p0277` (273 leaves, 11 batches of 25), excluding blank endpapers/flyleaves, library boards, color cards, and the bound-in rear paper wrapper/publisher's ad (`p0278`–`p0285`).
- Typography notes: running headers `ROSE MILTON:` (verso) / `A ROMANCE.` (recto); frequent asterisk footnotes (including multi-page continuation footnotes `p0055`→`p0056`, `p0072`→`p0073`, `p0222`→`p0223`); frequent embedded verse quotations (some with double+single opening quotes `“ ‘…’`); embedded letters (`p0055`–`p0058` inline quoted, `p0100`–`p0101` inline quoted, `p0228` `<blockquote>`); gathering signatures (`2`, `12*`, etc.) at bottom margin; American spelling (`honor`, `labor`, `colors`, `favorite`, `duelling`).
- Structure (`book.json` `divisions`): `p0005` `titlepage`, `p0006` `front` (`reading: false`, `"Copyright"`), `p0007` `dedication`, `p0009` `preface`, and `p0011`–`p0277` Chapters I–XXXIV (removed invalid `"kind": "body"` entry at `p0011`).
- Nested footnote (`p0173`): the scan prints `[[fnref †]]` inside the verse of footnote `*` and `† Between Cannonsboro’ and the Lines.` below a rule. Because `compile_book.py` only resolves `<noteref>` in `blocks` (leaving `<noteref>` inside `notes` as `<sup>†</sup>`) and `render_odt.py` omits unreferenced notes from the ODT (failing `compile` and `conservation`), the sub-note text `† Between Cannonsboro’ and the Lines.` is folded into the end of `[[fn *]]` with `<sup>†</sup>` in the verse so all printed text appears in JSON, HTML, EPUB, and ODT.
- Crop checks & textual fixes (`tools/crop_spot.py`):
  - `p0092` (unjudged Flash markup edit): confirmed `<i>We</i>` on crop; kept.
  - Judge spots (`p0114`, `p0134`, `p0160`, `p0273`): confirmed `dark,.` (`p0114`), `“ “hearts` (`p0134`), `image !’”` (`p0160`, stray `’` after poem already closed on `p0159`), and `Cavendish..` (`p0273`) on crops — all marked `[[corr]]`.
  - Transcription errors fixed: `p0222` (`was!’”` → `was!”` per crop; stray `’` not in scan) and `p0223` (`professing` → `possessing` in footnote per crop).
  - Preflight observe checks & hapax scan (`hyphen-joins`, `quote-balance`, `accents`, `rare-forms`, `serial-commas`): all 32 hyphen joins are solid words (no `keep_hyphens`); `accents` (`chargé` vs. `charge`, `Faerie`/`Faërie`, `régime`/`régimé` twice on `p0071`) and `rare-forms` (`hande`, `fanne`, `seton`) confirmed faithful to scan; multi-page quotations on `p0055`–`p0058` and `p0188` confirmed as printed.
  - Thirteen crop-verified unmistakable 1855 compositor typos marked `[[corr printed|corrected]]`: `p0018` (`justice.;`→`justice;`), `p0078` (`but`→`“but`), `p0105` (`for`→`“for`), `p0106` (`“but`→`but`), `p0109` (`friend.”`→`friend.`), `p0114` (`dark,.`→`dark,`), `p0134` (`“ “hearts`→`“hearts`), `p0160` (`image!’”`→`image!”`), `p0183` (`unimpared`→`unimpaired`), `p0186` (`purposd`→`purpose`), `p0224` (`but`→`“but`), `p0254` (`ccmprehend`→`comprehend`), `p0273` (`Cavendish..`→`Cavendish.`).
- `worddiff.py` vs. `rosemiltonromanc00unse_djvu.txt`: `djvu=93845 ours=91224 flagged=5` — all 5 flagged runs are non-body leaves (`p0000`–`p0004` colour card/endpapers noise before `p0005`, `p0007`/`p0008` blank verso bleedthrough/noise before `p0009`, and `p0278`–`p0285` rear wrappers/ads/endpapers after `p0277`); 0 dropped lines or words in `p0005`–`p0277`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-16 | worker `rose` | `p0000`–`p0285` | IA fetch, greyscale prep (286 leaves, 59.8 MB), Drive cache (8 parts, folder `13E8eobDHbORcU2x8F9SFI96CfiU5ohLD`), cover crop, `prepare-draft` (`0005-0277`, 11 batches) |
| Stage 2 draft | 2026-12-16 | `gemini-pro` | `p0005`–`p0277` | 273/273 pages drafted directly (0 recitation blocks, 0 `_fallback`) |
| Stage 3 verify & judge | 2026-12-16 | `gemini-flash` + `gemini-pro` | `p0005`–`p0277` | 273/273 pages verified (5 edits: 1 markup on `p0092`, 4 punctuation spots judged by `gemini-pro`, all 4 `verified`) |
| Stage 4 structure & preflight | 2026-12-16 | worker | `p0005`–`p0277` | `worddiff.py` (0 body drops), spot-reads (front matter, verse, letters, footnotes), crop checks, 2 transcription fixes (`p0222`, `p0223`), 13 `[[corr]]` marks, `p0173` nested footnote folded, `book.json` finalized; `preflight --skip-epubcheck --skip-odt` `0 to fix` (`90,167` reading words) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: rose-milton-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, quote-balance 2, accents 3, rare-forms 3, serial-commas 4 — tools@e825fdec2 2026-12-16` | periodic | First publication (189th novel; 90,167 reading words; 37 reading divisions; title-page cover & carousel). |
