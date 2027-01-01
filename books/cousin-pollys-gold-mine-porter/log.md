# Cousin Polly’s Gold Mine — Ann E. Porter (1878)

IA: `cousinpollysgold00port` (The Library of Congress; 130 leaves, 300 ppi, `_jp2.zip`).
Drive cache: folder `cousin-pollys-gold-mine-porter` (`1K7tLuKiIRm_WrqWr7mHAiJ5JCrgUsHBe`, 5 parts, 31.7 MB).
Eligibility: re-checked 2027-01-01: original English novel by Ann E. Porter (Ann Emerson Porter, 1816–1898), published 1878 by Harper & Brothers, New York (Harper’s Library of American Fiction, No. 10). Complete LC scan on IA (`_jp2.zip`, 130 leaves, continuous printed pp. 9–109 on `p0017`–`p0117` with zero gaps). Not in `books` or `rejected` in `data/queue.json` (other `porter` match is printer William Porter in *Ela*). `check_duplicate.py --ia cousinpollysgold00port`: PASS (0 matches >= 10.0% across 421 published novels; highest `charteris-meline`: 0.02% [13/64050]). Web search confirmed no free digital reading edition and no post-1914 trade/scholarly print edition.

## Status
Stage reached: Stage 4 complete (`preflight PASS`) | Next step: `tools/publish.py cousin-pollys-gold-mine-porter`

## Page map
- `p0000`: colour card (`hidden_leaves: [0, 129]`)
- `p0001`: front pastedown / LC shelf-mark
- `p0002`–`p0003`: LC bookplate / marbled endpapers
- `p0004`–`p0006`: blank flyleaves
- `p0007`: printed wrapper front cover (source for `images/cover.jpg`, signed Abbey)
- `p0008`: ad (*Harper’s Library of American Fiction*)
- `p0009`–`p0012`: ads (*Harper’s Library of Select Novels*)
- `p0013`: title page (`kind: "titlepage"`; publisher’s device `p0013-1.jpg`)
- `p0014`: copyright verso
- `p0015`: contents (`kind: "contents"`)
- `p0016`: blank verso (`[[blank]]`)
- `p0017`–`p0020`: Introduction — *The Key-Note to a Life* (pp. 9–12); head-piece `p0017-1.jpg`, tail-piece `p0020-1.jpg`
- `p0021`–`p0037`: Chapter I (pp. 13–29); head-piece `p0021-1.jpg`, tail-piece `p0037-1.jpg`
- `p0038`–`p0052`: Chapter II (pp. 30–44); head-piece `p0038-1.jpg`, tail-piece `p0052-1.jpg`
- `p0053`–`p0062`: Chapter III (pp. 45–54); head-piece `p0053-1.jpg`, tail-piece `p0062-1.jpg`
- `p0063`–`p0070`: Chapter IV (pp. 55–62); head-piece `p0063-1.jpg`, tail-piece `p0070-1.jpg`
- `p0071`–`p0081`: Chapter V (pp. 63–73); head-piece `p0071-1.jpg`, tail-piece `p0081-1.jpg`
- `p0082`–`p0092`: Chapter VI (pp. 74–84); head-piece `p0082-1.jpg`, tail-piece `p0092-1.jpg`
- `p0093`–`p0103`: Chapter VII (pp. 85–95); head-piece `p0093-1.jpg`
- `p0104`–`p0113`: Chapter VIII (pp. 96–105); head-piece `p0104-1.jpg`
- `p0114`–`p0117`: Chapter IX (pp. 106–109); head-piece `p0114-1.jpg`, FINIS tail-piece `p0117-1.jpg`
- `p0118`: blank verso
- `p0119`–`p0122`: publisher’s advertisements
- `p0123`–`p0127`: blank / marbled endpapers
- `p0128`: back cover / LC barcode
- `p0129`: colour card (`hidden_leaves: [0, 129]`)

Scan check: all 4 contact sheets (`sheet-01.jpg`–`sheet-04.jpg`), 17+ full-size leaves, and an adaptive PIL pixel-extent height scan across `p0013`–`p0117` checked 2027-01-01; problems: none. Continuous printed pp. 9–109 match `p0017`–`p0117` exactly, ending with FINIS tail-piece on `p0117`. All short pages are natural chapter ends, copyright, contents, or blank versos.

## Decisions
- `source.hidden_leaves` strictly from IA `_scandata.xml` `addToAccessFormats="false"`: `[0, 129]`.
- Cover image cropped from printed wrapper front cover `p0007` (595×1000 colour wrapper, signed Abbey, title clearly readable).
- Two-column layout throughout body text.
- 19 ornaments cropped (`--gray --max 600`), visually verified, and listed in `book.json` `ornaments`: `p0013-1.jpg`, `p0017-1.jpg`, `p0020-1.jpg`, `p0021-1.jpg`, `p0037-1.jpg`, `p0038-1.jpg`, `p0052-1.jpg`, `p0053-1.jpg`, `p0062-1.jpg`, `p0063-1.jpg`, `p0070-1.jpg`, `p0071-1.jpg`, `p0081-1.jpg`, `p0082-1.jpg`, `p0092-1.jpg`, `p0093-1.jpg`, `p0104-1.jpg`, `p0114-1.jpg`, `p0117-1.jpg`.
- Repeated drop-head book title above `# Introduction.` on `p0017` omitted per `preflight.py`.
- Two unmistakable printer’s errors marked with `[[corr]]` after magnified crop checks: `p0076` `[[corr Lepidoderidra|Lepidodendra]]`, `p0108` `[[corr life.|life]]`.
- All 4 `rare-forms` (`p0019` *natomy*, `p0032` *prehaps*, `p0051` *jining*, `p0056` *solem*) confirmed on the scan as authentic rural New England dialect and kept unmarked.
- Unjudged inline markup edits checked on scan: `p0068` *snaky* confirmed roman (Flash right); `p0071`, `p0082`, `p0114` `[[subtitle]]` confirmed italic (Flash right).
- Judge report spots (`p0044` *raised it/couldn’t buy it*, `p0049` *upon her shoulder*, `p0108` *the life. and works*) all checked on scan.
- `worddiff.py` (`djvu=63553 ours=54567 flagged=17`): zero dropped lines or words; all 17 flagged items are front/back ads, running headers, or OCR noise in `_djvu.txt`.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2027-01-01 | gemini-pro | 104 + 1 blank (`p0013`–`p0117`) | 5 batches, 0 recitation blocks |
| Verify | 2027-01-01 | gemini-flash | 105 (`p0013`–`p0117`) | 5 batches, 9 corrections applied, 0 skipped |
| Judge | 2027-01-01 | gemini-pro | 5 spots on 5 pages | `{'draft': 2, 'verified': 3}`; all 3 report spots confirmed on scan |
| Preflight + worddiff | 2027-01-01 | tools | 105 | `worddiff` clean (0 drops); 2 `[[corr]]`; `epubcheck` 0/0/0; ODT OK |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-01 | `preflight PASS: cousin-pollys-gold-mine-porter v1 — 0 to fix, 0 waived; to look at: hyphen-joins 3, quote-balance 1, image-before-heading 10, rare-forms 4, serial-commas 3 — tools@646e8c295 2027-01-01` | — | First publication (~53,165 words, 105 leaves, 19 ornaments, 2 `[[corr]]`). |
