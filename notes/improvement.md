# How the method is improved

Every novel should leave the pipeline cleaner and sharper than it found it.

## In every session

- Turn any transcription miss or structural slip immediately into (1) a `preflight.py` check (starting in `observe`), (2) a regression test in `tests/test_tools.py`, or (3) a concise rule in `prompts/` or `notes/lessons.md` — in that order of preference.
- Record every published version in `notes/metrics.md`.
- Keep `RESUME.md` and `notes/workflow.md` aligned with actual practice.

## Review sessions (every fifth published novel, or when `metrics.md` shows a recurring issue)

1. **Error analysis:** tabulate audit candidates, scan-overturned judge spots, and errata by category (misread letter, modernized spelling, italic/small-caps tags, dialogue punctuation, chapter/volume structure, crops). Address the top category with a tool check, test, or prompt refinement.
2. **Stage evaluation:** check `metrics.md` — how many real catches did the Gemini Flash second pass make, how often did the scan overturn the Gemini Pro judge, and what was the audit recall?
3. **Preflight checks:** promote `observe` checks whose alarms are consistently real and clean; refine noisy ones (always with tests).
4. **Carousel & live site check:** run `python3 tools/carousel.py check`, verify `cover.jpg` readability, add thumbnails (`carousel.py add`), and verify the live site’s HTML structure, links, downloads, and accessibility.

## Review log

| Date | Novels covered | Findings and changes |
|---|---|---|
| 2026-11-26 | set-up | Adapted pipeline, renderers, preflight checks, website, and test suite from `travel-books` for 1700–1914 English novels (`Forgotten Novels`); added multi-volume `parts` and `--offset` support, `gdrive` caching in “19C Novels”, `ocr_batch.py` + `ocr_fallback.py` for Gemini Pro/Flash subagents, and `italic-brackets` observe check from 2026-11-25 Gemini benchmark. |
| 2026-11-27 | 5 novels (`browns-and-the-smiths-davies` v2, `by-the-cornish-sea-isabell` v1, `story-of-a-life-sherer` v1, `transgression-of-terence-clancy-vallings` v2, `middle-aged-lover-fitzgerald` v1) | **Metrics across 5 novels (3,510 transcribed leaves):** Flash second pass applied 203 corrections across all 5 books (catching wrong-page draft `p1223`, missing paragraph breaks, unclosed tags, and `[[cont]]` slips); blind Pro judge adjudicated 116 spots (`38` Pro / `75` Flash / `3` manual), with magnified scan crops overturning the judge twice (`browns` `p0054` thin-topped `n`, `middle-aged-lover` `p1273` uniform small caps); blind sampled audits totaled `152/159` planted-error recall (`95.6%`) across 32 pages (incl. 8 fallback pages) and `0` real residual errors; 2 post-publication errata (`browns` v2 inline-tag hyphen join, `terence-clancy` v2 missing `[[cont]]` on `p1152` caught during this review). **Changes (with 3 regression tests, 21/21 OK):** extended `quote-balance` to flag unclosed `“` when the next block does not continue a quotation; added `lowercase-after-stop` observe check (`0` false alarms across all 5 books); added skipped-patch `WARNING` to `ocr_fallback.py apply`. **Site/carousel check:** all 5 books pass `preflight.py`, `carousel.py check` clean (5/5), GitHub Pages and all 5 GitHub Releases live. |
| 2026-11-29 | Novels 6–10 (`reginald-hastings-warburton` v1, `country-houses-moore` v1, `loves-old-sweet-song-bingham` v1, `loyal-traitors-bridgman` v1, `summer-at-brighton-young` v1) | **Metrics across novels 6–10 (3,385 transcribed leaves):** second pass applied 216 corrections (`0` skipped across all 5 books); blind Pro judge adjudicated 128 spots (`49` draft / `74` verified / `5` neither), with visual scan checks overturning 26 spots (mostly kept bottom-right catchwords on 1807 *A Summer at Brighton*, plus small-caps/archaic-spelling spots); blind sampled audits totaled `160/164` planted-error recall (`97.6%`) across 33 pages (incl. 4 fallback pages) and `0` real residual errors; full `_djvu.txt` word-stream diffs confirmed `0` dropped lines across all 5 books (and caught 2 real errors on *Loyal Traitors*). **Changes (with 3 new regression tests, 24/24 OK):** organized 35 loose Google Drive cache files into per-book subfolders and updated `drive_cache.py` (with test) so `upload` never uploads into the root folder even if `source.json` sets `drive_folder_id` to `ROOT_FOLDER_ID`; fixed `italic-brackets` to strip `[[corr …|…]]` / `[[supplied …]]` (`0` false alarms across all 10 published books, down from 10 on *Country Houses*); added `catchwords` observe check in `preflight.py` (0 errors across all 10 published books; verified `country-houses-moore` `p2116`→`p2117` “had / had” on Drive scans as grammatical pluperfect). **Site/carousel check:** `carousel.py check` clean (10/10), `ledger.py check` clean (10 published, 7 queued), all 10 Drive subfolders verified clean, GitHub Pages and Releases live. |

## Candidate checks for next review

- **Word-stream completeness check (`_djvu.txt` vs. `pages/`):** consider a lightweight helper script (never copying text from `_djvu.txt`) to flag runs of ≥ 8 words present in `_djvu.txt` and missing from `pages/` during Stage 4, formalizing the manual check that caught a dropped page-end line on *The Story of a Life* (`p0277`).
- **Promote `italic-brackets` or `lowercase-after-stop`:** `italic-brackets` is now `0` across all 10 published books after stripping `[[corr]]` markup; consider promoting at the 15-novel review alongside `catchwords` and `lowercase-after-stop`.
- **`prep_pages.py` input (2026-11-28):** it needs a directory containing the `_jp2.zip` (a symlink directory works), not the zip path itself (`NotADirectoryError`); consider accepting the zip path, with a test.
- **`[[fn cont]]` rendering (2026-11-28, *Loyal Traitors* p0297–p0298):** a footnote continued across a page renders as one footnote with the page number inside it; acceptable, but consider whether the page marker belongs there.
- **Word-diff helper (2026-11-28):** the scratch word diff used on *Loyal Traitors* caught 2 real errors; a tested `tools/worddiff.py` (known tags only, Unicode word splitting) would make it routine.
