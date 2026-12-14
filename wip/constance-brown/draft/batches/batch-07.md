# Draft Transcription Batch 7 (10 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/constance-brown/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p0155`: image `/tmp/novels/constance-brown/pages/p0155.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/constance-brown/draft/p0155.txt`
- `p0156`: image `/tmp/novels/constance-brown/pages/p0156.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/constance-brown/draft/p0156.txt`
- `p0157`: image `/tmp/novels/constance-brown/pages/p0157.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/constance-brown/draft/p0157.txt`
- `p0158`: image `/tmp/novels/constance-brown/pages/p0158.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/constance-brown/draft/p0158.txt`
- `p0159`: image `/tmp/novels/constance-brown/pages/p0159.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/constance-brown/draft/p0159.txt`
- `p0160`: image `/tmp/novels/constance-brown/pages/p0160.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/constance-brown/draft/p0160.txt`
- `p0161`: image `/tmp/novels/constance-brown/pages/p0161.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/constance-brown/draft/p0161.txt`
- `p0162`: image `/tmp/novels/constance-brown/pages/p0162.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/constance-brown/draft/p0162.txt`
- `p0163`: image `/tmp/novels/constance-brown/pages/p0163.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/constance-brown/draft/p0163.txt`
- `p0164`: image `/tmp/novels/constance-brown/pages/p0164.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/constance-brown/draft/p0164.txt`
