# Scenes at Washington: A Story of the Last Generation — Anonymous [“A Citizen of Baltimore”] (1848)

IA: `scenesatwash00baltrich` (University of California Libraries; 218 leaves in JP2 zip, 500 ppi; New York: Harper & Brothers, 1848).
Eligibility: re-checked 2026-12-30: complete, readable UCal Libraries scan (`scenesatwash00baltrich_jp2.zip`, `_djvu.txt`). Original English novel published 1848. No free digital reading edition on PG, Wikisource, SE, Faded Page, or Online Books Page; no real post-1914 print edition (1970 entry is Wright American Fiction microform; Nabu Press 2011 is POD).

## Status
Stage reached: preflight PASS | Next step: `@verifier` QA review and publication.

## Page map
- `p0001` inside front cover / barcode
- `p0002` John R. Larner bookplate
- `p0003` University of California ex libris bookplate
- `p0004`–`p0006` blank endpapers
- `p0007` title page (`SCENES AT WASHINGTON; A STORY OF THE LAST GENERATION.`)
- `p0008` copyright page (verso of title page)
- `p0009` printed p. [3] (`SCENE AT WASHINGTON.` / `CHAPTER I.`)
- `p0010`–`p0203` printed pp. 4–197 (195 text pages total including `p0009`; `p0203` ends `THE END.`)
  - `p0009` Ch. I (p. [3])
  - `p0023` Ch. II (p. 17)
  - `p0034` Ch. III (p. 28)
  - `p0046` Ch. IV (p. 40)
  - `p0066` Ch. V (p. 60)
  - `p0081` Ch. VI (p. 75)
  - `p0091` Ch. VII (p. 85)
  - `p0097` Ch. VIII (p. 91)
  - `p0118` Ch. IX (p. 112)
  - `p0125` Ch. X (p. 119)
  - `p0138` Ch. XI (p. 132)
  - `p0152` Ch. XII (p. 146)
  - `p0165` Ch. XIII (p. 159)
  - `p0174` Ch. XIV (p. 168)
- `p0204` blank verso (`[[blank]]`)
- `p0205` `Harper’s New Catalogue.` advertisement leaf (dated Nov., 1847)
- `p0206`–`p0211` blank endpapers
- `p0212` library loan slip
- `p0213` library pocket
- `p0214` back cover (blind-stamped cloth, no readable title)
- (`p0215` absent from JP2 zip)
- `p0216`–`p0217` blank
- `p0218`–`p0219` colour cards

Scan check: all 6 contact sheets (`sheet-01.jpg` to `sheet-06.jpg`) and 12 full-size leaves (`p0007`, `p0008`, `p0009`, `p0034`, `p0066`, `p0090`, `p0098`, `p0125`, `p0158`, `p0173`, `p0203`, `p0205`) checked 2026-12-30; pixel dimensions uniform (1141×1800 across all 195 text pages `p0009`–`p0203`); problems: none. Note: IA `scandata.zip` returned HTTP 500 on fetch, so `hidden_leaves` is set to `[]`. No illustrations or ornaments.

## Decisions
- Use title page (`p0007`) for `images/cover.jpg` (634×1000 px, 64 KB) because the cloth binding has no readable title.
- Include `p0205` (`Harper’s New Catalogue`) as `advertisements` (`reading: false`); include `p0204` as `[[blank]]`.
- Keep `p0009` heading `Scene at Washington.` (singular) as printed (`[[center]] Scene at Washington.` / `[[break]]` / `# Chapter I.`), harmonizing `# Chapter I.` with `# Chapter II.`–`# Chapter XIV.`, and note in `notes_on_text`.
- Revert 4 erroneous Flash unjudged inline-markup edits confirmed on scans (`p0061` `œiliads` roman, `p0184` `Cumberland` roman, `p0202` `entrée` roman, `p0205` `<i>gratuitously</i>` italic).
- Revert 3 judge misreads confirmed on magnified crops (`p0024` `incensed` not `ïncensed`, `p0186` `freely` not `fieely`, `p0187` `I` not `l`).
- Mark 3 confirmed printed typos with `[[corr]]`: `p0025` `[[corr shail|shall]]`, `p0053` `[[corr knowlege|knowledge]]`, `p0167` `[[corr engagment|engagement]]`.
- Add `"keep_hyphens": ["p0116"]` (`well-turned`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-30 | `gemini-helium-medium` | 198 | 198/198 direct, 0 fallback, 0 recitation blocks (8 batches) |
| Verify | 2026-12-30 | `gemini-3.8-flash-tiered` | 198 | 28 corrections applied, 0 skipped; 4 unjudged `<i>` edits reverted |
| Judge | 2026-12-30 | `gemini-helium-medium` (fresh blind) | 17 | 21 spots (`verified`: 13, `draft`: 8); 3 misreads reverted after magnified crops |
| Worddiff | 2026-12-30 | `worddiff.py` vs IA `_djvu.txt` | 198 | `djvu=55143 ours=53831 flagged=1` (library loan slip only; 0 dropped lines) |
| Drive cache | 2026-12-30 | `drive_cache.py` | 218 | 8/8 parts in folder `15NHqLJcsH6zBoR6xnkMXC8nYCLdBO9wJ` |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: scenes-at-washington-anon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, quote-balance 7, serial-commas 4, missing-stop 2 — tools@9483ee11f 2026-12-30` | — | Ready for verifier QA |
