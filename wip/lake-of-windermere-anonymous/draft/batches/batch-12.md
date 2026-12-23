# Draft Transcription Batch 12 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0294`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0294.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0294.txt`
- `p0295`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0295.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0295.txt`
- `p0296`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0296.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0296.txt`
- `p0297`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0297.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0297.txt`
- `p0298`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0298.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0298.txt`
- `p0299`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0299.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0299.txt`
- `p0300`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0300.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0300.txt`
- `p0301`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0301.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0301.txt`
- `p0302`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0302.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0302.txt`
- `p0303`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0303.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0303.txt`
- `p0304`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0304.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0304.txt`
- `p0305`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0305.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0305.txt`
- `p0306`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0306.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0306.txt`
- `p0307`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0307.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0307.txt`
- `p0308`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0308.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0308.txt`
- `p0309`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0309.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0309.txt`
- `p0310`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0310.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0310.txt`
- `p0311`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0311.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0311.txt`
- `p0312`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0312.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0312.txt`
- `p0313`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0313.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0313.txt`
- `p0314`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0314.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0314.txt`
- `p0315`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0315.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0315.txt`
- `p0316`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0316.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0316.txt`
- `p0317`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0317.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0317.txt`
- `p0318`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0318.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0318.txt`
