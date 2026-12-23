# Draft Transcription Batch 16 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0394`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0394.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0394.txt`
- `p0395`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0395.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0395.txt`
- `p0396`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0396.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0396.txt`
- `p0397`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0397.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0397.txt`
- `p0398`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0398.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0398.txt`
- `p0399`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0399.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0399.txt`
- `p0400`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0400.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0400.txt`
- `p0401`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0401.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0401.txt`
- `p0402`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0402.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0402.txt`
- `p0403`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0403.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0403.txt`
- `p0404`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0404.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0404.txt`
- `p0405`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0405.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0405.txt`
- `p0406`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0406.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0406.txt`
- `p0407`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0407.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0407.txt`
- `p0408`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0408.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0408.txt`
- `p0409`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0409.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0409.txt`
- `p0410`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0410.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0410.txt`
- `p0411`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0411.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0411.txt`
- `p0412`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0412.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0412.txt`
- `p0413`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0413.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0413.txt`
- `p0414`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0414.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0414.txt`
- `p0415`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0415.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0415.txt`
- `p0416`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0416.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0416.txt`
- `p0417`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0417.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0417.txt`
- `p0418`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0418.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0418.txt`
