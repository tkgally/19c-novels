# The Royal Legend: A Tale — Anonymous (1808)

IA: `royallegendtale00londiala` (University of California Libraries / UCLA Special Collections; 216 leaves: `p0001`–`p0212`, `p0214`–`p0217`; no leaf 0 or 213 in JP2/scandata).
Eligibility: checked 2026-12-19: original English satirical novel published anonymously in 1808 (London: Printed by Ballintine and Law, Duke-street, Adelphi, Strand: for Effingham Wilson, Paternoster-row); complete, crisp 600 ppi UCLA scan on IA; no free digital reading edition elsewhere; no post-1914 print edition; published before 1914 (Rule 5).

## Status
Stage reached: Stage 1 complete (fetched, inspected, cached to Google Drive, cover cropped, draft batches prepared) | Next step: Stage 2 draft (`Model: "pro"`) on `p0007`–`p0208`.

## Page map
- `p0001` front cover (plain half tan calf and brown paper boards, no title)
- `p0002` UCLA Children’s Book Collection bookplate
- `p0003`–`p0006` blank endpapers
- `p0007` title page (`THE / ROYAL LEGEND. / A TALE.`) — used for `images/cover.jpg`
- `p0008` blank verso
- `p0009`–`p0010` Motto (`MOTTO.`, unnumbered; quotation from Shakespeare, *King Henry IV*)
- `p0011`–`p0015` Preface (`PREFACE.`, pp. [1]–5)
- `p0016` blank verso (p. [6])
- `p0017`–`p0027` Introduction (`INTRODUCTION.`, pp. [7]–17)
- `p0028` blank verso (p. [18])
- `p0029`–`p0031` opening section (`THE ROYAL LEGEND.`, pp. [19]–21; opens with six rows of asterisks simulating manuscript lacunae)
- `p0032`–`p0042` Part the Third (pp. 22–32; printed pagination continuous; “Part the First” / “Part the Second” omitted as part of the fragmentary-manuscript conceit; p. 73 explicitly refers back to “the close of Part the Second”)
- `p0043`–`p0058` Part the Fourth (pp. 33–48)
- `p0059`–`p0075` Part the Fifth (pp. 49–65)
- `p0076`–`p0095` Part the Sixth (pp. 66–85)
- `p0096`–`p0109` Part the Seventh (pp. 86–99)
- `p0110`–`p0114` Part the Eighth (pp. 100–104)
- `p0115`–`p0130` The Loves of Eliza and Rodolph (pp. 105–120; inset tale read by the prince)
- `p0131`–`p0205` The Chapel of St. Clothair (pp. 121–195; inset tale plus brief concluding return to the prince on pp. 193–195, ending `THE END.`)
- `p0206` blank verso (p. [196])
- `p0207`–`p0208` publisher’s advertisements (`Just published by E. WILSON, Paternoster-row:` and `Now publishing, every Fortnight, in Parts...`)
- `p0209`–`p0211` blank endpapers / back pastedown (pencil shelfmark)
- `p0212` back cover
- `p0214`–`p0217` colour cards and white cards (`addToAccessFormats=false` in `scandata.xml`)

Scan check: all 6 contact sheets (`sheet-01.jpg`–`sheet-06.jpg`) and 14 full-size leaves (`p0007`, `p0009`, `p0011`, `p0017`, `p0029`, `p0032`, `p0057`, `p0097`, `p0115`, `p0131`, `p0162`, `p0193`, `p0205`, `p0207`) checked 2026-12-19, plus pixel-extent height/width/margin scan across all 216 leaves. Printed page numbers run continuously from [1] (`p0011`) through 195 (`p0205`) with formula `printed_page = leaf_num - 10`; no missing, duplicated, torn, clipped, or obscured leaves. Modern round `s` throughout (no long `ſ`), no catchwords, printer’s signatures only (`B`–`K`). No illustrations or pictorial ornaments (only standard typographic rules).

## Decisions
- `source.hidden_leaves`: `[0, 214, 215, 216, 217]` — `scandata.xml` starts at `leafNum="1"` (no leaf 0) and marks leaves 214–217 `addToAccessFormats="false"`, so including `0` aligns `render_html.py`’s `n` index with IA’s 0-indexed BookReader (`p0001` → `n0`, `p0007` → `n6`, `p0012` → `n11` = p. 2, verified against `royallegendtale00londiala_page_numbers.json`).
- `images/cover.jpg`: cropped from full-colour title page (`p0007`) because the front board (`p0001`) has no title lettering.
- Transcribed leaf range: `p0007`–`p0208` (202 leaves: title page through publisher’s advertisements, excluding front/back boards, library bookplate, blank endpapers, and colour/white cards).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
