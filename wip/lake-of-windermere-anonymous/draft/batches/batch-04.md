# Draft Transcription Batch 4 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0082`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0082.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0082.txt`
- `p0083`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0083.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0083.txt`
- `p0084`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0084.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0084.txt`
- `p0085`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0085.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0085.txt`
- `p0086`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0086.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0086.txt`
- `p0087`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0087.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0087.txt`
- `p0088`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0088.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0088.txt`
- `p0089`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0089.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0089.txt`
- `p0090`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0090.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0090.txt`
- `p0091`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0091.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0091.txt`
- `p0092`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0092.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0092.txt`
- `p0093`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0093.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0093.txt`
- `p0094`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0094.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0094.txt`
- `p0095`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0095.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0095.txt`
- `p0096`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0096.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0096.txt`
- `p0097`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0097.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0097.txt`
- `p0098`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0098.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0098.txt`
- `p0099`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0099.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0099.txt`
- `p0100`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0100.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0100.txt`
- `p0101`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0101.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0101.txt`
- `p0102`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0102.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0102.txt`
- `p0103`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0103.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0103.txt`
- `p0104`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0104.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0104.txt`
- `p0105`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0105.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0105.txt`
- `p0106`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0106.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0106.txt`
