# Draft Transcription Batch 12 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/log.jsonl` and continue to the next page.

## Book-specific notes (*Nelly Armstrong*, 1853, 2 vols.)
- Omit the drop-head title `NELLY ARMSTRONG.` and rule above `CHAPTER I.` on `p0009` and `p1009` (start directly with `# Chapter I.`).
- Omit printer signatures (`VOL. I.`, `VOL. II.`, `B`, `B 2`, `C`, etc.), running heads, library stamps/bookplates (`p0006`, `p1006` are `[[blank]]`), and handwritten pencil marks (e.g. `(Sarah R. Whitehead).` on `p0007`, call numbers on `p0009`/`p1009`).
- Preserve ALL Scots dialect (`dinna`, `ken`, `hae`, `wad`, `thocht`, `ower`, `warld`, `wrang`, `maun`, `gaun`, `bairn`, `faut`, `gude`, `weel`, etc.) and period spellings exactly as printed.
- Preserve small capitals on chapter opening words (e.g. `A<sc>nd</sc>`, `T<sc>he</sc>`, `A<sc>t</sc>`, `I<sc>t</sc>`); keep uniform-height capitals (`LONDON:`, `END OF VOL. I.`, `THE END.`) as plain capitals without `<sc>`.
- In verse (`p0194`–`p0198`, `p0201`–`p0203`, `p1130`–`p1134`), join any indented turnover line onto the end of its parent verse line so each metrical verse line is one line.
- **Fast-bail rule:** If you hit 2 consecutive recitation blocks in this batch, immediately stop attempting further pages, append `{"page": "<stem>", "error": "recitation"}` to `log.jsonl` for the remaining unattempted pages in this batch, and report back right away.

## Pages in this batch

- `p0280`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0280.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0280.txt`
- `p0281`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0281.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0281.txt`
- `p0282`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0282.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0282.txt`
- `p0283`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0283.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0283.txt`
- `p0284`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0284.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0284.txt`
- `p0285`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0285.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0285.txt`
- `p0286`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0286.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0286.txt`
- `p0287`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0287.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0287.txt`
- `p0288`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0288.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0288.txt`
- `p0289`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0289.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0289.txt`
- `p0290`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0290.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0290.txt`
- `p0291`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0291.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0291.txt`
- `p0292`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0292.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0292.txt`
- `p0293`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0293.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0293.txt`
- `p0294`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0294.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0294.txt`
- `p0295`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0295.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0295.txt`
- `p0296`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0296.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0296.txt`
- `p0297`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0297.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0297.txt`
- `p0298`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0298.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0298.txt`
- `p0299`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0299.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0299.txt`
- `p1005`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1005.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1005.txt`
- `p1006`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1006.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1006.txt`
- `p1007`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1007.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1007.txt`
- `p1008`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1008.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1008.txt`
- `p1009`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1009.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1009.txt`
