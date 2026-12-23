# Draft Transcription Batch 14 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0344`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0344.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0344.txt`
- `p0345`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0345.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0345.txt`
- `p0346`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0346.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0346.txt`
- `p0347`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0347.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0347.txt`
- `p0348`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0348.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0348.txt`
- `p0349`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0349.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0349.txt`
- `p0350`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0350.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0350.txt`
- `p0351`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0351.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0351.txt`
- `p0352`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0352.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0352.txt`
- `p0353`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0353.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0353.txt`
- `p0354`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0354.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0354.txt`
- `p0355`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0355.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0355.txt`
- `p0356`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0356.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0356.txt`
- `p0357`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0357.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0357.txt`
- `p0358`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0358.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0358.txt`
- `p0359`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0359.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0359.txt`
- `p0360`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0360.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0360.txt`
- `p0361`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0361.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0361.txt`
- `p0362`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0362.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0362.txt`
- `p0363`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0363.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0363.txt`
- `p0364`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0364.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0364.txt`
- `p0365`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0365.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0365.txt`
- `p0366`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0366.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0366.txt`
- `p0367`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0367.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0367.txt`
- `p0368`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0368.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0368.txt`
