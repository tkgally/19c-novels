# The Captain in Love: A Tragi-Comical Novel — Anonymous (1768)

IA: `bim_eighteenth-century_the-captain-in-love-a-t_1768_1` (Vol. I; Internet Archive BIM microfilm; 137 leaves) and `bim_eighteenth-century_the-captain-in-love-a-t_1768_2` (Vol. II; Internet Archive BIM microfilm; 115 leaves).
Eligibility: re-checked 2026-12-15 (see `data/queue.json`): original English epistolary novel published anonymously in 1768 (Dublin: Printed for J. Hoey, senior, J. Exshaw, H. Saunders, and W. Colles, 2 vols.); complete 800 ppi BIM microfilm scans of both volumes with `_jp2.zip`; no free digital reading edition elsewhere; no post-1914 print edition; published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, ready to publish) | Next step: Stage 5 (publish + carousel by `@coordinator`)

## Page map

### Volume I (`bim_eighteenth-century_the-captain-in-love-a-t_1768_1`, offset 0, 137 leaves `p0000`–`p0136`)
- `p0000`: microfilm target card ("EIGHTEENTH CENTURY...") — skip
- `p0001`: blank — skip
- `p0002`: **Title page** (*THE CAPTAIN IN LOVE. A TRAGI-COMICAL NOVEL. IN TWO VOLUMES. VOL. I. DUBLIN: Printed for J. HOEY, senior, J. EXSHAW, H. SAUNDERS, and W. COLLES. M DCC LXVIII.*); omit handwritten ownership signatures ("Eliza Armstrong", "Edmd") — **transcribe** (`kind: "titlepage"`)
- `p0003`: blank verso with library shelfmark `C.175.a.16` — `[[blank]]`
- `p0004`–`p0135`: **Text**, printed pp. [1]–132 (`printed_page = leaf - 3`), Letters I–XX, ending `END OF VOL. I.` on `p0135` — **transcribe** (132 leaves)
- `p0136`: blank verso — skip

### Volume II (`bim_eighteenth-century_the-captain-in-love-a-t_1768_2`, offset 1000, 115 leaves `p1000`–`p1114`)
- `p1000`: **Title page** (*THE CAPTAIN IN LOVE. A TRAGI-COMICAL NOVEL. VOL. II. DUBLIN: Printed for J. HOEY, senior, J. EXSHAW, H. SAUNDERS, and W. COLLES. M DCC LXVIII.*) — **transcribe** (`kind: "front"`, `reading: false`)
- `p1001`: blank verso — `[[blank]]`
- `p1002`–`p1112`: **Text**, printed pp. [1]–111 (`printed_page = leaf - 1001`), Letters XXI–XXXIX + untitled editorial conclusion (`p1103`–`p1107`) + unnumbered final `LETTER` (`p1108`–`p1112`), ending `Yours sincerely, EDMOND HERVEY. FINIS` on `p1112` — **transcribe** (111 leaves)
- `p1113`: blank verso with circular British Museum stamp — skip
- `p1114`: blank endleaf — skip

**Exact `--pages` range:** `p0002,p0004-p0135,p1000,p1002-p1112` (245 transcribed leaves + 2 `[[blank]]` leaves `p0003`, `p1001` = 247 page files).

**Scan check:** All 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), 17 full-size leaves (`p0002`, `p0004`, `p0016`, `p0075`, `p0118`, `p0135`, `p1000`, `p1002`, `p1028`, `p1029`, `p1030`, `p1054`, `p1075`, `p1108`, `p1110`, `p1111`, `p1112`), `_scandata.xml` for both volumes (zero `Delete` leaves, zero `hidden_leaves`), and a PIL paper-and-ink pixel-extent height scan across all 252 leaves checked 2026-12-16: **PASS**. Printed pagination runs continuously pp. [1]–132 in Vol. I and pp. [1]–111 in Vol. II with zero missing, duplicated, torn, or unreadable leaves.

