# The Young Traveller — G. R. Hoare (1812)

IA: `youngtravelleror00hoariala` (University of California Libraries / UCLA; 160 leaves, 600 ppi).
Eligibility: checked 2026-12-19 (per `data/queue.json`): original English juvenile novel published in 1812 (London: Printed for J. Harris, corner of St. Paul’s Church-yard); complete 600 ppi UCLA scan with `_jp2.zip`; not in Project Gutenberg, Standard Ebooks, Wikisource, Faded Page, A Celebration of Women Writers, or Penn Online Books Page; no post-1914 real print edition (only POD scan replicas). Publication before 1914 satisfies Rule 5.

## Status
Stage reached: Stage 2 complete (144/144 drafted: 8 Pro direct + 136 `ocr_fallback.py`, normalized; 6 verify batches prepared) | Next step: Stage 3 Flash verification (`batch-01.md`–`batch-06.md`)

## Page map
- `p0001`: marbled front cover (no title)
- `p0002`: front pastedown (Olive Percival ex-libris bookplate; UCLA Children’s Book Collection bookplate)
- `p0003`: blank endpaper (pencil note)
- `p0004`: ink presentation inscription (“Mary Robinson / Presented to her by Mrs. Ranshan”)
- `p0005`–`p0007`: blank endpapers
- `p0008`: engraved frontispiece (“The Young Traveller.” / “Etienne tapping gently at the casement desired the terrified Annette not to be alarmed.” vide P. 95. / Published June 15. 1812. by J. Harris, corner of St. Pauls Ch. Yard.)
- `p0009`: title page (`THE YOUNG TRAVELLER: OR ADVENTURES OF ETIENNE IN SEARCH OF HIS FATHER. A TALE FOR YOUTH. By G. R. HOARE... LONDON: PRINTED FOR J. HARRIS, CORNER OF ST. PAUL’S CHURCH-YARD. 1812.`)
- `p0010`: title-page verso (`H. Bryer, Printer, Bridewell Hospital, London.`)
- `p0011`–`p0020`: Introduction (pp. [iii]–xii)
- `p0021`–`p0037`: Chapter I (pp. [1]–17)
- `p0038`–`p0054`: Chapter II (pp. 18–34)
- `p0055`–`p0077`: Chapter III (pp. 35–57)
- `p0078`–`p0100`: Chapter IV (pp. 58–80)
- `p0101`–`p0123`: Chapter V (pp. 81–103)
- `p0124`–`p0151`: Chapter VI (pp. 104–131; ends “THE END.” + `H. Bryer, Printer, Bridge-Street, Blackfriars, London.`)
- `p0152`–`p0155`: blank rear endpapers
- `p0156`: marbled rear cover
- `p0158`–`p0161`: Color Cards / White Cards (`hidden_leaves: [158, 159, 160, 161]` in `scandata.xml`; leaves 0 and 157 are absent from `_jp2.zip`)

Scan check: all 4 contact sheets (`sheet-01.jpg`–`sheet-04.jpg`), 14 full-size leaves (`p0008`, `p0009`, `p0010`, `p0011`, `p0020`, `p0021`, `p0022`, `p0038`, `p0055`, `p0078`, `p0101`, `p0124`, `p0148`, `p0151`), `scandata.xml` (0 `Delete` leaves; only `p0158`–`p0161` marked `addToAccessFormats="false"`), and a pixel-extent scan across all 160 leaves (widths 1040–1151, height 1800, 0 dimension outliers, 0 short/blank gaps in `p0011`–`p0151`) checked 2026-12-20; problems: none.

## Decisions
- `images/cover.jpg`: cropped from full-colour title page (`p0009`) because front cover (`p0001`) is marbled paper with no readable title.
- `images/p0008-1.jpg`: cropped from full-colour frontispiece (`p0008`), linked via `frontispiece: "p0008-1"`.
- Draft range set to `8-151` (144 leaves: frontispiece, title page, verso, Introduction pp. [iii]–xii, Chapters I–VI pp. [1]–131).
- Modern round `s` throughout (no long `ſ`); geographical/historical footnotes (`*`, `†`) appear throughout the text; epigraphs carry running left-margin quotation marks.
- Recitation filter hit on `p0012` and `p0037` during direct Pro drafting; routed all 136 remaining leaves (`p0012`–`p0032`, `p0037`–`p0151`) through `tools/ocr_fallback.py` (Tesseract `--psm 4 -l eng` + 6 Pro JSONL correction subagents), applied with 0 skipped patches.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (fetch, prep, scan check, Drive cache, crops, draft prep) | 2026-12-20 | hoare | p0001–p0161 (text p0008–p0151) | Clean 600 ppi UCLA scan; 0 issues |
| Stage 2 (Pro direct + `ocr_fallback.py`) | 2026-12-20 | pro + tesseract | p0008–p0151 (144 leaves) | 8 direct (`p0008`–`p0011`, `p0033`–`p0036`) + 136 fallback (`p0012`–`p0032`, `p0037`–`p0151`); 0 skipped patches; 144/144 complete |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
