# Draft Transcription Batch 23 (20 pages)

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

- `p1260`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1260.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1260.txt`
- `p1261`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1261.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1261.txt`
- `p1262`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1262.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1262.txt`
- `p1263`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1263.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1263.txt`
- `p1264`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1264.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1264.txt`
- `p1265`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1265.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1265.txt`
- `p1266`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1266.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1266.txt`
- `p1267`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1267.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1267.txt`
- `p1268`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1268.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1268.txt`
- `p1269`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1269.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1269.txt`
- `p1270`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1270.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1270.txt`
- `p1271`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1271.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1271.txt`
- `p1272`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1272.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1272.txt`
- `p1273`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1273.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1273.txt`
- `p1274`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1274.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1274.txt`
- `p1275`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1275.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1275.txt`
- `p1276`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1276.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1276.txt`
- `p1277`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1277.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1277.txt`
- `p1278`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1278.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1278.txt`
- `p1279`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1279.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1279.txt`
