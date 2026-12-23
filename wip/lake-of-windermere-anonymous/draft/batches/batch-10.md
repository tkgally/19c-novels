# Draft Transcription Batch 10 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0232`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0232.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0232.txt`
- `p0233`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0233.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0233.txt`
- `p0234`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0234.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0234.txt`
- `p0235`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0235.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0235.txt`
- `p0236`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0236.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0236.txt`
- `p0237`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0237.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0237.txt`
- `p0238`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0238.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0238.txt`
- `p0239`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0239.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0239.txt`
- `p0240`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0240.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0240.txt`
- `p0241`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0241.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0241.txt`
- `p0242`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0242.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0242.txt`
- `p0243`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0243.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0243.txt`
- `p0244`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0244.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0244.txt`
- `p0245`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0245.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0245.txt`
- `p0246`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0246.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0246.txt`
- `p0259`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0259.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0259.txt`
- `p0260`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0260.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0260.txt`
- `p0261`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0261.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0261.txt`
- `p0262`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0262.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0262.txt`
- `p0263`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0263.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0263.txt`
- `p0264`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0264.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0264.txt`
- `p0265`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0265.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0265.txt`
- `p0266`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0266.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0266.txt`
- `p0267`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0267.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0267.txt`
- `p0268`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0268.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0268.txt`
