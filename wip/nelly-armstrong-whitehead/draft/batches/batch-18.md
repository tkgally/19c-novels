# Draft Transcription Batch 18 (25 pages)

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

- `p1135`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1135.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1135.txt`
- `p1136`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1136.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1136.txt`
- `p1137`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1137.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1137.txt`
- `p1138`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1138.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1138.txt`
- `p1139`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1139.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1139.txt`
- `p1140`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1140.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1140.txt`
- `p1141`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1141.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1141.txt`
- `p1142`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1142.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1142.txt`
- `p1143`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1143.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1143.txt`
- `p1144`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1144.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1144.txt`
- `p1145`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1145.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1145.txt`
- `p1146`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1146.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1146.txt`
- `p1147`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1147.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1147.txt`
- `p1148`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1148.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1148.txt`
- `p1149`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1149.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1149.txt`
- `p1150`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1150.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1150.txt`
- `p1151`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1151.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1151.txt`
- `p1152`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1152.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1152.txt`
- `p1153`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1153.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1153.txt`
- `p1154`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1154.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1154.txt`
- `p1155`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1155.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1155.txt`
- `p1156`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1156.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1156.txt`
- `p1157`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1157.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1157.txt`
- `p1158`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1158.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1158.txt`
- `p1159`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1159.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1159.txt`
