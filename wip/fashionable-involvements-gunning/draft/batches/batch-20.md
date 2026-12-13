# Draft Transcription Batch 20 (4 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/fashionable-involvements-gunning/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p1235`: image `/tmp/novels/fashionable-involvements-gunning/pages/p1235.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/fashionable-involvements-gunning/draft/p1235.txt`
- `p1236`: image `/tmp/novels/fashionable-involvements-gunning/pages/p1236.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/fashionable-involvements-gunning/draft/p1236.txt`
- `p1237`: image `/tmp/novels/fashionable-involvements-gunning/pages/p1237.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/fashionable-involvements-gunning/draft/p1237.txt`
- `p1238`: image `/tmp/novels/fashionable-involvements-gunning/pages/p1238.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/fashionable-involvements-gunning/draft/p1238.txt`
