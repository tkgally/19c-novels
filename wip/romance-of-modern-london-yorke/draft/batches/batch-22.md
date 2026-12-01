# Draft Transcription Batch 22 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p2008`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2008.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2008.txt`
- `p2009`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2009.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2009.txt`
- `p2010`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2010.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2010.txt`
- `p2011`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2011.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2011.txt`
- `p2012`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2012.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2012.txt`
- `p2013`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2013.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2013.txt`
- `p2014`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2014.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2014.txt`
- `p2015`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2015.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2015.txt`
- `p2016`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2016.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2016.txt`
- `p2017`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2017.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2017.txt`
- `p2018`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2018.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2018.txt`
- `p2019`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2019.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2019.txt`
- `p2020`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2020.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2020.txt`
- `p2021`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2021.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2021.txt`
- `p2022`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2022.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2022.txt`
- `p2023`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2023.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2023.txt`
- `p2024`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2024.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2024.txt`
- `p2025`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2025.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2025.txt`
- `p2026`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2026.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2026.txt`
- `p2027`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2027.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2027.txt`
- `p2028`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2028.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2028.txt`
- `p2029`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2029.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2029.txt`
- `p2030`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2030.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2030.txt`
- `p2031`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2031.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2031.txt`
- `p2032`: image `/tmp/novels/romance-of-modern-london-yorke/pages/p2032.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/romance-of-modern-london-yorke/draft/p2032.txt`
