# The Speaker of the House: A Novel — Angeline Teal (1894)

IA: `speakerofhousean00teal` (The Library of Congress; 260 leaves, 300 ppi).
Eligibility: re-checked 2027-01-01: English novel in one volume (illustrated, 233 numbered pages + publisher advertisements) by Angeline Teal (Chicago: Laird & Lee, Publishers, June 1894, Pastime Series No. 129). Complete 300 ppi Library of Congress scan on IA (`_jp2.zip`, 104.9 MB, 260 leaves). Zero gaps or duplicates in `_scandata.xml` printed numbering (pp. 5–233 continuous across body and plates; ends `THE END.` on p. 233 / `p0243`). `check_duplicate.py --ia speakerofhousean00teal`: PASS, 0 matches >= 10.0% across 421 published novels (highest: `cruel-london-hatton`, 0.00%, 2/43568 shared 8-word sequences). Unrelated to Gardner Teall (`contessas-sister-teall`). No free digital reading edition and no post-1914 print edition found.

## Status
Stage reached: Ready to publish (`preflight PASS`) | Next step: `@publisher` publishes `the-speaker-of-the-house-teal` v1

## Page map
- `p0000` colour card (`addToAccessFormats="false"`, hidden)
- `p0001` front cover (bound board) · `p0002` inside front cover (LOC bookplate/stamp) · `p0003`–`p0006` blank endpapers
- `p0007` original illustrated paper wrapper (cover image source: `images/cover.jpg`) · `p0008`–`p0011` blank
- `p0012` frontispiece plate (unnumbered, signed `Justice`; `images/p0012-1.jpg`, placed after title page via `frontispiece: "p0012-1"`)
- `p0013` title page (`images/p0013-1.jpg` publisher device) · `p0014` blank verso (pencilled call number `PZ3 T2217S`)
- `p0015` (p. 5) Ch. I · `p0026` (p. 16) Ch. II · `p0037` (p. 27) Ch. III · `p0051` (p. 41) Ch. IV
- `p0059` (p. 49) plate (`images/p0059-1.jpg`, “I’ll keep watch of you; never fear.”) · `p0060` (p. 50) blank verso
- `p0063` (p. 53) Ch. V · `p0070` (p. 60) Ch. VI · `p0081` (p. 71) Ch. VII · `p0091` (p. 81) Ch. VIII · `p0101` (p. 91) Ch. IX
- `p0103` (p. 93) landscape plate, rotated 90° CCW in scan (`images/p0103-1.jpg`, rotated upright; “May I go to church with you to-morrow?” he asked Lillian.) · `p0104` (p. 94) blank verso
- `p0114` (p. 104) Ch. X · `p0126` (p. 116) Ch. XI · `p0140` (p. 130) Ch. XII · `p0145` (p. 135) Ch. XIII
- `p0155` (p. 145) plate (`images/p0155-1.jpg`, “What frightful torment now?” he gasped.) · `p0156` (p. 146) blank verso
- `p0162` (p. 152) Ch. XIV · `p0172` (p. 162) Ch. XV · `p0182` (p. 172) Ch. XVI · `p0191` (p. 181) Ch. XVII
- `p0195` (p. 185) plate (`images/p0195-1.jpg`, “Her dark eyes glowed in her pale face.”) · `p0196` (p. 186) blank verso
- `p0203` (p. 193) Ch. XVIII · `p0205` (p. 195) Ch. XIX · `p0222` (p. 212) Ch. XX
- `p0235` (p. 225) landscape plate, rotated 90° CCW in scan (`images/p0235-1.jpg`, rotated upright; “The two men were hurled into the street.”) · `p0236` (p. 226) blank verso
- `p0237` (p. 227) Ch. XXI · `p0243` (p. 233) end of novel (`THE END.`)
- `p0244`–`p0252` publisher advertisements (9 leaves, `reading: false`)
- `p0253`–`p0257` blank endpapers · `p0258` back cover (LOC barcode) · `p0259` colour card (`addToAccessFormats="false"`, hidden)

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), PIL pixel-extent height scan across all 260 leaves, and 23 full-size leaves checked 2027-01-01; problems: none (all short leaves are chapter endings or blank versos of illustration plates; two landscape plates `p0103` and `p0235` rotated 90° CCW in scan and corrected upright in `images/`).

