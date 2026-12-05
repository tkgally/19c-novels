# Draft Transcription Batch 21 (25 pages)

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

- `p1210`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1210.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1210.txt`
- `p1211`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1211.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1211.txt`
- `p1212`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1212.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1212.txt`
- `p1213`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1213.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1213.txt`
- `p1214`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1214.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1214.txt`
- `p1215`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1215.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1215.txt`
- `p1216`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1216.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1216.txt`
- `p1217`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1217.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1217.txt`
- `p1218`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1218.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1218.txt`
- `p1219`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1219.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1219.txt`
- `p1220`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1220.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1220.txt`
- `p1221`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1221.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1221.txt`
- `p1222`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1222.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1222.txt`
- `p1223`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1223.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1223.txt`
- `p1224`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1224.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1224.txt`
- `p1225`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1225.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1225.txt`
- `p1226`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1226.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1226.txt`
- `p1227`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1227.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1227.txt`
- `p1228`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1228.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1228.txt`
- `p1229`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1229.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1229.txt`
- `p1230`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1230.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1230.txt`
- `p1231`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1231.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1231.txt`
- `p1232`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1232.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1232.txt`
- `p1233`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1233.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1233.txt`
- `p1234`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1234.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1234.txt`
