# Draft Transcription Batch 20 (25 pages)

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

- `p1185`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1185.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1185.txt`
- `p1186`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1186.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1186.txt`
- `p1187`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1187.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1187.txt`
- `p1188`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1188.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1188.txt`
- `p1189`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1189.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1189.txt`
- `p1190`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1190.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1190.txt`
- `p1191`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1191.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1191.txt`
- `p1192`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1192.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1192.txt`
- `p1193`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1193.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1193.txt`
- `p1194`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1194.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1194.txt`
- `p1195`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1195.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1195.txt`
- `p1196`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1196.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1196.txt`
- `p1197`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1197.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1197.txt`
- `p1198`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1198.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1198.txt`
- `p1199`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1199.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1199.txt`
- `p1200`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1200.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1200.txt`
- `p1201`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1201.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1201.txt`
- `p1202`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1202.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1202.txt`
- `p1203`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1203.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1203.txt`
- `p1204`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1204.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1204.txt`
- `p1205`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1205.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1205.txt`
- `p1206`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1206.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1206.txt`
- `p1207`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1207.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1207.txt`
- `p1208`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1208.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1208.txt`
- `p1209`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1209.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1209.txt`
