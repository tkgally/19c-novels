# Draft Transcription Batch 11 (25 pages)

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

- `p0255`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0255.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0255.txt`
- `p0256`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0256.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0256.txt`
- `p0257`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0257.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0257.txt`
- `p0258`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0258.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0258.txt`
- `p0259`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0259.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0259.txt`
- `p0260`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0260.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0260.txt`
- `p0261`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0261.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0261.txt`
- `p0262`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0262.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0262.txt`
- `p0263`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0263.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0263.txt`
- `p0264`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0264.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0264.txt`
- `p0265`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0265.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0265.txt`
- `p0266`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0266.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0266.txt`
- `p0267`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0267.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0267.txt`
- `p0268`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0268.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0268.txt`
- `p0269`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0269.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0269.txt`
- `p0270`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0270.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0270.txt`
- `p0271`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0271.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0271.txt`
- `p0272`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0272.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0272.txt`
- `p0273`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0273.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0273.txt`
- `p0274`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0274.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0274.txt`
- `p0275`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0275.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0275.txt`
- `p0276`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0276.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0276.txt`
- `p0277`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0277.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0277.txt`
- `p0278`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0278.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0278.txt`
- `p0279`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0279.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0279.txt`
