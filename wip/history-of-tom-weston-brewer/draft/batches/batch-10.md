# Draft Transcription Batch 10 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p0227`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0227.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0227.txt`
- `p0228`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0228.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0228.txt`
- `p0229`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0229.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0229.txt`
- `p0230`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0230.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0230.txt`
- `p0231`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0231.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0231.txt`
- `p0232`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0232.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0232.txt`
- `p0233`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0233.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0233.txt`
- `p0234`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0234.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0234.txt`
- `p0235`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0235.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0235.txt`
- `p0236`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0236.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0236.txt`
- `p0237`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0237.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0237.txt`
- `p0238`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0238.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0238.txt`
- `p0239`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0239.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0239.txt`
- `p0240`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0240.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0240.txt`
- `p0241`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0241.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0241.txt`
- `p1000`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p1000.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p1000.txt`
- `p1001`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p1001.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p1001.txt`
- `p1002`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p1002.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p1002.txt`
- `p1003`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p1003.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p1003.txt`
- `p1004`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p1004.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p1004.txt`
- `p1005`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p1005.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p1005.txt`
- `p1006`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p1006.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p1006.txt`
- `p1007`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p1007.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p1007.txt`
- `p1008`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p1008.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p1008.txt`
- `p1009`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p1009.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p1009.txt`
