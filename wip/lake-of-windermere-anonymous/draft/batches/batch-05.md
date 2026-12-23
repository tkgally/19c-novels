# Draft Transcription Batch 5 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0107`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0107.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0107.txt`
- `p0108`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0108.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0108.txt`
- `p0109`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0109.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0109.txt`
- `p0110`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0110.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0110.txt`
- `p0111`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0111.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0111.txt`
- `p0112`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0112.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0112.txt`
- `p0113`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0113.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0113.txt`
- `p0114`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0114.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0114.txt`
- `p0115`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0115.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0115.txt`
- `p0116`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0116.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0116.txt`
- `p0117`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0117.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0117.txt`
- `p0118`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0118.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0118.txt`
- `p0119`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0119.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0119.txt`
- `p0120`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0120.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0120.txt`
- `p0121`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0121.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0121.txt`
- `p0122`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0122.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0122.txt`
- `p0123`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0123.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0123.txt`
- `p0124`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0124.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0124.txt`
- `p0125`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0125.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0125.txt`
- `p0126`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0126.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0126.txt`
- `p0127`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0127.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0127.txt`
- `p0128`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0128.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0128.txt`
- `p0129`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0129.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0129.txt`
- `p0130`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0130.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0130.txt`
- `p0131`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0131.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0131.txt`
