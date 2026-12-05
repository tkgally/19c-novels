# Draft Transcription Batch 15 (25 pages)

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

- `p1060`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1060.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1060.txt`
- `p1061`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1061.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1061.txt`
- `p1062`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1062.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1062.txt`
- `p1063`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1063.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1063.txt`
- `p1064`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1064.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1064.txt`
- `p1065`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1065.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1065.txt`
- `p1066`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1066.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1066.txt`
- `p1067`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1067.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1067.txt`
- `p1068`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1068.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1068.txt`
- `p1069`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1069.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1069.txt`
- `p1070`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1070.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1070.txt`
- `p1071`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1071.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1071.txt`
- `p1072`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1072.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1072.txt`
- `p1073`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1073.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1073.txt`
- `p1074`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1074.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1074.txt`
- `p1075`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1075.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1075.txt`
- `p1076`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1076.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1076.txt`
- `p1077`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1077.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1077.txt`
- `p1078`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1078.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1078.txt`
- `p1079`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1079.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1079.txt`
- `p1080`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1080.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1080.txt`
- `p1081`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1081.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1081.txt`
- `p1082`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1082.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1082.txt`
- `p1083`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1083.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1083.txt`
- `p1084`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1084.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1084.txt`
