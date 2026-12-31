# Agnes — Mary Langdon (1858)

IA: `agnesnovel00langiala` (University of California Libraries, UCLA; 536 scanned leaves, 400 ppi, Boston: Phillips, Sampson & Company, 1858).
Eligibility: re-checked 2026-12-31. Exact `tools/check_duplicate.py` output:

```
check_duplicate PASS (agnesnovel00langiala): 0 matches >= 10.0% across 406 published novels (highest: berenice-de-lesdernier: 0.02% (10/59423 shared 8-word sequences))
```

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: `@coordinator` publish (`publish.py`), ledger/metrics update, and commit.

## Page map
- `p0001`: front cover (rebound dark cloth, no title)
- `p0002–p0003`: patterned University of California endpapers
- `p0004–p0006`: blank leaves
- `p0007`: publisher's advertisement leaf (*Works of Permanent Value*)
- `p0008`: UCLA library bookplate
- `p0009–p0012`: blank leaves / flyleaves (`p0009` bears faint pencil call number)
- `p0013`: **Title page** (p. [3]; library pencil annotation `Pike, Mrs. Mary H. G.` omitted from transcription; full-colour leaf used for `images/cover.jpg`)
- `p0014`: **Copyright page** (p. [4]; entered 1857 by Phillips, Sampson & Co.; stereotyped by Hobart & Robbins, Boston; `reading: false`)
- `p0015`: **Chapter I** opening (p. [5], *The Valley Farm*; drop-head `AGNES.`, pencil call number `PS 2587 P63a`, and printer's signature `1*` omitted)
- `p0016–p0519`: **Body text**, printed pp. 6–509 (continuous pagination, Chapters I–XXX; closes with `"I did, and he was dead!"`)
- `p0520`: **Author's NOTE.** signed `M. L.` (p. [510]; `kind: "notes"`, `reading: true`)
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
- Stage 4 crop-verified edits:
  - 15 `[[corr]]` printer's error corrections: `p0034` (`become`→`became`), `p0035` (`bag-out`→`bag out`), `p0036` (`‘`→`“`), `p0038` (`smashed`→`smashed.`), `p0075` (`sharply`→`sharply.`, `hav`→`have`), `p0079` (`destination`→`destination.`), `p0211` (`snrprise`→`surprise`), `p0240` (`beat.`→`beat,`), `p0276` (`gréat`→`great`), `p0283` (`leaye`→`leave`, `tc`→`to`), `p0368` (`halycon`→`halcyon`), `p0401` (`perhaps.`→`perhaps,`), `p0490` (`way`→`way.`).
  - Removed erroneous `[[cont]]` tags after `<verse>`/`<p>` on `p0037`, `p0342`, and `p0373`.
  - Reverted Flash's incorrect italicization of `it cannot be!` on `p0256` (printed roman); kept `<i>that day</i>` (`p0421`) and `<i>my wife</i>` (`p0454`).
  - Removed drop-head title `[[center]] AGNES.` above `# Chapter I.` on `p0015`.
  - Observe items checked and left unmarked as printed: `p0014` `FOUNDERY`, all 9 `rare-forms` (authentic dialect: `bakin’`, `frettin’`, `quotin’`, `solly`, `cally`, `s’fficient`, `managin’`, `trank`, `pretendin’`), `p0484` `like His` (reverent pronoun), `p0517` short letter quotes, `p0413→p0414` (`wrong—”` / `“Wrong!`).
- `worddiff.py` vs. `agnesnovel00langiala_djvu.txt`: `djvu=137374 ours=132383 flagged=27` — 0 dropped lines or sentences (all 27 flags are front ads/bookplate, spaced running headers, or back ads after `p0520`).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Prep & contact sheets | 2026-12-31 | — | 536 leaves (508 novel) | 14 sheets; all 1800 px tall; continuous pp. 6–509 (`p0016–p0519`) |
| Draft | 2026-12-31 | Pro | 508 | 21 batches |
| Verify + judge | 2026-12-31 | Flash + Pro | 508 | 12 Flash corrections, 5/5 judge spots |
| Stage 4 preflight | 2026-12-31 | — | 508 | `worddiff` 0 dropped; 15 `[[corr]]` edits; `epubcheck` 0/0/0; ODT OK |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-31 | `preflight PASS: agnes-langdon v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, joins 1, quote-balance 7, accents 4, rare-forms 9, serial-commas 3, missing-stop 1, catchwords 1 — tools@91249119d 2026-12-31` | — | Ready for publish |
