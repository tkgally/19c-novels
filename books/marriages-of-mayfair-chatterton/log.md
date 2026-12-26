# The Marriages of Mayfair: A Novel — E. Keble Chatterton (1909)

IA: `marriagesofmayfa00chat` (Thomas Fisher Rare Book Library, University of Toronto; 266 leaves, 300 ppi).
Series: Drury Lane Novels (adapted from the Drury Lane drama of Cecil Raleigh and Henry Hamilton). Toronto: The Copp, Clark Co., Limited [c. 1909]. Printed by Miller, Son, and Compy., Ltd., Finsbury Circus Buildings, E.C.

Eligibility: re-checked 2026-12-26 (`ia.py meta marriagesofmayfa00chat`): `_jp2.zip` (107.5 MB), `_djvu.txt`, `_scandata.xml`, and `.pdf` all present; 266 images, 300 ppi. Title page confirms English novel adapted from the 1908 Drury Lane drama, published c. 1909 (pre-1914 satisfies Rule 5).

## Status
Stage reached: Stage 4 complete (`preflight PASS`, `worddiff` 0 dropped body lines, all observe lists checked on scans) | Next step: coordinator visual check & publish (`tools/publish.py marriages-of-mayfair-chatterton`).

## Page map
- `p0000` — colour card (excluded)
- `p0001` — front cover (maroon cloth with white/cream lettering `THE / MARRIAGES / OF / MAYFAIR`; cropped for `images/cover.jpg`, 644×1000 px) (excluded from text)
- `p0002` — blank flyleaf (excluded)
- `p0003` — blank flyleaf with faint mark at top edge (excluded)
- `p0004` — blank flyleaf (excluded)
- `p0005` — half-title (`THE MARRIAGES OF MAYFAIR`) (drafted)
- `p0006` — publisher advertisement facing title page (`VOL. I. OF “THE DRURY LANE” NOVELS. / The Sins of Society`) (excluded)
- `p0007` — title page (drafted)
- `p0008` — blank verso with IA digitization stamp (excluded)
- `p0009` — Contents (Chapters I–XVII, pp. 9–249) (drafted)
- `p0010` — blank (excluded)
- `p0011` — Dedication (`TO MY SISTER / WITH MY LOVE`) (drafted)
- `p0012` — blank (excluded)
- `p0013`–`p0260` — body text, printed pp. 9–[256] (offset +4; Chapters I–XVII, ending `FINIS` + printer’s colophon on `p0260`) (drafted, 248 leaves)
  - Ch. I: `p0013` (p. 9)
  - Ch. II: `p0028` (p. 24)
  - Ch. III: `p0039` (p. 35)
  - Ch. IV: `p0049` (p. 45)
  - Ch. V: `p0065` (p. 61)
  - Ch. VI: `p0079` (p. 75)
  - Ch. VII: `p0097` (p. 93)
  - Ch. VIII: `p0109` (p. 105)
  - Ch. IX: `p0124` (p. 120)
  - Ch. X: `p0136` (p. 132)
  - Ch. XI: `p0154` (p. 150)
  - Ch. XII: `p0164` (p. 160)
  - Ch. XIII: `p0185` (p. 181)
  - Ch. XIV: `p0202` (p. 198)
  - Ch. XV: `p0217` (p. 213)
  - Ch. XVI: `p0233` (p. 229)
  - Ch. XVII: `p0253` (p. 249)
  - `FINIS` & printer colophon: `p0260` (p. [256])
- `p0261`–`p0263` — blank trailing leaves (note: IA `_scandata.xml` mislabeled these as printed pp. 257–259; `p0261` was drafted as `[[blank]]`)
- `p0264` — back cover, blank cloth (excluded)
- `p0265` — colour card (excluded)

Total drafted leaves: 253 (`p0005,p0007,p0009,p0011,p0013-p0261`).
Total excluded leaves: 13 (`p0000`–`p0004`, `p0006`, `p0008`, `p0010`, `p0012`, `p0262`–`p0265`).

Scan check: all 7 contact sheets (`sheet-01.jpg`–`sheet-07.jpg`), 15 full-size leaves (`p0001`, `p0005`, `p0006`, `p0007`, `p0008`, `p0009`, `p0011`, `p0013`, `p0065`, `p0136`, `p0202`, `p0253`, `p0260`, `p0261`, `p0262`), and a pixel-extent height scan across all body leaves checked 2026-12-26; problems: none. All 11 shorter-span body leaves correspond to chapter openings. No illustrations or ornaments inside the text.

## Decisions
- Use front cover (`p0001`) for `images/cover.jpg` (title is clearly readable in white/cream lettering on maroon cloth).
- Exclude `p0006` (advertisement for *The Sins of Society*, Vol. I of the Drury Lane Novels) from transcription.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 prep | 2026-12-26 | — | 266 leaves (253 to draft) | IA fetch, greyscale prep, contact sheets, full-size + pixel-extent check, cover crop, Drive cache, prepare-draft |
| Stage 2 draft | 2026-12-26 | Gemini Pro | 253 leaves (11 batches) | 0 recitation blocks; `check-draft` 253/253 complete; `normalize.py` changed 118 files |
| Stage 3 verify | 2026-12-26 | Gemini Flash | 253 leaves (11 batches) | 1 correction applied (`p0226`, confirmed on scan); 0 judge spots |
| Stage 4 checks | 2026-12-26 | main/worker | 253 leaves | `worddiff.py`: 0 dropped body lines; 13 compositor errors marked `[[corr]]` after scan checks; `p0013` drop-head title removed; `p0011` `kind: dedication` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-26 | `preflight PASS: marriages-of-mayfair-chatterton v1 — 0 to fix, 0 waived; to look at: hyphen-joins 1, quote-balance 1, accents 1, rare-forms 10, serial-commas 1 — tools@7b4b48a9f 2026-12-26` | — | Ready for visual check & publish |
