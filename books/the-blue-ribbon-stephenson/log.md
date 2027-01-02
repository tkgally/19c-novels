# The Blue Ribbon — Eliza Tabor Stephenson (1874)

IA: blueribbonnovel00stepuoft (Robarts - University of Toronto; 646 leaves, 400 ppi; no `_scandata.xml`, `hidden_leaves: []`).
Eligibility: re-checked 2027-01-02:
- `check_duplicate.py` on full `_djvu.txt`: PASS — 0 matches ≥ 10.0% across 446 published novels (highest: `road-of-living-men-comfort`: 0.03%, 23/91196 shared 8-word sequences).
- **Important scan finding (sammelband):** The Robarts bound volume contains **three separate novels**:
  1. *The Blue Ribbon: A Novel*, Eliza Tabor Stephenson (New York: Harper & Brothers, 1874) — leaves `p0007`–`p0151` (printed pp. [7]–149, ends `THE END.` on `p0151`).
  2. *Joan: A Tale*, Rhoda Broughton (New York: D. Appleton and Company, 1877) — leaves `p0153`–`p0368` (excluded).
  3. *A Princess of Thule: A Novel*, William Black (New York: Harper & Brothers, 1874) — leaves `p0369`–`p0640` (excluded).
- Only `p0007`–`p0151` (145 leaves, 60 chapters) are transcribed. For `worddiff.py`, a sliced OCR file `/tmp/novels/the-blue-ribbon-stephenson/src-v1/blue_ribbon_only_djvu.txt` (958,160 chars, ending cleanly at `THE  END.`) was saved.
- Note: Double-column octavo layout.

## Status
Stage reached: Preflight PASS, ready to publish v1 | Next step: `@publisher` publish & carousel add

## Page map
- `p0001`: front cover (blank cracked library binding, no title)
- `p0002`–`p0006`: blank flyleaves
- `p0007`: title page (*THE BLUE RIBBON. / A Novel.*) — used for `images/cover.jpg` (621×1000, RGB)
- `p0008`: verso (Harper & Brothers advertisement for works by the author of *St. Olave's*, library call number `PR 5473 S76 B5`) — JSON only (`kind: "advertisements"`, `reading: false`)
- `p0009`–`p0151`: body text (double-column, printed pp. [7]–149; exact 1-to-1 continuous pagination; Chapters I–LX; `THE END.` on `p0151`)
- `p0152`: blank verso
- `p0153`–`p0368`: *Joan: A Tale* by Rhoda Broughton (1877) — NOT part of this novel
- `p0369`–`p0640`: *A Princess of Thule* by William Black (1874) — NOT part of this novel
- `p0641`–`p0647`: library pocket, back cover, colour cards, blank (`p0643` absent in IA zip)

Scan check: all 17 contact sheets (`sheet-01.jpg`–`sheet-17.jpg`), full-size samples (`p0007`, `p0008`, `p0009`, `p0010`, `p0151`), and pixel-extent dimension scan across all 646 leaves checked 2027-01-02. Only outliers are `p0644` and `p0645` (850×1300 colour cards). Within `p0007`–`p0151`, zero torn corners, cut-offs, or missing pages; handwriting on `p0007` title page does not obscure printed title; double-column text is sharp and legible. No interior illustrations.

## Decisions
- Cover image uses full-colour title page `p0007` (621×1000) because the front board `p0001` is blank cracked library cloth with no title.
- Excluded the two other novels bound into the same physical volume (`p0153`–`p0640`).
- Double-column layout: Tesseract fallback used `--psm 3` (verified left column then right column on `p0010.raw.txt`; `--psm 4` reads across columns).
- Removed `[[image: publisher’s device]]` placeholder from `p0007.txt` (visible in `cover.jpg`).
- Removed drop-head title `T<sc>he</sc> B<sc>lue</sc> R<sc>ibbon</sc>.` above `# Chapter I.` on `p0009.txt`; restored dropped final `I` on `p0009.txt` joining `p0010.txt` (`[[cont]]never happened to tell you...`).
- Scan-verified `[[corr]]` marks (4 total): `p0046` `[[corr sunuy|sunny]]`, `p0052` `[[corr beatifully|beautifully]]`, `p0054` `[[corr Mr.|Mrs.]]`, `p0084` `[[corr npon|upon]]` (turned `u`). Also fixed `p0084` line 6 `npon` → `upon` (printed cleanly).
- `worddiff.py` vs sliced `blue_ribbon_only_djvu.txt`: `djvu=153771 ours=150954 flagged=2` — both false positives (`p0056` running-head/column split in djvu; `p0106` running head merged with `sent for him the`). 0 dropped lines or sentences.
- Preflight `look` items reviewed: `hyphen-joins` (4: `Hin-doos`, `re-buking`, `co-incided`, standard), `quote-balance` (2: multi-paragraph speeches on `p0127`, `p0149`), `accents` (1: English `fur` vs German `für`), `rare-forms` (5: dialect/valid `wrestlin’`, `“overing”`, `terry velvet`, `overhard`, `fettled`), `missing-stop` (1: `taking His`), `catchwords` (1: `work, | work only, work` repetition).
- `0` waivers.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Phase 1 prep | 2027-01-02 | coordinator/book-ribbon | 646 fetched; 145 scoped | Sammelband detected; scoped to `p0007`–`p0151`; Drive `1J7TzKuZRvTbPT4sOGtAE6gIGpfHRQFkV` (33 parts, 252.4 MB) |
| Draft (direct + fallback) | 2027-01-02 | Gemini Pro + Tesseract `--psm 3` | 145 | 4 direct Pro (`p0008`, `p0009`, `p0034`, `p0035`) + 141 fallback (7,262 JSONL patches, 45 skipped, 99.4% applied); `check-draft` 145/145 |
| Verify (2nd pass) | 2027-01-02 | Gemini Flash | 145 | 6 batches; 324 corrections applied, 1 skipped (`p0050`) |
| Judge (blind) | 2027-01-02 | Gemini Pro | 93 (211 spots) | `verified: 203, draft: 7, edit by hand: 1` (`p0084` turned-`u`) |
| Preflight | 2027-01-02 | `tools@1bcbfc5be` | 145 | PASS — 0 to fix, 0 waived; `epubcheck` 0/0/0; LibreOffice ODT OK |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2027-01-02 | `preflight PASS: the-blue-ribbon-stephenson v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, quote-balance 2, accents 1, rare-forms 5, serial-commas 4, missing-stop 1, catchwords 1 — tools@1bcbfc5be 2027-01-02` | — | First publication; 141 fallback pages; sammelband excerpt (`p0007`–`p0151`) |
