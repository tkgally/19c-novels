# Waldemar: A Tale of the Thirty Years’ War — William Henry Harrison (1833)

IA: `waldemartaleofth00harrrich` (University of California Libraries / CDL; 500 ppi; 348 leaves: `p0001`–`p0344`, `p0346`–`p0349`; no `p0000` or `p0345` in archive; no `_scandata.xml`).
Eligibility: checked 2026-12-15 (original English historical novel, London: Smith, Elder and Co., 1833, Library of Romance Vol. VIII edited by Leitch Ritchie; complete IA scan with `_jp2.zip`; no free digital reading edition elsewhere; no post-1914 reset print edition; author 1795–1878).

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: Stage 5 publish (`tools/publish.py waldemar-harrison`, `tools/carousel.py add waldemar-harrison --kind title`)

## Page map
Formula for numbered body & notes pages: `printed_page = leaf_num - 12` (continuous pp. [1]–327 with zero gaps or duplicates, except leaf `p0171`–`p0172` = printed pp. 151–152 is physically misbound between `p0170` = p. 160 and `p0173` = p. 161, restored via `leaf_order` in `book.json`).

- `p0001`–`p0004`: binding board, UC Berkeley bookplate/endpaper, blank flyleaf, verso with pencil `J.2.7.` (excluded)
- `p0005`: Series title page (`THE LIBRARY OF ROMANCE. / EDITED BY LEITCH RITCHIE. / VOL. VIII. / WALDEMAR. / LONDON: SMITH, ELDER AND CO., 65, CORNHILL. / 1833.`)
- `p0006`: verso of series title page (blank in original; IA digitization stamp)
- `p0007`: Main title page (`WALDEMAR, / A TALE OF / THE THIRTY YEARS’ WAR. / BY W. H. HARRISON, ESQ. / AUTHOR OF “TALES OF A PHYSICIAN,” “THE HUMOURIST,” ETC. / LONDON: / SMITH, ELDER AND CO., 65, CORNHILL. / 1833.`) — cropped for `images/cover.jpg`
- `p0008`: printer imprint verso (`Printed by Stewart and Co., Old Bailey.`)
- `p0009`–`p0010`: `ADVERTISEMENT.` (pp. [v]–vi)
- `p0011`–`p0012`: Half-title `WALDEMAR. / BOOK I.` + blank verso
- `p0013`–`p0162`, `p0171`–`p0172`: **Book I**, Chapters I–XII (pp. [1]–152; `p0171`–`p0172` = pp. 151–152 misbound in scan after `p0170` = p. 160, restored via `leaf_order`)
  - Ch. I: `p0013`–`p0024` (pp. [1]–12)
  - Ch. II: `p0025`–`p0037` (pp. 13–25)
  - Ch. III: `p0038`–`p0049` (pp. 26–37)
  - Ch. IV: `p0050`–`p0060` (pp. 38–48)
  - Ch. V: `p0061`–`p0072` (pp. 49–60)
  - Ch. VI: `p0073`–`p0084` (pp. 61–72)
  - Ch. VII: `p0085`–`p0097` (pp. 73–85)
  - Ch. VIII: `p0098`–`p0112` (pp. 86–100)
  - Ch. IX: `p0113`–`p0122` (pp. 101–110)
  - Ch. X: `p0123`–`p0138` (pp. 111–126)
  - Ch. XI: `p0139`–`p0155` (pp. 127–143)
  - Ch. XII: `p0156`–`p0162`, `p0171`–`p0172` (pp. 144–152)
- `p0163`–`p0164`: Half-title `WALDEMAR. / BOOK II.` + blank verso (pp. [153]–[154])
- `p0165`–`p0170`, `p0173`–`p0318`: **Book II**, Chapters I–XII (pp. [155]–306)
  - Ch. I: `p0165`–`p0170`, `p0173`–`p0179` (pp. [155]–167)
  - Ch. II: `p0180`–`p0189` (pp. 168–177)
  - Ch. III: `p0190`–`p0202` (pp. 178–190)
  - Ch. IV: `p0203`–`p0214` (pp. 191–202)
  - Ch. V: `p0215`–`p0230` (pp. 203–218)
  - Ch. VI: `p0231`–`p0241` (pp. 219–229)
  - Ch. VII: `p0242`–`p0253` (pp. 230–241)
  - Ch. VIII: `p0254`–`p0267` (pp. 242–255)
  - Ch. IX: `p0268`–`p0279` (pp. 256–267)
  - Ch. X: `p0280`–`p0293` (pp. 268–281)
  - Ch. XI: `p0294`–`p0304` (pp. 282–292)
  - Ch. XII: `p0305`–`p0318` (pp. 293–306)
- `p0319`–`p0320`: Half-title `NOTES.` + blank verso (pp. [307]–[308])
- `p0321`–`p0339`: **Notes** (pp. [309]–327; historical notes on Ferdinand II of Austria, John George Elector of Saxony, Arnheim, Wallenstein Duke of Friedland, Pappenheim, and Tilly; ends `THE END.` + `PRINTED BY STEWART AND CO., OLD BAILEY.`)
- `p0340`: Publisher’s advertisement for Volume IX (`THE BARONET. BY A DEBUTANTE.`)
- `p0341`–`p0349`: blank flyleaf, library loan slip, back board, colour targets/greyscale cards (excluded)

