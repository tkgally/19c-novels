# Draft Transcription Batch 9 (25 pages)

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

- `p0205`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0205.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0205.txt`
- `p0206`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0206.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0206.txt`
- `p0207`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0207.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0207.txt`
- `p0208`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0208.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0208.txt`
- `p0209`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0209.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0209.txt`
- `p0210`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0210.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0210.txt`
- `p0211`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0211.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0211.txt`
- `p0212`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0212.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0212.txt`
- `p0213`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0213.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0213.txt`
- `p0214`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0214.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0214.txt`
- `p0215`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0215.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0215.txt`
- `p0216`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0216.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0216.txt`
- `p0217`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0217.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0217.txt`
- `p0218`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0218.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0218.txt`
- `p0219`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0219.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0219.txt`
- `p0220`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0220.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0220.txt`
- `p0221`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0221.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0221.txt`
- `p0222`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0222.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0222.txt`
- `p0223`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0223.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0223.txt`
- `p0224`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0224.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0224.txt`
- `p0225`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0225.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0225.txt`
- `p0226`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0226.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0226.txt`
- `p0227`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0227.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0227.txt`
- `p0228`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0228.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0228.txt`
- `p0229`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0229.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0229.txt`
