# Draft Transcription Batch 2 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0032`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0032.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0032.txt`
- `p0033`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0033.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0033.txt`
- `p0034`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0034.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0034.txt`
- `p0035`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0035.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0035.txt`
- `p0036`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0036.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0036.txt`
- `p0037`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0037.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0037.txt`
- `p0038`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0038.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0038.txt`
- `p0039`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0039.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0039.txt`
- `p0040`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0040.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0040.txt`
- `p0041`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0041.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0041.txt`
- `p0042`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0042.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0042.txt`
- `p0043`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0043.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0043.txt`
- `p0044`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0044.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0044.txt`
- `p0045`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0045.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0045.txt`
- `p0046`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0046.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0046.txt`
- `p0047`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0047.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0047.txt`
- `p0048`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0048.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0048.txt`
- `p0049`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0049.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0049.txt`
- `p0050`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0050.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0050.txt`
- `p0051`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0051.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0051.txt`
- `p0052`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0052.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0052.txt`
- `p0053`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0053.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0053.txt`
- `p0054`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0054.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0054.txt`
- `p0055`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0055.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0055.txt`
- `p0056`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0056.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0056.txt`
