# Draft Transcription Batch 16 (25 pages)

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

- `p1085`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1085.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1085.txt`
- `p1086`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1086.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1086.txt`
- `p1087`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1087.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1087.txt`
- `p1088`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1088.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1088.txt`
- `p1089`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1089.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1089.txt`
- `p1090`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1090.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1090.txt`
- `p1091`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1091.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1091.txt`
- `p1092`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1092.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1092.txt`
- `p1093`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1093.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1093.txt`
- `p1094`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1094.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1094.txt`
- `p1095`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1095.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1095.txt`
- `p1096`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1096.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1096.txt`
- `p1097`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1097.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1097.txt`
- `p1098`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1098.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1098.txt`
- `p1099`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1099.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1099.txt`
- `p1100`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1100.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1100.txt`
- `p1101`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1101.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1101.txt`
- `p1102`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1102.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1102.txt`
- `p1103`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1103.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1103.txt`
- `p1104`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1104.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1104.txt`
- `p1105`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1105.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1105.txt`
- `p1106`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1106.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1106.txt`
- `p1107`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1107.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1107.txt`
- `p1108`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1108.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1108.txt`
- `p1109`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1109.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1109.txt`
