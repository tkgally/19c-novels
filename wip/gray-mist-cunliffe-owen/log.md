# Gray Mist — Marguerite Cunliffe-Owen (1906)

IA: `graymistnovelbya00cunluoft` (Robarts - University of Toronto; 314 leaves, `p0001`–`p0310` and `p0312`–`p0315`; no `p0000` or `p0311`, no `_scandata.xml` on IA — `graymistnovelbya00cunluoft_page_numbers.json` fetched).
Eligibility: re-checked 2027-01-02: `check_duplicate.py` PASS (0 matches ≥ 10.0% across 451 published novels; highest: `prophets-landing-dix`, 0.01%, 3/48996 shared 8-word sequences).

## Status
Stage reached: Stage 1 complete (prepared, inspected, images cropped, cached to Google Drive) | Next step: Stage 2 draft (`ocr_batch.py prepare-draft`)

## Page map
- `p0001`: front cover (cloth, gold-stamped title; saved as `images/cover.jpg`)
- `p0002`: University of Toronto Library bookplate
- `p0003`: front flyleaf with handwritten ownership note (Nov. 27, 1906)
- `p0004`: blank verso
- `p0005`: front free endpaper with handwritten note (Nov. 27, 1906)
- `p0006`: IA digitization stamp verso
- `p0007`: blank back of frontispiece
- `p0008`: frontispiece plate (printed sideways, rotated 270° CCW): *The Road to the Pardon* (`images/frontispiece.jpg`)
- `p0009`: tissue guard (show-through of title page)
- `p0010`: blank verso of tissue guard
- `p0011`: title page (*Gray Mist / A Novel / By the Author of “The Martyrdom of an Empress” / Harper & Brothers Publishers / New York and London / 1906*)
- `p0012`: copyright page (`Copyright, 1906, by HARPER & BROTHERS. Published October, 1906.`) + library stamp
- `p0013`: list of Illustrations (4 plates)
- `p0014`: blank verso
- `p0015`: half-title (*GRAY MIST*)
- `p0016`: blank verso
- `p0017`: introductory poem (*ARMORICA FIDES*, signed M. M.)
- `p0018`: Author’s Note
- `p0019`–`p0098`: printed pp. 1–80 (Chapter I opens `p0019`)
- `p0099`: plate facing p. 80: *AL LOÄR’S LITTLE WAYSIDE INN* (`images/plate-080.jpg`)
- `p0100`: blank back of plate
- `p0101`–`p0182`: printed pp. 81–162
- `p0183`: plate facing p. 162: *THE CURÉ’S LITTLE POSTERN DOOR* (`images/plate-162.jpg`)
- `p0184`: blank back of plate
- `p0185`–`p0252`: printed pp. 163–230
- `p0253`: plate facing p. 230: *THE BACK OF LANÄIK’S HOUSE* (`images/plate-230.jpg`)
- `p0254`: blank back of plate
- `p0255`–`p0306`: printed pp. 231–282 (`p0305` = p. 281; `p0306` = unnumbered p. 282, ends “THE END”)
- `p0307`–`p0310`, `p0312`–`p0315`: blank rear flyleaves, library card pocket (`p0309`), rear paste-down/cover (`p0314`–`p0315`)

Draft ranges (excluding blank backs of plates & non-reading front/back matter):
- Front matter: `p0011-p0013,p0015,p0017-p0018`
- Body: `p0019-p0098,p0101-p0182,p0185-p0252,p0255-p0306`
- Plates (no body prose): `p0008` (frontispiece), `p0099`, `p0183`, `p0253`
- Blank versos inside text: `p0100`, `p0184`, `p0254`

Scan check: all 8 contact sheets (`sheet-01.jpg`–`sheet-08.jpg`) and 16 full-size leaves (`p0001`, `p0008`, `p0009`, `p0011`, `p0012`, `p0013`, `p0015`, `p0017`, `p0018`, `p0019`, `p0098`, `p0099`, `p0100`, `p0101`, `p0150`, `p0182`, `p0183`, `p0184`, `p0251`, `p0252`, `p0253`, `p0306`) checked 2027-01-02; problems: none. Printed page numbers run continuously from 1 (`p0019`) to 282 (`p0306`) with zero missing, duplicated, clipped, obscured, or torn leaves.

## Decisions
- Cover image: `images/cover.jpg` cropped from `p0001` (embossed cloth cover with crisp gold title).
- All 4 author water-color plates extracted in full colour and cropped cleanly with `tools/crop_image.py` (longest side ≤ 1000 px): `frontispiece.jpg` (rotated 270° CCW from sideways `p0008`), `plate-080.jpg` (`p0099`), `plate-162.jpg` (`p0183`), `plate-230.jpg` (`p0253`).
- `source.hidden_leaves` left empty because IA has no `_scandata.xml` (`curl` returned 404).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
