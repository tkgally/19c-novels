# Transplanted Manners: A Novel — log

- **Slug:** `transplanted-manners-evans`
- **Author:** Elizabeth Edson Gibson Evans (printed on title page: "ELIZABETH E. EVANS")
- **Year / Publisher:** 1895, London: Swan Sonnenschein & Co., Paternoster Square (`Printed by Cowan & Co., Ltd., Perth.`)
- **IA item:** `cu31924021982859` (Cornell University Library, 184 leaves, `_jp2.zip` 80.5 MB)
- **Status:** Stage 1 complete — ready for Stage 2 (`prepare-draft`).

## Duplicate check
- `queue.json` check: no other books by Elizabeth Edson Gibson Evans in `books` or `rejected` (only Ambrose Evans in `rejected`).
- `tools/check_duplicate.py` on `cu31924021982859_djvu.txt`: **PASS** — 0 matches >= 10.0% across 401 published novels (highest: `academician-erroll`: 0.00%, 3/62707 shared 8-word sequences).

## Scandata & hidden leaves
- Total leaves in `cu31924021982859_scandata.xml`: 184 (`p0000`–`p0183`).
- `addToAccessFormats="false"` hidden leaves: **none** (`hidden_leaves: []`).

## Leaf / page map
Offset: printed page *n* = leaf `p{n+11:04d}` (e.g., p. 1 = `p0012`, p. 168 = `p0179`).

| Leaves | Contents | Draft? |
|---|---|---|
| `p0000` | Plain dark cloth front cover (no readable title) | skip |
| `p0001` | Cornell University Library bookplate | skip |
| `p0002` | Barcode / Cornell University Library stamp | skip |
| `p0003` | Internet Archive Cornell notice | skip |
| `p0004` | Flyleaf with handwritten inscription ("Andrew D. White. / from the Author.") | skip |
| `p0005`–`p0006` | Blank endpapers | skip |
| `p0007` | Advertisement leaf ("BY THE SAME AUTHOR.") | draft (or `reading: false`) |
| `p0008` | Half-title ("TRANSPLANTED MANNERS") | draft |
| `p0009` | Epigraph page (Cicero: *De Amicitia*, Latin & English) | draft |
| `p0010` | Title page (Swan Sonnenschein & Co. device `images/title-device.jpg`) | draft |
| `p0011` | Blank verso of title page | skip or `[[blank]]` |
| `p0012`–`p0179` | Novel body, printed pp. 1–168 (ends "THE END." / "Printed by Cowan & Co., Ltd., Perth.") | draft |
| `p0180`–`p0182` | Blank endpapers | skip |
| `p0183` | Plain dark cloth back cover | skip |

**Draft range:** `p0007-p0010,p0012-p0179` (172 leaves total; or `p0007-p0179` with `p0011` as `[[blank]]`).

## Visual inspection & completeness
- Inspected all 5 contact sheets (`sheet-01.jpg`–`sheet-05.jpg`), plus full-size leaves: `p0000`, `p0004`, `p0005`, `p0006`, `p0007`, `p0008`, `p0009`, `p0010`, `p0011`, `p0012`, `p0013`, `p0060`, `p0088`, `p0100`, `p0139`, `p0140`, `p0175`, `p0179`, `p0183`.
- Automated dimension & bounding-box height scan across all 168 body leaves (`p0012`–`p0179`): uniform 1155×1800 px, text heights 1555–1767 px (shortest `p0088` and tallest `p0139` visually verified clean).
- Zero torn corners, clipped lines, missing/duplicated page numbers, or plates/illustrations in body text.
- **Structure note:** No numbered chapters — continuous diary/letter narrative with blank-line breaks and one final titled section `"FIVE YEARS LATER."` at printed p. 164 (`p0175`).

## Images
- `images/cover.jpg`: Full-page colour crop of title page `p0010` (642×1000), since front cover `p0000` is plain dark cloth without readable lettering. Visually verified.
- `images/title-device.jpg`: Greyscale crop of Swan Sonnenschein & Co. publisher’s device ("ARDVA QVÆ PVLCRA") on `p0010` (251×334). Visually verified.
- No body illustrations or plates.
