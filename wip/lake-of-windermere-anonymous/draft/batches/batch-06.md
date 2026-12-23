# Draft Transcription Batch 6 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0132`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0132.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0132.txt`
- `p0133`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0133.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0133.txt`
- `p0134`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0134.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0134.txt`
- `p0135`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0135.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0135.txt`
- `p0136`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0136.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0136.txt`
- `p0137`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0137.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0137.txt`
- `p0138`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0138.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0138.txt`
- `p0139`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0139.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0139.txt`
- `p0140`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0140.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0140.txt`
- `p0141`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0141.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0141.txt`
- `p0142`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0142.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0142.txt`
- `p0143`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0143.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0143.txt`
- `p0144`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0144.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0144.txt`
- `p0145`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0145.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0145.txt`
- `p0146`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0146.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0146.txt`
- `p0147`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0147.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0147.txt`
- `p0148`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0148.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0148.txt`
- `p0149`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0149.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0149.txt`
- `p0150`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0150.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0150.txt`
- `p0151`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0151.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0151.txt`
- `p0152`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0152.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0152.txt`
- `p0153`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0153.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0153.txt`
- `p0154`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0154.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0154.txt`
- `p0155`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0155.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0155.txt`
- `p0156`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0156.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0156.txt`
