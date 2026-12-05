# Draft Transcription Batch 6 (25 pages)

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

- `p0130`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0130.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0130.txt`
- `p0131`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0131.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0131.txt`
- `p0132`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0132.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0132.txt`
- `p0133`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0133.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0133.txt`
- `p0134`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0134.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0134.txt`
- `p0135`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0135.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0135.txt`
- `p0136`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0136.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0136.txt`
- `p0137`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0137.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0137.txt`
- `p0138`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0138.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0138.txt`
- `p0139`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0139.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0139.txt`
- `p0140`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0140.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0140.txt`
- `p0141`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0141.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0141.txt`
- `p0142`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0142.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0142.txt`
- `p0143`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0143.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0143.txt`
- `p0144`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0144.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0144.txt`
- `p0145`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0145.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0145.txt`
- `p0146`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0146.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0146.txt`
- `p0147`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0147.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0147.txt`
- `p0148`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0148.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0148.txt`
- `p0149`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0149.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0149.txt`
- `p0150`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0150.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0150.txt`
- `p0151`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0151.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0151.txt`
- `p0152`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0152.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0152.txt`
- `p0153`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0153.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0153.txt`
- `p0154`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0154.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0154.txt`
