# Draft Transcription Batch 2 (25 pages)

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

- `p0030`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0030.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0030.txt`
- `p0031`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0031.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0031.txt`
- `p0032`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0032.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0032.txt`
- `p0033`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0033.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0033.txt`
- `p0034`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0034.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0034.txt`
- `p0035`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0035.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0035.txt`
- `p0036`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0036.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0036.txt`
- `p0037`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0037.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0037.txt`
- `p0038`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0038.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0038.txt`
- `p0039`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0039.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0039.txt`
- `p0040`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0040.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0040.txt`
- `p0041`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0041.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0041.txt`
- `p0042`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0042.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0042.txt`
- `p0043`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0043.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0043.txt`
- `p0044`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0044.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0044.txt`
- `p0045`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0045.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0045.txt`
- `p0046`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0046.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0046.txt`
- `p0047`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0047.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0047.txt`
- `p0048`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0048.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0048.txt`
- `p0049`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0049.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0049.txt`
- `p0050`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0050.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0050.txt`
- `p0051`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0051.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0051.txt`
- `p0052`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0052.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0052.txt`
- `p0053`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0053.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0053.txt`
- `p0054`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0054.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0054.txt`
