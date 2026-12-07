# Draft Transcription Batch 9 (4 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/david-dumps-bayly/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p0205`: image `/tmp/novels/david-dumps-bayly/pages/p0205.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/david-dumps-bayly/draft/p0205.txt`
- `p0206`: image `/tmp/novels/david-dumps-bayly/pages/p0206.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/david-dumps-bayly/draft/p0206.txt`
- `p0207`: image `/tmp/novels/david-dumps-bayly/pages/p0207.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/david-dumps-bayly/draft/p0207.txt`
- `p0208`: image `/tmp/novels/david-dumps-bayly/pages/p0208.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/david-dumps-bayly/draft/p0208.txt`
