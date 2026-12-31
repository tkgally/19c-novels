# Transplanted Manners: A Novel — log

- **Slug:** `transplanted-manners-evans`
- **Author:** Elizabeth Edson Gibson Evans (printed on title page: "ELIZABETH E. EVANS")
- **Year / Publisher:** 1895, London: Swan Sonnenschein & Co., Paternoster Square (`Printed by Cowan & Co., Ltd., Perth.`)
- **IA item:** `cu31924021982859` (Cornell University Library, 184 leaves, `_jp2.zip` 80.5 MB)
- **Status:** Stage 4 complete — **ready to publish** (`preflight PASS`).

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

## Stage 2–3: Draft, verify, blind judge
- 172 leaves drafted (`p0007`–`p0010`, `p0012`–`p0179`), plus `p0011.txt` (`[[blank]]`) = **173 page files**, **61,493 words** (excluding markup).
- **OCR fallback pages (57):** `p0010`, `p0038`–`p0057`, `p0083`–`p0107`, `p0145`, `p0147`, `p0149`–`p0157` (Tesseract + Gemini Pro JSONL corrections, then Flash second pass + blind Pro judging).
- **Blind judge (`judge/report.txt`):** 6 spots on 6 pages (`{'verified': 4, 'draft': 2}`).
  - `p0158 #1` (`draft`, `sure: high`): magnified crop confirmed printed `poor boy,` followed by capitalized `Yes,` — marked `poor boy[[corr ,|.]] Yes,`.
  - `p0165 #1` (`draft`, `sure: medium`): magnified crop showed a faint broken hyphen between `pass` and `key` — kept `pass-key`.
- **Unjudged verify edits (3):**
  - `p0107` (`[[cont]]` added): confirmed against `p0106` ending (`and looking out of the window,`).
  - `p0092` (removed `<i>` around `Childhood and youth are vanity!`): confirmed roman on scan.
  - `p0152` (removed `<i>` around `rôles`): confirmed roman on scan.

## Stage 4: Worddiff, scan spot-checks, preflight
- **`worddiff.py`:** `djvu=62929 ours=62163 flagged=1` — only flagged item is skipped front library bookplate/barcode/IA notice before `p0007`. **0 dropped lines or sentences.**
- **Magnified crop checks from `preflight.py` observe lists:**
  - `p0063` (`reason. or`): dust speck on scan, not a period — removed period.
  - `p0082` (`facination`): genuinely printed typo — marked `[[corr facination|fascination]]`.
  - `p0107` (`yourself!’`): genuinely printed single closing quote after opening double quote `“` — marked `yourself![[corr ’|”]]`.
  - `p0087` (`<i>debutante</i>`) and `p0128` (`roles`): genuinely printed without accents — kept as printed.
  - `p0038` (`<i>é niente,</i>`, `<i>é molto.</i>`): Italian printed with acute `é` — kept as printed.
  - `p0057`–`p0059` (`Mdlle. de`): benign abbreviation — no action needed.
  - `p0172` (`com-|prehension`) and `p0174` (`punish-|ment`): hyphens removed cleanly.
- **`[[corr]]` count:** **3** scan-verified printer’s errors (`p0082`, `p0107`, `p0158`).
- **Image rename:** `images/title-device.jpg` → `images/p0010-1.jpg` (listed in `book.json` `ornaments`).
- **Waiver:** `hidden-front-reading` on `d003 (p0009)` (`Epigraph`), because the Cicero epigraph is printed on the verso facing the title page (`p0010`) and `compile_book.py` keeps pre-titlepage divisions in the JSON only (noted in `omitted_from_reading`).
- **Preflight stamp:** `preflight PASS: transplanted-manners-evans v1 — 0 to fix, 1 waived; to look at: hyphen-joins 3, accents 3, serial-commas 2, lowercase-after-stop 7 — tools@23b659d0a 2026-12-31` (`epubcheck` 0/0/0, LibreOffice ODT ok).
