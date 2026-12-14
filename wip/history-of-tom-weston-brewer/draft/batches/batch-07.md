# Draft Transcription Batch 7 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p0150`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0150.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0150.txt`
- `p0151`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0151.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0151.txt`
- `p0152`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0152.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0152.txt`
- `p0153`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0153.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0153.txt`
- `p0154`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0154.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0154.txt`
- `p0155`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0155.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0155.txt`
- `p0156`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0156.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0156.txt`
- `p0157`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0157.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0157.txt`
- `p0158`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0158.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0158.txt`
- `p0159`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0159.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0159.txt`
- `p0160`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0160.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0160.txt`
- `p0161`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0161.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0161.txt`
- `p0162`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0162.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0162.txt`
- `p0165`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0165.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0165.txt`
- `p0166`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0166.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0166.txt`
- `p0167`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0167.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0167.txt`
- `p0168`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0168.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0168.txt`
- `p0169`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0169.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0169.txt`
- `p0170`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0170.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0170.txt`
- `p0171`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0171.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0171.txt`
- `p0172`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0172.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0172.txt`
- `p0173`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0173.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0173.txt`
- `p0174`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0174.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0174.txt`
- `p0175`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0175.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0175.txt`
- `p0176`: image `/tmp/novels/history-of-tom-weston-brewer/pages/p0176.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-tom-weston-brewer/draft/p0176.txt`