Exact `--pages` range to transcribe: `p0005-p0340` (336 leaves).

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), 15 full-size leaves (`p0005`, `p0007`, `p0008`, `p0009`, `p0013`, `p0053`, `p0084`, `p0128`, `p0165`, `p0214`, `p0268`, `p0312`, `p0321`, `p0339`, `p0340`), and a full-volume Python pixel-extent height/corner scan checked 2026-12-16; problems: physical misbinding of leaf `p0171`–`p0172` (pp. 151–152) between `p0170` (p. 160) and `p0173` (p. 161), restored cleanly via `leaf_order`.

## Typography notes
- Modern roman type (no long `ſ`, no catchwords).
- Chapter openings and Advertisement/Notes openings use small caps for the first word(s) after a full capital initial (e.g., `C<sc>ount</sc> A<sc>rnold</sc>`, `T<sc>he</sc>`, `I<sc>n</sc>`, `S<sc>chiller</sc>`).
- Running heads: `WALDEMAR.` (small caps centered on body pages), `ADVERTISEMENT.` (`p0010`), `NOTES.` (`p0322`–`p0339`) — omit.
- Printer’s signatures at bottom of gatherings: `VOL. VIII.` on bottom-left and letter/number signature (`B`, `C`, `I 2`, `Y 2`, etc.) centered — omit.
- Footnotes marked with `*` at bottom of page without a horizontal rule (e.g. `p0054`, `p0084`, `p0321`, `p0323`, `p0333`).
- Double curly quotation marks (`“...”`); spaced semicolons, colons, exclamation marks, and question marks in print (modernize spacing per `notes/style.md`).
- British 1830s spellings (`shew`, `neighbours`, `colours`, `apprised`, `court-yard`, `to-day`, `behoves`, `Lutzen`, `outré`, `kreützer`, `pro rê nata`) — preserve as printed.
- Occasional verse quotations (e.g., distich on `p0312`) and italics for foreign words/phrases (`outré`, `Anglicè`, `Illustrissimo`).
- No illustrations or woodcut ornaments (only standard printer’s rules and a small diamond swell rule on the title page).
- `images/cover.jpg`: cropped from full-size colour `p0007` (main title page, since front cover `p0001` is a plain untitled library binding), 562×1000 px, visually verified.

## Decisions
- Drive cache uploaded to per-book subfolder `waldemar-harrison` (`19tTfvfPMzRQIQ-23WzQjS1ZFLXRawgvv`), 12 parts (`pages-001.zip`–`pages-012.zip`, 90.2 MB).
- `p0005`–`p0006` (series title page), `p0319`–`p0320` (Notes half-title), and `p0340` (Vol. IX advertisement) included in JSON with `reading: false` so reading editions open with the main title page `p0007`.
- Restored misbound leaf `p0171`–`p0172` (pp. 151–152) via `leaf_order` in `book.json`, normalized `p0163` (`# Book II.`) and dropped `WALDEMAR.` / `# Book II.` drop-head on `p0165`.
- Judge/preflight crop checks: fixed transcription errors on `p0323` (`condemmned`→`condemned`, confirmed `condemned` on zoomed crop) and `p0339` (uniform-caps colophon); supplied missing printed page-break hyphen on `p0034` (`dis-` / `[[cont]]tinction.`); marked 15 unmistakable printed errors with `[[corr]]` after zoomed crop verification (`p0022`, `p0058`, `p0084`, `p0131`, `p0147`, `p0172`, `p0191`, `p0198`, `p0212`, `p0251`, `p0276`, `p0285` ×2, `p0309`, `p0323`).
- `worddiff.py` against `waldemartaleofth00harrrich_djvu.txt`: `djvu=83310 ours=81401 flagged=2` (`p0163` spaced `W A L D E M A R`, `p0340` UC Berkeley library loan slip on excluded `p0342`); 0 dropped lines/words.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 | 2026-12-16 | waldemar | `p0001`–`p0349` | IA fetch, prep_pages, 9 contact sheets + 15 full leaves + pixel-extent scan PASS; Drive cache uploaded (12 parts); `cover.jpg` cropped from `p0007` |
| Stage 4 | 2026-12-16 | waldemar | `p0005`–`p0340` | Configured `leaf_order` (misbound `p0171`–`p0172`), `divisions`, `book.json`; verified all 4 judge spots & all preflight `look` items on zoomed crops (15 `[[corr]]`, 2 transcription fixes); `worddiff.py` 0 drops; rendered HTML preview checked; `preflight.py` PASS |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: waldemar-harrison v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, accents 3, rare-forms 2, serial-commas 3, missing-stop 2 — tools@09b1a57d7 2026-12-16` | — | Ready for publication |
