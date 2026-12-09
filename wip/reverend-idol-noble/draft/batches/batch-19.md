# Draft Transcription Batch 19 (5 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/reverend-idol-noble/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p0454`: image `/tmp/novels/reverend-idol-noble/pages/p0454.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/reverend-idol-noble/draft/p0454.txt`
- `p0455`: image `/tmp/novels/reverend-idol-noble/pages/p0455.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/reverend-idol-noble/draft/p0455.txt`
- `p0456`: image `/tmp/novels/reverend-idol-noble/pages/p0456.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/reverend-idol-noble/draft/p0456.txt`
- `p0457`: image `/tmp/novels/reverend-idol-noble/pages/p0457.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/reverend-idol-noble/draft/p0457.txt`
- `p0458`: image `/tmp/novels/reverend-idol-noble/pages/p0458.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/reverend-idol-noble/draft/p0458.txt`
