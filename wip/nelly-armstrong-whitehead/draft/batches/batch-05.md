# Draft Transcription Batch 5 (25 pages)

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

- `p0105`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0105.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0105.txt`
- `p0106`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0106.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0106.txt`
- `p0107`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0107.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0107.txt`
- `p0108`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0108.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0108.txt`
- `p0109`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0109.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0109.txt`
- `p0110`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0110.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0110.txt`
- `p0111`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0111.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0111.txt`
- `p0112`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0112.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0112.txt`
- `p0113`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0113.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0113.txt`
- `p0114`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0114.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0114.txt`
- `p0115`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0115.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0115.txt`
- `p0116`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0116.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0116.txt`
- `p0117`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0117.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0117.txt`
- `p0118`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0118.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0118.txt`
- `p0119`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0119.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0119.txt`
- `p0120`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0120.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0120.txt`
- `p0121`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0121.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0121.txt`
- `p0122`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0122.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0122.txt`
- `p0123`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0123.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0123.txt`
- `p0124`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0124.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0124.txt`
- `p0125`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0125.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0125.txt`
- `p0126`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0126.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0126.txt`
- `p0127`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0127.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0127.txt`
- `p0128`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0128.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0128.txt`
- `p0129`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0129.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0129.txt`
