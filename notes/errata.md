# Errata

Errors reported by Tom or readers (via GitHub Issues or direct messages) and errors found in post-publication sweeps.

## Procedure

1. Record the report below with date, source (issue number or Tom), novel slug, page/passage, and status (`open`).
2. Fetch the page image from the Drive cache (`tools/drive_cache.py fetch books/<slug>/source.json /tmp/errata --pages pNNNN`) and inspect the scan.
3. Edit `books/<slug>/pages/pNNNN.txt`, increment `version` in `book.json`, update `date`, add a `history` entry, update `audit.version` (or re-audit if substantive), run `tools/preflight.py books/<slug>` (`PASS`) and `tools/publish.py <slug>`, commit, push, merge to `main`, verify the release/site update, and mark `closed` below (closing any GitHub issue with a plain factual reply).

## Log

- **2026-11-26 · GitHub #2 (Tom) · `browns-and-the-smiths-davies` · `p0009`–`p0010` (`ad nau- seam`) · closed** — `compile_book.join_text` did not recognize a page-break hyphen immediately before a closing inline tag (`<i>ad nau-</i>` + `[[cont]]<i>seam</i>`), inserting a space and keeping the hyphen. Fixed in `tools/compile_book.py` with regression test `test_join_hyphen_inside_inline_tags`, rebuilt and republished `browns-and-the-smiths-davies` as v2.
- **2026-11-27 · Five-novel review sweep · `transgression-of-terence-clancy-vallings` · `p1151`–`p1152` (Vol. II p. 144) · closed** — Prototype `quote-balance` (`depth == 1`) check caught an unclosed spoken paragraph ending at the foot of `p1151` followed by `But I failed...` on `p1152` without `[[cont]]`. Verified on Drive-cached scan `p1152.jpg` (`But I failed` is flush-left/unindented), added `[[cont]]` to `books/transgression-of-terence-clancy-vallings/pages/p1152.txt`, and republished as v2.
- **2026-11-29 · GitHub #3 (Tom) · `browns-and-the-smiths-davies` · `p0298` (Vol. I p. 290) · closed** — A single centered printer’s press/signature asterisk (`*`) at the foot of Vol. I p. 290 (opposite signature `U 2` on p. 291) was mistakenly transcribed as `[[break]]`, inserting an unnecessary section break mid-dialogue. Verified on Drive-cached scans `p0298.jpg` and `p0299.jpg`, removed `[[break]]` from `books/browns-and-the-smiths-davies/pages/p0298.txt`, checked all other page-edge `[[break]]` marks across published books (all genuine scene breaks), and republished as v3.
- **2026-11-30 · GitHub #4 (Tom) · `browns-and-the-smiths-davies` · `p1198` (Vol. II p. 192) · closed** — Misplaced closing quotation mark in the original print: `am an old man now! As he spoke, he sat down, and Mr. Splint poured him out a cup of tea.”` Verified on Drive-cached scan `p1198.jpg`; marked `[[corr now!|now!”]]` and `[[corr tea.”|tea.]]` in `books/browns-and-the-smiths-davies/pages/p1198.txt`, and republished as v4.
