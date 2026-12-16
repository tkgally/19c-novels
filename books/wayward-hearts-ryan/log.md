# Wayward Hearts: A Novel — Darby Ryan (1900)

IA: `waywardheartsnov00ryan` (University of Illinois Urbana-Champaign; 330 leaves, 500 ppi).
Eligibility: checked 2026-12-16: complete 500 ppi UIUC scan on IA (`_jp2.zip`), original English novel published 1900 by Digby, Long & Co. (London, 1 vol., printed by Colston & Coy. Ltd., Edinburgh), no free digital reading edition elsewhere, no post-1914 print edition, pre-1914 public domain rule met.

## Status
Stage reached: Stage 4 complete (`book.json`, spot-reads, `worddiff.py`, and preflight cleanup passing with `0 to fix`, `0 waived` under `--skip-epubcheck --skip-odt`) | Next step: full `preflight.py` (with `epubcheck` and LibreOffice ODT), HTML visual check, and `publish.py`.

## Page map
- `p0000`: colour card (hidden in `_scandata.xml`)
- `p0001`: front cover (green cloth, black lettering “WAYWARD HEARTS / DARBY RYAN”, blind-stamped floral spray) — used for `images/cover.jpg`
- `p0002`: front pastedown (S. C. Brown’s Circulating Library, 49 Eden Street, Kingston-on-Thames)
- `p0003`: UIUC date-due slip
- `p0004`: UIUC library bookplate (`823 / R952w`)
- `p0005`: blank leaf
- `p0006`: publisher’s advertisement (“NEW POPULAR 6s. NOVELS”, excluded from transcription)
- `p0007`: half-title (“WAYWARD HEARTS”)
- `p0008`: blank verso
- `p0009`: title page (“WAYWARD HEARTS / A Novel / BY / DARBY RYAN / [French epigraph] / London / DIGBY, LONG & CO. / 18 Bouverie Street, Fleet Street, E.C. / 1900 / [All Rights reserved]”)
- `p0010`: blank verso (IA digitization stamp)
- `p0011`–`p0012`: Contents (pp. vii–viii; note printed misprints `X. ADDIES’ WISH` and `IX. WANDERINGS` for Ch. XI)
- `p0013`–`p0308`: novel body, pp. [1]–296 (18 chapters, exact leaf = page + 12 offset throughout):
  - Ch. I (`p0013`, p. [1]): Sweet Addie
  - Ch. II (`p0033`, p. 21): Quaint Little Nan
  - Ch. III (`p0052`, p. 40): Little Sunbeam
  - Ch. IV (`p0065`, p. 53): Little Folks
  - Ch. V (`p0080`, p. 68): A Spoiled Child of Fashion
  - Ch. VI (`p0108`, p. 96): A Little Story-Teller
  - Ch. VII (`p0143`, p. 131): A Court Beauty
  - Ch. VIII (`p0157`, p. 145): Nina’s Birthday
  - Ch. IX (`p0168`, p. 156): A Walk by the Seashore
  - Ch. X (`p0190`, p. 178): Addie’s Wish
  - Ch. XI (`p0201`, p. 189): Wanderings
  - Ch. XII (`p0212`, p. 200): Gone Away
  - Ch. XIII (`p0223`, p. 211): The Lady Helen
  - Ch. XIV (`p0236`, p. 224): The Fiery Youth and the Gloomy Knight
  - Ch. XV (`p0250`, p. 238): A Constant Heart
  - Ch. XVI (`p0262`, p. 250): Happy Hearts
  - Ch. XVII (`p0274`, p. 262): Good-Bye, Little Sunbeam
  - Ch. XVIII (`p0301`, p. 289): Nina’s ‘Hauling Home’
  - Ends cleanly with “THE END” and printer’s imprint (*Colston & Coy. Ltd., Printers, Edinburgh*) on `p0308` (p. 296).
- `p0309`–`p0324`: separate 16-page publisher’s catalogue (“MARCH, 1900 / DIGBY, LONG & CO.’S SUPPLEMENTARY LIST”, pp. [1]–[16], excluded from transcription)
- `p0325`–`p0327`: blank back endpapers
- `p0328`: back cover
- `p0329`: colour card (hidden in `_scandata.xml`)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), scandata `cropBox` / image dimensions, continuous pagination (pp. [1]–296, zero gaps or duplicates), and 13 full-size leaves (`p0001`, `p0006`, `p0007`, `p0009`, `p0011`, `p0012`, `p0013`, `p0033`, `p0108`, `p0168`, `p0223`, `p0308`, `p0309`) checked 2026-12-16; problems: none.

