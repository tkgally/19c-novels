# Draft Transcription Batch 10 (25 pages)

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

- `p0230`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0230.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0230.txt`
- `p0231`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0231.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0231.txt`
- `p0232`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0232.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0232.txt`
- `p0233`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0233.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0233.txt`
- `p0234`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0234.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0234.txt`
- `p0235`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0235.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0235.txt`
- `p0236`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0236.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0236.txt`
- `p0237`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0237.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0237.txt`
- `p0238`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0238.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0238.txt`
- `p0239`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0239.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0239.txt`
- `p0240`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0240.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0240.txt`
- `p0241`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0241.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0241.txt`
- `p0242`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0242.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0242.txt`
- `p0243`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0243.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0243.txt`
- `p0244`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0244.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0244.txt`
- `p0245`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0245.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0245.txt`
- `p0246`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0246.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0246.txt`
- `p0247`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0247.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0247.txt`
- `p0248`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0248.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0248.txt`
- `p0249`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0249.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0249.txt`
- `p0250`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0250.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0250.txt`
- `p0251`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0251.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0251.txt`
- `p0252`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0252.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0252.txt`
- `p0253`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0253.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0253.txt`
- `p0254`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0254.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0254.txt`
