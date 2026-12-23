# Draft Transcription Batch 17 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0419`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0419.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0419.txt`
- `p0420`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0420.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0420.txt`
- `p0421`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0421.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0421.txt`
- `p0422`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0422.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0422.txt`
- `p0423`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0423.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0423.txt`
- `p0424`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0424.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0424.txt`
- `p0425`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0425.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0425.txt`
- `p0426`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0426.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0426.txt`
- `p0427`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0427.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0427.txt`
- `p0428`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0428.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0428.txt`
- `p0429`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0429.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0429.txt`
- `p0430`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0430.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0430.txt`
- `p0431`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0431.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0431.txt`
- `p0432`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0432.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0432.txt`
- `p0433`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0433.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0433.txt`
- `p0434`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0434.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0434.txt`
- `p0435`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0435.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0435.txt`
- `p0436`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0436.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0436.txt`
- `p0437`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0437.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0437.txt`
- `p0438`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0438.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0438.txt`
- `p0439`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0439.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0439.txt`
- `p0440`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0440.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0440.txt`
- `p0441`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0441.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0441.txt`
- `p0442`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0442.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0442.txt`
- `p0443`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0443.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0443.txt`