## Typography & scan notes
- **18th-century typography:** Long `ſ` throughout (normalized to modern `s`; `f↔s` rare-word sweep passed with 0 misreads).
- **Omit:** Running heads (`The Captain in Love.` with outer-margin Arabic folios), bottom-right catchwords (removed kept catchword `Adieu.` on `p1067`), printer's signatures (`B`, `B 2`, `C`, `D 3`, `G`, etc.) and direction lines (`Vol. I.`, `Vol. II.`), drop-head titles above `LETTER I.` (`p0004`) and `LETTER XXI.` (`p1002`), and handwritten ownership signatures on `p0002` and `p0004`.
- **Headpieces / ornaments:** `images/p0004-1.jpg` (woodcut floral urn headpiece at top of Vol. I p. 1) and `images/p1002-1.jpg` (woodcut floral banner headpiece at top of Vol. II p. 1). Cover image `images/cover.jpg` cropped from Vol. I title page `p0002` (514×1000 px, visually verified).
- **Letter openings:** Large 2-line drop initial (or boxed factotum `W` on `p1002`) followed by full capitals (`AT`, `WAS`, `COME`, `AH` fixed on `p1100`).
- **Running left-margin quotation marks:** Multi-line quoted speeches and embedded letters carry repeating `“` down the left margin; normalized to modern quotation-block conventions. Four `quote-balance` flags (`p0107`→`p0108`, `p1058`→`p1059`, `p1059`, `p1103`→`p1104`) confirmed authentic 1768 print on scans.
- **Local blemishes checked on scans:**
  - `p1028`–`p1030` (Vol. II pp. 27–29): small ink smudge across upper-middle lines; all words verified legible in context with letter traces visible.
  - `p1112` (Vol. II p. 111): tight left binding gutter clips the leftmost letter of lines 1–2 (`[[supplied l]]ord`, `[[supplied f]]ondness`; `lord` confirmed by `p1111` catchword).

## Decisions
- Drive cache uploaded 2026-12-16: 8 parts (`pages-001.zip`–`pages-008.zip`, 56.5 MB) in per-book Drive folder `1sV1SIJ1SXy-85yb5hHizL33PVt355rt3`, recorded in `source.json`.
- Stage 4 scan-verified fixes:
  - Added `[[blank]]` files for `p0003` and `p1001`.
  - Fixed `p1000` (`VOL II.`), reverted erroneous Flash italic edit on `p1018` (`(cried Sir Richard, eagerly)`), removed kept catchword `Adieu.` on `p1067`, fixed `p1100` opening caps (`AH, Sir!`), confirmed unjudged `[[cont]]` edits on `p0036` and `p1075` and judge dash decisions (`—` vs `——`).
  - Marked **11** scan-verified compositor typos with `[[corr]]`: `p0046` (`anaffected`→`unaffected`), `p0064` (`to to`→`to`), `p0075` (`will will`→`will`), `p0104` (`Adien`→`Adieu`), `p0116` (`appearace`→`appearance`, `gives`→`give`), `p1005` (`company.;`→`company;`), `p1009` (`com-` + `compassionate`→`passionate`), `p1065` (`m kes`→`makes`), `p1075` (`adandon`→`abandon`), `p1086` (`skriek`→`shriek`).
  - Ran `worddiff.py` on both volumes against `_djvu.txt` (Vol. I `djvu=31744 ours=25170 flagged=135`, Vol. II `djvu=25672 ours=21767 flagged=103`; all flags are BIM microfilm long-`ſ` / adjacent-page-edge OCR noise; spot-checked `p1055`/`p1056` and others: 0 dropped lines, sentences, or words).
  - Visually verified rendered HTML preview (`index.html`, `01.html` title page, `02.html`–`03.html` Vol. I, `23.html`–`24.html` Vol. II + ornaments, `25.html` `compassionate` join, `43.html` supplied letters + `FINIS`, display controls).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 | 2026-12-16 | — | 252 leaves (245 text) | Fetch, prep, completeness PASS, Drive cache, crops (`cover.jpg`, `p0004-1.jpg`, `p1002-1.jpg`) |
| Stage 2 | 2026-12-16 | Pro | 245 leaves | Primary draft, 0 recitation blocks |
| Stage 3 | 2026-12-16 | Flash + Pro judge | 245 leaves | 36 verifier edits, 30 judge spots on 20 pages |
| Stage 4 | 2026-12-16 | — | 247 page files | Scan checks, 11 `[[corr]]`, `worddiff`, `f↔s` + corpus typo sweep, HTML preview, `preflight PASS` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-16 | `preflight PASS: captain-in-love-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, folios 1, quote-balance 4, accents 1, rare-forms 1, serial-commas 3 — tools@807ea97ac 2026-12-16` | — | Ready to publish |