## Decisions
- Excluded front publisher’s advertisement (`p0006`) and separate 16-page March 1900 Digby, Long & Co. catalogue (`p0309`–`p0324`) from transcription; `--pages p0007-p0308` (302 leaves, 13 batches of 25).
- Cover image cropped from full-colour front cover `p0001` (605×1000 px, clearly readable black lettering on green cloth). No illustrations or ornaments in the volume.
- Typography notes: single quotation marks (`‘…’`) for dialogue throughout; British honorifics without periods (`Mr`, `Mrs`); turned-comma `M‘Mahon`; italic running heads (verso *Wayward Hearts*, recto chapter title); bottom-centered folios on chapter openings (signature `A` on p. 1); verse epigraphs on every chapter opening; small-caps opening words on chapters (Ch. V `p0080` opens `‘You` in upper-and-lower case as printed).
- Stage 4 checks (2026-12-16):
  - Verified all 3 Flash `[[cont]]` edits (`p0062` removed, `p0156` added, `p0279` added) against full scans of both sides of each break (`p0061`–`p0062`, `p0155`–`p0156`, `p0278`–`p0279`) — all 3 confirmed correct.
  - Verified `p0121` (`lasses` then `lassies`) and all 5 draft `[[corr]]` markers (`p0038`, `p0115`, `p0129`, `p0131`, `p0199`) on magnified crops.
  - Confirmed all 15 page-break hyphen joins (including preflight-flagged `p0015` `deliciously`, `p0109` `concerned`, `p0188` `weakness`) are solid unhyphenated words (`keep_hyphens` empty).
  - Checked `accents` (`À`/`à` on `p0009` and `p0135`), `contents` (`p0011` printed `X. ADDIES’ WISH` and `IX. WANDERINGS` kept as printed and noted in `notes_on_text`), all 18 chapter openings and verse epigraphs, dialect letters (`p0237`–`p0239`), Irish dialect (`p0203` `sucond`, `p0204` `ahorra`, `p0209` `kipt`, `lav’ng`), `p0285` (`trys`), and `p0308` (`THE END` + Colston colophon).
  - Added 13 additional scan-verified `[[corr]]` fixes (18 total across 16 leaves): `p0017` (`truth,|truth,’`), `p0020` (`awoke|‘awoke`, `Louie.|Louie.’`), `p0065` (`finished?|finished?’`, `arrive.|arrive.’`), `p0132` (`it|it’`), `p0133` (`”|’`), `p0244` (`blossoms. ‘Oh,|blossoms. Oh,`), `p0250` (`begin.|begin.’`), `p0261` (`in in|in`), `p0264` (`seventeen,|seventeen,’`), `p0271` (`also. ‘And|also. And`), and `p0293` (`a a|a`).
  - Finalized `book.json` metadata (`divisions`: `front` `p0007`, `titlepage` `p0009`, `contents` `p0011`; factual 99-word `summary` grounded in the text—removed unsupported “near Cork” reference).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Setup & Drive cache | 2026-12-16 | — | 330 leaves | 8 zip parts (62.1 MB) uploaded to Drive folder `1Fzyazkxdzcqfjo0DJRmzlDB9uULC4oXV`; `prepare-draft` created 13 batches for `p0007`–`p0308` |
| Draft | 2026-12-16 | `gemini-pro` | `p0007`–`p0308` (302 leaves) | 0 recitation blocks |
| Verify | 2026-12-16 | `gemini-flash` | `p0007`–`p0308` (302 leaves) | 4 changes proposed (3 `[[cont]]` markup edits, 1 word spot `p0121`) |
| Judge | 2026-12-16 | `gemini-pro` | `p0121` (1 spot) | 1/1 verdict (`verified`: `lassies`, high certainty) |
| Stage 4 cleanup & preflight | 2026-12-16 | — | 302 leaves | `worddiff.py`: `djvu=58267 ours=50549 flagged=7` (0 dropped text; all 7 front/catalogue/running-head OCR noise); 18 `[[corr]]` total; 49,440 reading words (49,532 JSON words); `preflight --skip-epubcheck --skip-odt`: `0 to fix, 0 waived` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: wayward-hearts-ryan v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, contents 2, accents 1 — tools@1bdffdee6 2026-12-16` | periodic | First publication (191st novel; 49,440 reading words; 19 reading divisions; green cloth cover & carousel). |
