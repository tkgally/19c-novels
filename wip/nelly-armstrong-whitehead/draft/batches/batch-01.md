# Draft Transcription Batch 1 (25 pages)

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

- `p0005`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0005.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0005.txt`
- `p0006`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0006.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0006.txt`
- `p0007`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0007.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0007.txt`
- `p0008`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0008.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0008.txt`
- `p0009`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0009.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0009.txt`
- `p0010`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0010.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0010.txt`
- `p0011`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0011.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0011.txt`
- `p0012`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0012.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0012.txt`
- `p0013`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0013.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0013.txt`
- `p0014`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0014.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0014.txt`
- `p0015`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0015.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0015.txt`
- `p0016`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0016.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0016.txt`
- `p0017`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0017.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0017.txt`
- `p0018`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0018.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0018.txt`
- `p0019`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0019.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0019.txt`
- `p0020`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0020.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0020.txt`
- `p0021`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0021.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0021.txt`
- `p0022`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0022.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0022.txt`
- `p0023`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0023.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0023.txt`
- `p0024`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0024.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0024.txt`
- `p0025`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0025.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0025.txt`
- `p0026`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0026.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0026.txt`
- `p0027`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0027.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0027.txt`
- `p0028`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0028.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0028.txt`
- `p0029`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0029.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0029.txt`
