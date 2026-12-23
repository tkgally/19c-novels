# Draft Transcription Batch 19 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0469`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0469.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0469.txt`
- `p0470`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0470.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0470.txt`
- `p0471`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0471.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0471.txt`
- `p0472`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0472.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0472.txt`
- `p0473`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0473.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0473.txt`
- `p0474`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0474.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0474.txt`
- `p0475`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0475.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0475.txt`
- `p0476`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0476.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0476.txt`
- `p0477`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0477.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0477.txt`
- `p0478`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0478.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0478.txt`
- `p0479`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0479.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0479.txt`
- `p0480`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0480.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0480.txt`
- `p0481`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0481.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0481.txt`
- `p0482`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0482.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0482.txt`
- `p0483`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0483.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0483.txt`
- `p0484`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0484.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0484.txt`
- `p0485`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0485.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0485.txt`
- `p0486`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0486.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0486.txt`
- `p0487`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0487.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0487.txt`
- `p0488`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0488.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0488.txt`
- `p0489`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0489.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0489.txt`
- `p0490`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0490.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0490.txt`
- `p0491`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0491.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0491.txt`
- `p0492`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0492.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0492.txt`
- `p0493`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0493.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0493.txt`
