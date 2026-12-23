# Draft Transcription Batch 20 (24 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0494`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0494.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0494.txt`
- `p0495`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0495.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0495.txt`
- `p0496`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0496.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0496.txt`
- `p0497`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0497.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0497.txt`
- `p0498`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0498.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0498.txt`
- `p0499`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0499.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0499.txt`
- `p0500`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0500.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0500.txt`
- `p0501`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0501.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0501.txt`
- `p0502`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0502.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0502.txt`
- `p0503`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0503.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0503.txt`
- `p0504`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0504.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0504.txt`
- `p0505`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0505.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0505.txt`
- `p0506`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0506.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0506.txt`
- `p0507`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0507.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0507.txt`
- `p0508`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0508.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0508.txt`
- `p0509`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0509.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0509.txt`
- `p0510`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0510.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0510.txt`
- `p0511`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0511.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0511.txt`
- `p0512`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0512.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0512.txt`
- `p0513`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0513.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0513.txt`
- `p0514`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0514.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0514.txt`
- `p0515`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0515.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0515.txt`
- `p0516`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0516.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0516.txt`
- `p0517`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0517.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0517.txt`
