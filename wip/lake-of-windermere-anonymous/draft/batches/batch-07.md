# Draft Transcription Batch 7 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0157`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0157.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0157.txt`
- `p0158`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0158.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0158.txt`
- `p0159`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0159.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0159.txt`
- `p0160`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0160.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0160.txt`
- `p0161`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0161.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0161.txt`
- `p0162`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0162.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0162.txt`
- `p0163`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0163.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0163.txt`
- `p0164`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0164.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0164.txt`
- `p0165`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0165.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0165.txt`
- `p0166`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0166.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0166.txt`
- `p0167`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0167.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0167.txt`
- `p0168`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0168.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0168.txt`
- `p0169`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0169.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0169.txt`
- `p0170`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0170.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0170.txt`
- `p0171`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0171.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0171.txt`
- `p0172`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0172.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0172.txt`
- `p0173`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0173.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0173.txt`
- `p0174`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0174.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0174.txt`
- `p0175`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0175.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0175.txt`
- `p0176`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0176.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0176.txt`
- `p0177`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0177.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0177.txt`
- `p0178`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0178.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0178.txt`
- `p0179`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0179.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0179.txt`
- `p0180`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0180.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0180.txt`
- `p0181`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0181.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0181.txt`
