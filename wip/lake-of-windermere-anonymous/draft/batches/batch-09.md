# Draft Transcription Batch 9 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0207`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0207.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0207.txt`
- `p0208`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0208.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0208.txt`
- `p0209`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0209.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0209.txt`
- `p0210`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0210.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0210.txt`
- `p0211`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0211.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0211.txt`
- `p0212`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0212.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0212.txt`
- `p0213`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0213.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0213.txt`
- `p0214`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0214.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0214.txt`
- `p0215`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0215.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0215.txt`
- `p0216`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0216.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0216.txt`
- `p0217`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0217.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0217.txt`
- `p0218`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0218.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0218.txt`
- `p0219`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0219.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0219.txt`
- `p0220`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0220.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0220.txt`
- `p0221`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0221.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0221.txt`
- `p0222`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0222.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0222.txt`
- `p0223`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0223.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0223.txt`
- `p0224`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0224.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0224.txt`
- `p0225`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0225.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0225.txt`
- `p0226`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0226.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0226.txt`
- `p0227`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0227.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0227.txt`
- `p0228`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0228.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0228.txt`
- `p0229`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0229.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0229.txt`
- `p0230`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0230.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0230.txt`
- `p0231`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0231.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0231.txt`
