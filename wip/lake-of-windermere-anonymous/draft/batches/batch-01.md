# Draft Transcription Batch 1 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0007`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0007.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0007.txt`
- `p0008`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0008.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0008.txt`
- `p0009`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0009.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0009.txt`
- `p0010`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0010.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0010.txt`
- `p0011`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0011.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0011.txt`
- `p0012`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0012.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0012.txt`
- `p0013`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0013.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0013.txt`
- `p0014`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0014.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0014.txt`
- `p0015`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0015.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0015.txt`
- `p0016`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0016.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0016.txt`
- `p0017`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0017.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0017.txt`
- `p0018`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0018.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0018.txt`
- `p0019`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0019.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0019.txt`
- `p0020`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0020.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0020.txt`
- `p0021`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0021.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0021.txt`
- `p0022`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0022.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0022.txt`
- `p0023`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0023.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0023.txt`
- `p0024`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0024.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0024.txt`
- `p0025`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0025.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0025.txt`
- `p0026`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0026.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0026.txt`
- `p0027`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0027.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0027.txt`
- `p0028`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0028.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0028.txt`
- `p0029`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0029.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0029.txt`
- `p0030`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0030.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0030.txt`
- `p0031`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0031.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0031.txt`
