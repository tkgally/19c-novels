# Draft Transcription Batch 8 (25 pages)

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

- `p0180`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0180.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0180.txt`
- `p0181`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0181.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0181.txt`
- `p0182`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0182.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0182.txt`
- `p0183`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0183.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0183.txt`
- `p0184`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0184.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0184.txt`
- `p0185`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0185.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0185.txt`
- `p0186`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0186.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0186.txt`
- `p0187`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0187.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0187.txt`
- `p0188`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0188.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0188.txt`
- `p0189`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0189.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0189.txt`
- `p0190`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0190.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0190.txt`
- `p0191`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0191.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0191.txt`
- `p0192`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0192.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0192.txt`
- `p0193`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0193.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0193.txt`
- `p0194`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0194.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0194.txt`
- `p0195`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0195.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0195.txt`
- `p0196`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0196.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0196.txt`
- `p0197`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0197.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0197.txt`
- `p0198`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0198.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0198.txt`
- `p0199`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0199.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0199.txt`
- `p0200`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0200.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0200.txt`
- `p0201`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0201.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0201.txt`
- `p0202`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0202.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0202.txt`
- `p0203`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0203.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0203.txt`
- `p0204`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0204.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0204.txt`
