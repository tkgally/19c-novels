# Miss Archer Archer: A Novel — Clara Louise Burnham (1897)

IA: `missarcherarcher00burn` (Boston Public Library; 330 leaves; 500 ppi).
Eligibility: re-checked 2026-12-22: original English novel first published in 1897 (Boston and New York: Houghton, Mifflin and Company; Clara Louise Burnham, 1854–1927; copyright 1897; this BPL copy is a later Houghton Mifflin Company printing from the original 1897 plates, ca. 1919 based on the publisher’s list on `p0006`). Complete 330-leaf scan (`missarcherarcher00burn_jp2.zip`), pp. [1]–312 ending cleanly on `p0322`; zero pagination gaps and zero internal missing/torn leaves. Not on Project Gutenberg, Standard Ebooks, English Wikisource, Faded Page, A Celebration of Women Writers, or Penn Online Books Page; no post-1914 new trade/scholarly print edition found.

## Status
Stage reached: Stage 4 complete (`preflight.py PASS`, `worddiff.py` clean, preview HTML visually checked) | Next step: Ready for publication (`publish.py` + `carousel.py` by coordinator).

## Page map
- `p0000` colour card (hidden)
- `p0001` front cover (burgundy cloth with stamped title crest; used for `images/cover.jpg`)
- `p0002`–`p0003` front pastedown (Houghton, Mifflin & Co. Reference Library bookplate) and flyleaf (BPL stamp)
- `p0004`–`p0005` blank endpapers
- `p0006` publisher’s list (“By Clara Louise Burnham”, Houghton Mifflin Company)
- `p0007` title page (with Riverside Press device `images/p0007-1.jpg`)
- `p0008` copyright verso (“Copyright, 1897, By Clara Louise Burnham.”)
- `p0009` printed Contents (Chapters I–XXI, pp. 1–297)
- `p0010` blank verso of Contents
- `p0011`–`p0322` novel text, pp. [1]–312 (21 chapters: I `p0011`, II `p0026`, III `p0039`, IV `p0055`, V `p0071`, VI `p0086`, VII `p0104`, VIII `p0118`, IX `p0130`, X `p0143`, XI `p0157`, XII `p0173`, XIII `p0187`, XIV `p0205`, XV `p0221`, XVI `p0237`, XVII `p0248`, XVIII `p0259`, XIX `p0279`, XX `p0292`, XXI `p0307`–`p0322`)
- `p0323`–`p0326` blank endpapers
- `p0327` back pastedown (BPL barcode) · `p0328` back cover · `p0329` colour card (hidden)

Scan check: all 9 contact sheets (`sheet-01.jpg`–`sheet-09.jpg`), 12 full-size leaves (`p0001`, `p0006`, `p0007`, `p0008`, `p0009`, `p0011`, `p0055`, `p0104`, `p0158`, `p0210`, `p0265`, `p0322`), `_scandata.xml`, and pixel-height/vertical-extent scan across all 330 leaves checked 2026-12-22; problems: none (median size 1082×1800, 0 size anomalies, all 9 short body leaves are clean chapter endings).

## Decisions
- Transcribe `p0006`–`p0322` (317 leaves); omit colour cards, covers, library endpapers, and blank flyleaves (`p0000`–`p0005`, `p0323`–`p0329`).
- `p0006` (front publisher’s list) marked `kind: "front"`, `reading: false`; `p0007`–`p0008` marked `kind: "titlepage"`; `p0009`–`p0010` marked `kind: "contents"`.
- `images/cover.jpg` cropped from full-colour front cover (`p0001`, 626×1000); `images/p0007-1.jpg` cropped from Riverside Press device on title page (`p0007`, 473×600) and listed in `ornaments`.
- `keep_hyphens`: `["p0057", "p0107"]` (`Jack-in-the-box` and `day-dreams`).
- Recitation filter fallback: direct Pro drafting hit recitation blocks on `p0016`, `p0020`, `p0021`, `p0031`, `p0032` (fast-bailed); 304 pages (`p0016`, `p0020`–`p0322`) drafted via `tools/ocr_fallback.py` (parallel `OMP_THREAD_LIMIT=1` Tesseract + 8 Gemini Pro scan-verified JSONL correction batches, 0 skipped patches).
- Flash second pass (`gemini-3.8-flash-tiered`) made 15 false-alarm italic removals (`p0052`, `p0073`, `p0110`, `p0111`, `p0180`, `p0192`, `p0195`, `p0196`, `p0232`, `p0235`, `p0240`, `p0245`, `p0265`, `p0271`, `p0275`); all 15 confirmed italic on scans and restored. `p0285` `[[cont]]` removal confirmed correct.
- Judge & crop resolutions: `p0051` zoomed crop confirmed wrong sort `1` for `I` (`[[corr 1|I]]`); `p0135` broken `o` in `of` fixed from `cf`; `p0095` chipped `m` in `me` kept as `me`; `p0027` stray `[[cont]]` after `p0026` `</verse>` removed.
- Preflight observe lists checked on scans: `p0057` `dépôt` vs `p0111` `depot` (both as printed), `p0149` `fwallowed`/`fwallow` (child lisp as printed), `p0068` `orgin` and `p0317` `baound` (Maine dialect as printed), all 4 `quote-balance` items (`p0074`, `p0209`, `p0277`, `p0293`) are post-verse quote continuations.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Stage 1 (IA fetch, prep, scan check, Drive cache, crops) | 2026-12-22 | — | 330 leaves | 9 contact sheets + 12 full leaves + pixel-height scan clean; 11 parts cached to Drive `1qqNyJWHDMKSGwC45of13oNKiXnNyreaB` |
| Stage 2a (Direct Pro draft) | 2026-12-22 | Gemini Pro | 13 (`p0006`–`p0015`, `p0017`–`p0019`) | Fast-bailed on `p0016`, `p0020`, `p0021`, `p0031`, `p0032` (recitation filter) |
| Stage 2b (OCR fallback draft) | 2026-12-22 | Tesseract + Gemini Pro | 304 (`p0016`, `p0020`–`p0322`) | 8 Pro JSONL batches (38 pp each), 0 skipped patches; 317/317 complete & normalized |
| Stage 3a (Second pass verify) | 2026-12-22 | Gemini Flash (`gemini-3.8-flash-tiered`) | 317 (`p0006`–`p0322`) | 8 batches (5-page groups), 33 corrections applied, 0 skipped; 15 false italic removals restored after scan check |
| Stage 3b (Blind judge) | 2026-12-22 | Gemini Pro (fresh) | 15 spots / 14 pages | 14 draft, 1 verified; `p0051` (`[[corr 1|I]]`) and `p0135` (`of`) settled on scan crops |
| Stage 4 (Preflight, worddiff, HTML preview) | 2026-12-22 | — | 317 (`p0006`–`p0322`) | `worddiff.py`: 69,296 words, 0 dropped lines/words; `epubcheck`: 0/0/0; ODT: OK; HTML preview verified |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-22 | `preflight PASS: miss-archer-archer-burnham v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, joins 1, quote-balance 4, accents 2, misprints 1, rare-forms 15, serial-commas 2, lowercase-after-stop 2, catchwords 1 — tools@fef3964ca 2026-12-22` | pending corpus audit | Ready for publication |
