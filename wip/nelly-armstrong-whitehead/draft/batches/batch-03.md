# Draft Transcription Batch 3 (25 pages)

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

- `p0055`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0055.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0055.txt`
- `p0056`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0056.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0056.txt`
- `p0057`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0057.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0057.txt`
- `p0058`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0058.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0058.txt`
- `p0059`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0059.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0059.txt`
- `p0060`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0060.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0060.txt`
- `p0061`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0061.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0061.txt`
- `p0062`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0062.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0062.txt`
- `p0063`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0063.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0063.txt`
- `p0064`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0064.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0064.txt`
- `p0065`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0065.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0065.txt`
- `p0066`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0066.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0066.txt`
- `p0067`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0067.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0067.txt`
- `p0068`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0068.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0068.txt`
- `p0069`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0069.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0069.txt`
- `p0070`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0070.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0070.txt`
- `p0071`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0071.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0071.txt`
- `p0072`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0072.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0072.txt`
- `p0073`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0073.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0073.txt`
- `p0074`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0074.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0074.txt`
- `p0075`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0075.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0075.txt`
- `p0076`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0076.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0076.txt`
- `p0077`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0077.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0077.txt`
- `p0078`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0078.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0078.txt`
- `p0079`: image `/tmp/novels/nelly-armstrong-whitehead/pages/p0079.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/nelly-armstrong-whitehead/draft/p0079.txt`
