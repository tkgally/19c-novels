# The Captain in Love: A Tragi-Comical Novel — Anonymous (1768)

IA: `bim_eighteenth-century_the-captain-in-love-a-t_1768_1` (Vol. I; Internet Archive BIM microfilm; 137 leaves) and `bim_eighteenth-century_the-captain-in-love-a-t_1768_2` (Vol. II; Internet Archive BIM microfilm; 115 leaves).
Eligibility: re-checked 2026-12-15 (see `data/queue.json`): original English epistolary novel published anonymously in 1768 (Dublin: Printed for J. Hoey, senior, J. Exshaw, H. Saunders, and W. Colles, 2 vols.); complete 800 ppi BIM microfilm scans of both volumes with `_jp2.zip`; no free digital reading edition elsewhere; no post-1914 print edition; published before 1914 (Rule 5 met).

## Status
Stage reached: Stage 1 (fetch, prep, completeness check, Drive cache, crops, initial metadata) | Next step: Stage 2 (Pro drafting on `p0002,p0004-p0135,p1000,p1002-p1112`)

## Page map

### Volume I (`bim_eighteenth-century_the-captain-in-love-a-t_1768_1`, offset 0, 137 leaves `p0000`–`p0136`)
- `p0000`: microfilm target card ("EIGHTEENTH CENTURY...") — skip
- `p0001`: blank — skip
- `p0002`: **Title page** (*THE CAPTAIN IN LOVE. A TRAGI-COMICAL NOVEL. IN TWO VOLUMES. VOL. I. DUBLIN: Printed for J. HOEY, senior, J. EXSHAW, H. SAUNDERS, and W. COLLES. M DCC LXVIII.*); omit handwritten ownership signatures ("Eliza Armstrong", "Edmd") — **transcribe** (`kind: "titlepage"`)
- `p0003`: blank verso with library shelfmark `C.175.a.16` — skip
- `p0004`–`p0135`: **Text**, printed pp. [1]–132 (`printed_page = leaf - 3`), Letters I–XX, ending `END OF VOL. I.` on `p0135` — **transcribe** (132 leaves)
- `p0136`: blank verso — skip

### Volume II (`bim_eighteenth-century_the-captain-in-love-a-t_1768_2`, offset 1000, 115 leaves `p1000`–`p1114`)
- `p1000`: **Title page** (*THE CAPTAIN IN LOVE. A TRAGI-COMICAL NOVEL. VOL. II. DUBLIN: Printed for J. HOEY, senior, J. EXSHAW, H. SAUNDERS, and W. COLLES. M DCC LXVIII.*) — **transcribe** (`kind: "front"`, `reading: false`)
- `p1001`: blank verso — skip
- `p1002`–`p1112`: **Text**, printed pp. [1]–111 (`printed_page = leaf - 1001`), Letters XXI–XXXIX + untitled editorial conclusion (`p1103`–`p1107`) + unnumbered final `LETTER` (`p1108`–`p1112`), ending `Yours sincerely, EDMOND HERVEY. FINIS` on `p1112` — **transcribe** (111 leaves)
- `p1113`: blank verso with circular British Museum stamp — skip
- `p1114`: blank endleaf — skip

**Exact `--pages` range:** `p0002,p0004-p0135,p1000,p1002-p1112` (245 leaves total: 133 in Vol. I, 112 in Vol. II).

**Scan check:** All 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), 14 full-size leaves (`p0002`, `p0004`, `p0016`, `p0075`, `p0118`, `p0135`, `p1000`, `p1002`, `p1028`, `p1029`, `p1030`, `p1054`, `p1075`, `p1108`, `p1110`, `p1111`, `p1112`), `_scandata.xml` for both volumes (zero `Delete` leaves, zero `hidden_leaves`), and a PIL paper-and-ink pixel-extent height scan across all 252 leaves checked 2026-12-16: **PASS**. Printed pagination runs continuously pp. [1]–132 in Vol. I and pp. [1]–111 in Vol. II with zero missing, duplicated, torn, or unreadable leaves.

## Typography & scan notes
- **18th-century typography:** Long `ſ` throughout (normalize to modern `s`; run `f↔s` sweep during verification).
- **Omit:** Running heads (`The Captain in Love.` with outer-margin Arabic folios), bottom-right catchwords (including catchwords with leading `“` on quoted pages), printer's signatures (`B`, `B 2`, `C`, `D 3`, `G`, etc.) and direction lines (`Vol. I.`, `Vol. II.`), drop-head titles above `LETTER I.` (`p0004`) and `LETTER XXI.` (`p1002`), and handwritten ownership signatures on `p0002` and `p0004`.
- **Headpieces / ornaments:** `images/p0004-1.jpg` (woodcut floral urn headpiece at top of Vol. I p. 1) and `images/p1002-1.jpg` (woodcut floral banner headpiece at top of Vol. II p. 1). Cover image `images/cover.jpg` cropped from Vol. I title page `p0002` (514×1000 px, visually verified).
- **Letter openings:** Large 2-line drop initial (or boxed factotum `W` on `p1002`) followed by full capitals (`AT`, `WAS`, `COME`).
- **Running left-margin quotation marks:** Multi-line quoted speeches and embedded letters carry repeating `“` down the left margin (e.g., `p0075`, `p0118`); transcribe as normal modern quotation blocks per `prompts/_rules.md` / `running_quotes.py`.
- **Dashes:** Solid em-dashes (`—`) in most of the novel, switching to triple hyphens (`---`) in Vol. II gathering `G` (`p1108`–`p1112`); normalize to `—` per `notes/style.md`.
- **Local blemishes to inspect carefully during verification:**
  - `p1028`–`p1030` (Vol. II pp. 27–29): small ink smudge/stain across upper-middle lines; words remain legible in context with letter traces visible (`p1029` lines 1–7: `unfortunate`, `directed`, `more, continued`, `ought you`, `No, it is past`, `tempt you to`, `her dying father`; `p1030` lines 3–7: `I tremble`, `guilty of such`, `recollect`).
  - `p1112` (Vol. II p. 111): tight left binding gutter clips the leftmost edge of the first letter on lines 1–5 (`[l]ord`, `[f]ondness`, `[e]arth`, `[y]our`, `[c]hide`; `lord` confirmed by catchword on `p1111`).
  - Early spotted printer's typos to verify on crops for `[[corr]]`: `p0075` (`will will`), `p1075` (`adandon`).

## Decisions
- Drive cache uploaded 2026-12-16: 8 parts (`pages-001.zip`–`pages-008.zip`, 56.5 MB) in per-book Drive folder `1sV1SIJ1SXy-85yb5hHizL33PVt355rt3`, recorded in `source.json`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 | 2026-12-16 | — | 252 leaves (245 text) | Fetch, prep, completeness PASS, Drive cache, crops (`cover.jpg`, `p0004-1.jpg`, `p1002-1.jpg`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
