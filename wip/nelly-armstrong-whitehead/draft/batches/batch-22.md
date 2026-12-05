# Draft Transcription Batch 22 (25 pages)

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

- `p1235`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1235.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1235.txt`
- `p1236`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1236.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1236.txt`
- `p1237`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1237.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1237.txt`
- `p1238`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1238.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1238.txt`
- `p1239`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1239.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1239.txt`
- `p1240`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1240.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1240.txt`
- `p1241`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1241.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1241.txt`
- `p1242`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1242.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1242.txt`
- `p1243`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1243.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1243.txt`
- `p1244`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1244.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1244.txt`
- `p1245`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1245.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1245.txt`
- `p1246`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1246.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1246.txt`
- `p1247`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1247.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1247.txt`
- `p1248`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1248.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1248.txt`
- `p1249`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1249.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1249.txt`
- `p1250`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1250.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1250.txt`
- `p1251`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1251.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1251.txt`
- `p1252`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1252.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1252.txt`
- `p1253`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1253.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1253.txt`
- `p1254`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1254.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1254.txt`
- `p1255`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1255.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1255.txt`
- `p1256`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1256.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1256.txt`
- `p1257`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1257.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1257.txt`
- `p1258`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1258.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1258.txt`
- `p1259`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1259.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1259.txt`