## Decisions
- `source.hidden_leaves`: `[0, 259]` (strictly the two IA `_scandata.xml` leaves with `addToAccessFormats="false"`).
- `images/cover.jpg`: original illustrated red-and-black paper wrapper (`p0007`).
- Google Drive cache folder (`19C Novels/<slug>`): `1Q9Nahd7H-f_n7J2EDSQg3FdgWCyYgaF_` (7 zip parts, 48.5 MB).
- Six full-page illustrations signed `Justice` cropped to `images/` (`p0012-1.jpg`, `p0059-1.jpg`, `p0103-1.jpg`, `p0155-1.jpg`, `p0195-1.jpg`, `p0235-1.jpg`) plus title-page Laird & Lee publisher emblem (`p0013-1.jpg`).
- `p0012` marked `"reading": false` and wired via `"frontispiece": "p0012-1"` so it renders immediately after the title page.
- `p0015` drop-head book title `THE SPEAKER OF THE HOUSE` omitted above `# Chapter I`.
- `p0041` `[[cont]]` removed (confirmed `p0040` ends with a period and `p0041` begins a new paragraph).
- `p0054` `libeling` confirmed as printed (American spelling).
- `p0235` caption confirmed roman (removed spurious `<i>…</i>`).
- `p0242` `<i>Ziemsen</i>` confirmed italic.
- `p0037` `The —th assembly` confirmed as intentional blank ordinal.
- `p0086` `introducin’` confirmed as printed dialect (Irish brogue).
- `keep_hyphens`: `["p0184"]` (`jim-|jams`).
- 6 uncropped descriptive `[[image: ...]]` lines removed from `reading: false` advertisement leaves (`p0244`, `p0245`, `p0246`, `p0250`).
- 18 unmistakable printer’s errors corrected and marked `[[corr printed|corrected]]`:
  - `p0058`: `[[corr me|me.]]`, `[[corr me”|me.”]]`, `[[corr Fontaine|Fontaine.]]`
  - `p0113`: `[[corr is.|is.”]]`
  - `p0120`: `[[corr goveror|governor]]`
  - `p0121`: `[[corr trivialities|trivialities.]]`
  - `p0123`: `[[corr explained|explained.]]`
  - `p0128`: `[[corr entered.|entered]]`
  - `p0150`: `[[corr acompany|accompany]]`
  - `p0165`: `[[corr occasionally|occasionally.]]`
  - `p0167`: `[[corr My|“My]]`
  - `p0180`: `[[corr ’|”]]`
  - `p0197`: `[[corr turing|turning]]`
  - `p0204`: `[[corr advice.|advice,]]`
  - `p0205`: `[[corr seat|seat.]]`
  - `p0224`: `[[corr mind.|mind]]`
  - `p0229`: `[[corr tossd|tossed]]`
  - `p0241`: `[[corr spendid|splendid]]`

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (prep) | 2027-01-01 | coordinator/worker | 260 leaves | IA fetch, contact sheets, height scan, Drive upload, image crops, draft batches |
| Draft | 2027-01-01 | gemini-pro | 235 todo (+ 6 blank) | 10 batches, 0 recitation blocks |
| Verify | 2027-01-01 | gemini-flash | 241 pages | 10 batches, 21 corrections applied, 0 skipped, 0 unapplied |
| Judge | 2027-01-01 | gemini-pro | 13 spots on 10 pages | `{'draft': 11, 'verified': 2}` (6 draft wins were blank-marker format) |
| Worddiff (`p0`) | 2027-01-01 | — | full vol | `djvu=43395 ours=41736 flagged=55` (0 dropped lines or words; all flags are running headers, LC stamps, or ads) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: the-speaker-of-the-house-teal v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, quote-balance 1, misprints 1, rare-forms 1, serial-commas 5, catchwords 1 — tools@2143efc3a 2027-01-01` | — | First publication; `epubcheck` 0/0/0, ODT OK |
