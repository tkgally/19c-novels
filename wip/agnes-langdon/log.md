# Agnes — Mary Langdon (1858)

IA: `agnesnovel00langiala` (University of California Libraries, UCLA; 536 scanned leaves, 400 ppi, Boston: Phillips, Sampson & Company, 1858).
Eligibility: re-checked 2026-12-31. Exact `tools/check_duplicate.py` output:

```
check_duplicate PASS (agnesnovel00langiala): 0 matches >= 10.0% across 406 published novels (highest: berenice-de-lesdernier: 0.02% (10/59423 shared 8-word sequences))
```

## Status
Stage reached: Stage 1 complete | Next step: Stage 2 Pro draft waves (21 batches, `p0013–p0520`, 508 pages).

## Page map
- `p0001`: front cover (rebound dark cloth, no title)
- `p0002–p0003`: patterned University of California endpapers
- `p0004–p0006`: blank leaves
- `p0007`: publisher's advertisement leaf (*Works of Permanent Value*)
- `p0008`: UCLA library bookplate
- `p0009–p0012`: blank leaves / flyleaves (`p0009` bears faint pencil call number)
- `p0013`: **Title page** (p. [3]; library pencil annotation `Pike, Mrs. Mary H. G.` omitted from transcription; full-colour leaf used for `images/cover.jpg`)
- `p0014`: **Copyright page** (p. [4]; entered 1857 by Phillips, Sampson & Co.; stereotyped by Hobart & Robbins, Boston)
- `p0015`: **Chapter I** opening (p. [5], *The Valley Farm*; pencil call number `PS 2587 P63a` and printer's signature `1*` omitted)
- `p0016–p0519`: **Body text**, printed pp. 6–509 (continuous pagination, Chapters I–XXX; closes with `"I did, and he was dead!"`)
- `p0520`: **Author's NOTE.** signed `M. L.` (p. [510])
- `p0521–p0526`: publisher's advertisements (*Phillips, Sampson, & Co.'s Publications.*)
- `p0527–p0529`: blank leaves
- `p0530–p0531`: patterned University of California endpapers (barcode stickers on `p0531`)
- `p0532`: back cover
- (`p0533`: absent from JP2 zip, outside text)
- `p0534`: colour card
- `p0535`: black frame
- `p0536–p0537`: white/blank

No internal blank versos within `p0013–p0520`.
No illustrations or plates in the text.
`source.hidden_leaves`: `[]` (IA provides `scandata.zip` rather than `_scandata.xml`; 0 hidden leaves recorded by `prep_pages.py`).

Scan check: All 14 contact sheets (`sheet-01.jpg` through `sheet-14.jpg`) and 11 full-size leaves (`p0001`, `p0013`, `p0014`, `p0015`, `p0016`, `p0038`, `p0206`, `p0315`, `p0514`, `p0519`, `p0520`) inspected on 2026-12-31. All 536 leaves are 1800 px high (`1032×1800` across all 516 body leaves). Pagination is continuous from p. [5] (`p0015`) through p. 509 (`p0519`), with no missing, duplicated, torn, clipped, or obscured pages.

## Decisions
- Title page (`p0013`) used as `images/cover.jpg` (542×1000, full-colour RGB extracted from `agnesnovel00langiala_0013.jp2`) because the rebound cloth cover (`p0001`) has no title.
- Chapter openings use a tall initial followed by small caps (e.g. `T<sc>he</sc>`, `B<sc>oys</sc>`, `A<sc>gnes</sc>`), confirmed visually on `p0015`, `p0038`, and `p0514`.
- Footnotes appear on several pages (e.g. `p0315` with `*`, `†`, `‡` marks). Printer's signatures (e.g. `1*`, `26*`) and library pencil annotations are omitted.
- Drive cache packed into 20 parts (152.2 MB) and uploaded to subfolder `1a27ZAipNIzbvTun0s8G7-jlg7RpONOEu` (20/20 complete after two transient retries on parts 15 and 19).
- Draft batches prepared: 21 batches (`batch-size 25`, 508 pages: `p0013–p0520`) in `wip/agnes-langdon/draft/batches`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Prep & contact sheets | 2026-12-31 | — | 536 leaves (508 novel) | 14 sheets; all 1800 px tall; continuous pp. 6–509 (`p0016–p0519`) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
