# Abraham Page, Esq.: A Novel — John Saunders Holt (1868)

IA: `cu31924022250413` (Cornell University Library; 368 leaves).
Eligibility: re-checked 2026-12-30: English novel (1868, Philadelphia: J. B. Lippincott & Co., copyright 1868 by John S. Holt); complete 300 ppi Cornell scan on IA (`cu31924022250413_jp2.zip`, 368 leaves, 0 hidden, 0 deleted, all leaves 1086×1800, no size outliers); no free digital reading edition found on Gutenberg/Wikisource/Standard Ebooks/Faded Page/Online Books Page; web search shows only Kessinger, Forgotten Books, and Creative Media Partners POD scan replicas, no post-1914 reset print edition; author John Saunders Holt (1826–1886) died >70 years ago.

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: publish (`publisher`)
Status: ready to publish

## Page map
- `p0000`: dark cloth front cover with blind-stamped Cornell emblem (skipped)
- `p0001`: front pastedown with Cornell University Library bookplate (skipped)
- `p0002`–`p0003`: library barcode / PD notice (skipped)
- `p0004`–`p0005`: blank leaves (skipped)
- `p0006`: title page (unnumbered, p. [1])
- `p0007`: copyright notice verso (unnumbered, p. [2])
- `p0008`–`p0009`: Contents (pp. 3–4)
- `p0010`–`p0019`: Preface, by Mr. Page’s Executor (pp. 5–14, signed John Capelsay, of Natchez, Executor)
- `p0020`–`p0359`: Chapters I–XXXII (pp. 15–354; printed folio = leafNum − 5)
- `p0360`–`p0366`: blank endpapers (skipped)
- `p0367`: dark cloth back cover (skipped)

Scan check: all 10 contact sheets and 12 full-size leaves (`p0006`, `p0007`, `p0008`, `p0009`, `p0010`, `p0019`, `p0020`, `p0080`, `p0160`, `p0240`, `p0320`, `p0359`) checked 2026-12-30; problems: none (all 368 leaves uniform 1086×1800, crisp legibility, continuous pagination pp. 3–354).

## Decisions
- `images/cover.jpg` taken from full-colour title page `p0006` (outer cover `p0000` has no readable title). Carousel kind: `title`.
- `images/p0006-1.jpg` cropped cleanly from `p0006` (J. B. Lippincott & Co. publisher’s device, re-centered and verified visually).
- Single-volume novel (`volumes: 1`), 354 transcribed leaves (`p0006`–`p0359`), Drive cache uploaded to subfolder `1G9vRehjyJQrPayUJyiZg4HvCjuURW3EO` (13 zip parts, 96.6 MB).
- Removed drop-head title `LIFE AND OPINIONS OF ABRAHAM PAGE, ESQ.` above `# Chapter I.` on `p0020` so it does not fall into the Preface division.
- `keep_hyphens`: `["p0221"]` for `pot-rack!`.
- Reverted 12 of 13 unjudged Flash inline-markup edits after visual inspection on scan pages (`p0024`, `p0042`, `p0049`, `p0056`, `p0059`, `p0069`, `p0113`, `p0118`, `p0151`, `p0188`, `p0275`, `p0291`); kept `p0190` (`<i>i e?</i>)`).
- Verified all 3 `[[cont]]` removals (`p0140`, `p0245`, `p0265`) — all correct.
- Confirmed 11 genuine printer’s errors on scan pages and marked `[[corr]]`: `p0022` (`congregatiou`→`congregation`), `p0104` (`thown`→`thrown`), `p0119` (`againt`→`against`), `p0160` (`be`→`he`), `p0260` (`moral,`→`moral`), `p0268` (`‘`→`“`), `p0269` (`Trust`→`“Trust`), `p0297` (`socities`→`societies`), `p0328` (`auy`→`any`), `p0338` (`perfect`→`perfect.`), `p0341` (`loug`→`long`). Removed ink speck in `p0065` (`nine. years` → `nine years`). Kept real words/dialect unmarked (`p0046` `lauds`, `p0087` `enduing`, `p0109` `hilling`, `p0165` `mis-tuss`/`pertect`, `p0171` `rehearing`, `p0271` `lecturin’`). Confirmed `p0114` `trade. But` is a period with a high ink speck (magnified crop).

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-30 | Gemini Helium Medium (Pro) | 354/354 | 5 helpers + main (`batch-15`), 0 recitation blocks, 0 fallback pages |
| Verify | 2026-12-30 | `gemini-3.8-flash-tiered` | 354/354 | 12 helpers (strict 5-page groups), 95 corrections applied, 0 skipped, 0 length outliers |
| Judge | 2026-12-30 | Gemini Helium Medium (Pro) | 58/58 (78 spots) | 2 fresh blind judges: draft 71, verified 7 |
| Preflight | 2026-12-30 | `tools/preflight.py` | 354 | `PASS` (0 to fix, 0 waived; epubcheck 0/0/0; ODT OK) |
| Worddiff | 2026-12-30 | `tools/worddiff.py` | 354 | `djvu=106454 ours=103827 flagged=24` (all Cornell bookplate/PD notice or running heads; 0 dropped lines) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-30 | `preflight PASS: abraham-page-esq-holt v1 — 0 to fix, 0 waived; to look at: hyphen-joins 9, rare-forms 7, catchwords 1 — tools@0998147c1 2026-12-30` | — | Ready to publish |
