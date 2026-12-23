# Draft Transcription Batch 12 (1 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/history-of-miss-biddy-farmer-anon/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p0275`: image `/tmp/novels/history-of-miss-biddy-farmer-anon/pages/p0275.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/history-of-miss-biddy-farmer-anon/draft/p0275.txt`
