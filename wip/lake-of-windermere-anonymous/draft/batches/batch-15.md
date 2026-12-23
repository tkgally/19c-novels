# Draft Transcription Batch 15 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0369`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0369.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0369.txt`
- `p0370`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0370.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0370.txt`
- `p0371`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0371.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0371.txt`
- `p0372`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0372.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0372.txt`
- `p0373`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0373.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0373.txt`
- `p0374`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0374.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0374.txt`
- `p0375`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0375.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0375.txt`
- `p0376`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0376.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0376.txt`
- `p0377`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0377.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0377.txt`
- `p0378`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0378.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0378.txt`
- `p0379`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0379.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0379.txt`
- `p0380`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0380.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0380.txt`
- `p0381`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0381.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0381.txt`
- `p0382`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0382.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0382.txt`
- `p0383`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0383.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0383.txt`
- `p0384`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0384.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0384.txt`
- `p0385`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0385.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0385.txt`
- `p0386`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0386.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0386.txt`
- `p0387`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0387.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0387.txt`
- `p0388`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0388.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0388.txt`
- `p0389`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0389.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0389.txt`
- `p0390`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0390.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0390.txt`
- `p0391`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0391.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0391.txt`
- `p0392`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0392.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0392.txt`
- `p0393`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0393.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0393.txt`
