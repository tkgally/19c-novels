# Draft Transcription Batch 8 (6 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/queenshithe-rowe/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p0183`: image `/tmp/novels/queenshithe-rowe/pages/p0183.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/queenshithe-rowe/draft/p0183.txt`
- `p0184`: image `/tmp/novels/queenshithe-rowe/pages/p0184.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/queenshithe-rowe/draft/p0184.txt`
- `p0185`: image `/tmp/novels/queenshithe-rowe/pages/p0185.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/queenshithe-rowe/draft/p0185.txt`
- `p0186`: image `/tmp/novels/queenshithe-rowe/pages/p0186.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/queenshithe-rowe/draft/p0186.txt`
- `p0187`: image `/tmp/novels/queenshithe-rowe/pages/p0187.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/queenshithe-rowe/draft/p0187.txt`
- `p0188`: image `/tmp/novels/queenshithe-rowe/pages/p0188.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/queenshithe-rowe/draft/p0188.txt`
