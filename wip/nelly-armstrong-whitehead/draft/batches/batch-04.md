# Draft Transcription Batch 4 (25 pages)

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

- `p0080`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0080.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0080.txt`
- `p0081`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0081.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0081.txt`
- `p0082`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0082.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0082.txt`
- `p0083`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0083.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0083.txt`
- `p0084`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0084.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0084.txt`
- `p0085`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0085.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0085.txt`
- `p0086`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0086.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0086.txt`
- `p0087`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0087.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0087.txt`
- `p0088`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0088.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0088.txt`
- `p0089`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0089.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0089.txt`
- `p0090`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0090.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0090.txt`
- `p0091`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0091.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0091.txt`
- `p0092`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0092.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0092.txt`
- `p0093`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0093.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0093.txt`
- `p0094`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0094.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0094.txt`
- `p0095`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0095.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0095.txt`
- `p0096`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0096.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0096.txt`
- `p0097`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0097.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0097.txt`
- `p0098`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0098.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0098.txt`
- `p0099`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0099.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0099.txt`
- `p0100`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0100.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0100.txt`
- `p0101`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0101.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0101.txt`
- `p0102`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0102.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0102.txt`
- `p0103`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0103.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0103.txt`
- `p0104`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0104.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0104.txt`
