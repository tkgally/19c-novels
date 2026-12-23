# Draft Transcription Batch 13 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0319`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0319.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0319.txt`
- `p0320`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0320.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0320.txt`
- `p0321`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0321.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0321.txt`
- `p0322`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0322.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0322.txt`
- `p0323`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0323.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0323.txt`
- `p0324`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0324.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0324.txt`
- `p0325`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0325.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0325.txt`
- `p0326`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0326.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0326.txt`
- `p0327`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0327.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0327.txt`
- `p0328`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0328.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0328.txt`
- `p0329`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0329.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0329.txt`
- `p0330`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0330.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0330.txt`
- `p0331`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0331.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0331.txt`
- `p0332`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0332.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0332.txt`
- `p0333`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0333.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0333.txt`
- `p0334`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0334.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0334.txt`
- `p0335`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0335.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0335.txt`
- `p0336`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0336.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0336.txt`
- `p0337`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0337.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0337.txt`
- `p0338`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0338.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0338.txt`
- `p0339`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0339.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0339.txt`
- `p0340`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0340.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0340.txt`
- `p0341`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0341.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0341.txt`
- `p0342`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0342.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0342.txt`
- `p0343`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0343.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0343.txt`
