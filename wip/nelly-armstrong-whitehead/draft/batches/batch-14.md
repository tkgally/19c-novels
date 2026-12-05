# Draft Transcription Batch 14 (25 pages)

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

- `p1035`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1035.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1035.txt`
- `p1036`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1036.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1036.txt`
- `p1037`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1037.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1037.txt`
- `p1038`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1038.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1038.txt`
- `p1039`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1039.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1039.txt`
- `p1040`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1040.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1040.txt`
- `p1041`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1041.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1041.txt`
- `p1042`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1042.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1042.txt`
- `p1043`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1043.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1043.txt`
- `p1044`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1044.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1044.txt`
- `p1045`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1045.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1045.txt`
- `p1046`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1046.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1046.txt`
- `p1047`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1047.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1047.txt`
- `p1048`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1048.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1048.txt`
- `p1049`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1049.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1049.txt`
- `p1050`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1050.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1050.txt`
- `p1051`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1051.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1051.txt`
- `p1052`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1052.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1052.txt`
- `p1053`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1053.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1053.txt`
- `p1054`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1054.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1054.txt`
- `p1055`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1055.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1055.txt`
- `p1056`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1056.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1056.txt`
- `p1057`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1057.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1057.txt`
- `p1058`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1058.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1058.txt`
- `p1059`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p1059.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p1059.txt`
