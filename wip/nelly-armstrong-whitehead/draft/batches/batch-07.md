# Draft Transcription Batch 7 (25 pages)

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

- `p0155`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0155.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0155.txt`
- `p0156`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0156.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0156.txt`
- `p0157`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0157.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0157.txt`
- `p0158`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0158.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0158.txt`
- `p0159`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0159.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0159.txt`
- `p0160`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0160.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0160.txt`
- `p0161`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0161.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0161.txt`
- `p0162`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0162.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0162.txt`
- `p0163`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0163.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0163.txt`
- `p0164`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0164.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0164.txt`
- `p0165`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0165.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0165.txt`
- `p0166`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0166.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0166.txt`
- `p0167`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0167.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0167.txt`
- `p0168`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0168.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0168.txt`
- `p0169`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0169.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0169.txt`
- `p0170`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0170.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0170.txt`
- `p0171`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0171.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0171.txt`
- `p0172`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0172.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0172.txt`
- `p0173`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0173.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0173.txt`
- `p0174`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0174.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0174.txt`
- `p0175`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0175.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0175.txt`
- `p0176`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0176.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0176.txt`
- `p0177`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0177.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0177.txt`
- `p0178`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0178.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0178.txt`
- `p0179`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0179.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0179.txt`
