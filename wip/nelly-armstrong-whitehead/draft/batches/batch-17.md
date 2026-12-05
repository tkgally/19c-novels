# Draft Transcription Batch 17 (25 pages)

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

- `p1110`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1110.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1110.txt`
- `p1111`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1111.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1111.txt`
- `p1112`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1112.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1112.txt`
- `p1113`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1113.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1113.txt`
- `p1114`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1114.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1114.txt`
- `p1115`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1115.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1115.txt`
- `p1116`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1116.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1116.txt`
- `p1117`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1117.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1117.txt`
- `p1118`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1118.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1118.txt`
- `p1119`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1119.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1119.txt`
- `p1120`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1120.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1120.txt`
- `p1121`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1121.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1121.txt`
- `p1122`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1122.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1122.txt`
- `p1123`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1123.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1123.txt`
- `p1124`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1124.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1124.txt`
- `p1125`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1125.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1125.txt`
- `p1126`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1126.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1126.txt`
- `p1127`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1127.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1127.txt`
- `p1128`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1128.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1128.txt`
- `p1129`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1129.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1129.txt`
- `p1130`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1130.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1130.txt`
- `p1131`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1131.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1131.txt`
- `p1132`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1132.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1132.txt`
- `p1133`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1133.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1133.txt`
- `p1134`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1134.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1134.txt`
