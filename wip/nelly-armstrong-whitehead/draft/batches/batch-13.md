# Draft Transcription Batch 13 (25 pages)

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

- `p1010`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1010.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1010.txt`
- `p1011`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1011.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1011.txt`
- `p1012`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1012.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1012.txt`
- `p1013`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1013.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1013.txt`
- `p1014`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1014.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1014.txt`
- `p1015`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1015.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1015.txt`
- `p1016`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1016.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1016.txt`
- `p1017`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1017.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1017.txt`
- `p1018`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1018.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1018.txt`
- `p1019`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1019.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1019.txt`
- `p1020`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1020.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1020.txt`
- `p1021`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1021.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1021.txt`
- `p1022`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1022.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1022.txt`
- `p1023`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1023.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1023.txt`
- `p1024`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1024.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1024.txt`
- `p1025`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1025.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1025.txt`
- `p1026`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1026.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1026.txt`
- `p1027`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1027.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1027.txt`
- `p1028`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1028.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1028.txt`
- `p1029`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1029.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1029.txt`
- `p1030`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1030.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1030.txt`
- `p1031`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1031.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1031.txt`
- `p1032`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1032.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1032.txt`
- `p1033`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1033.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1033.txt`
- `p1034`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1034.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1034.txt`
