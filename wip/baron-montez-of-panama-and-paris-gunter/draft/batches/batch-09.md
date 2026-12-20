# Draft Transcription Batch 9 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p0205`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0205.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0205.txt`
- `p0206`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0206.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0206.txt`
- `p0207`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0207.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0207.txt`
- `p0208`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0208.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0208.txt`
- `p0209`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0209.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0209.txt`
- `p0210`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0210.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0210.txt`
- `p0211`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0211.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0211.txt`
- `p0212`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0212.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0212.txt`
- `p0213`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0213.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0213.txt`
- `p0214`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0214.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0214.txt`
- `p0215`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0215.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0215.txt`
- `p0216`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0216.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0216.txt`
- `p0217`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0217.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0217.txt`
- `p0218`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0218.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0218.txt`
- `p0219`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0219.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0219.txt`
- `p0220`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0220.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0220.txt`
- `p0221`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0221.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0221.txt`
- `p0222`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0222.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0222.txt`
- `p0223`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0223.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0223.txt`
- `p0224`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0224.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0224.txt`
- `p0225`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0225.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0225.txt`
- `p0226`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0226.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0226.txt`
- `p0227`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0227.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0227.txt`
- `p0228`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0228.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0228.txt`
- `p0229`: image `/tmp/novels/baron-montez-of-panama-and-paris-gunter/pages/p0229.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/baron-montez-of-panama-and-paris-gunter/draft/p0229.txt`
