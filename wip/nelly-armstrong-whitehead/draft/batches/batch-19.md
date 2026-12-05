# Draft Transcription Batch 19 (25 pages)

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

- `p1160`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1160.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1160.txt`
- `p1161`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1161.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1161.txt`
- `p1162`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1162.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1162.txt`
- `p1163`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1163.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1163.txt`
- `p1164`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1164.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1164.txt`
- `p1165`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1165.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1165.txt`
- `p1166`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1166.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1166.txt`
- `p1167`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1167.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1167.txt`
- `p1168`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1168.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1168.txt`
- `p1169`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1169.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1169.txt`
- `p1170`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1170.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1170.txt`
- `p1171`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1171.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1171.txt`
- `p1172`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1172.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1172.txt`
- `p1173`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1173.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1173.txt`
- `p1174`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1174.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1174.txt`
- `p1175`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1175.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1175.txt`
- `p1176`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1176.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1176.txt`
- `p1177`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1177.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1177.txt`
- `p1178`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1178.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1178.txt`
- `p1179`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1179.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1179.txt`
- `p1180`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1180.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1180.txt`
- `p1181`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1181.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1181.txt`
- `p1182`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1182.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1182.txt`
- `p1183`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1183.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1183.txt`
- `p1184`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1184.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1184.txt`
