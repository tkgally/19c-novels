# Draft Transcription Batch 11 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0269`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0269.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0269.txt`
- `p0270`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0270.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0270.txt`
- `p0271`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0271.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0271.txt`
- `p0272`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0272.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0272.txt`
- `p0273`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0273.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0273.txt`
- `p0274`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0274.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0274.txt`
- `p0275`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0275.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0275.txt`
- `p0276`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0276.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0276.txt`
- `p0277`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0277.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0277.txt`
- `p0278`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0278.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0278.txt`
- `p0279`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0279.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0279.txt`
- `p0280`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0280.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0280.txt`
- `p0281`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0281.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0281.txt`
- `p0282`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0282.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0282.txt`
- `p0283`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0283.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0283.txt`
- `p0284`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0284.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0284.txt`
- `p0285`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0285.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0285.txt`
- `p0286`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0286.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0286.txt`
- `p0287`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0287.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0287.txt`
- `p0288`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0288.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0288.txt`
- `p0289`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0289.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0289.txt`
- `p0290`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0290.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0290.txt`
- `p0291`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0291.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0291.txt`
- `p0292`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0292.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0292.txt`
- `p0293`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0293.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0293.txt`
