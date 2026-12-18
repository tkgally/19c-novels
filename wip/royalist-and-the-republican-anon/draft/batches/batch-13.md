# Draft Transcription Batch 13 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/log.jsonl` and continue to the next page.

## Pages in this batch

- `p0305`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p0305.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p0305.txt`
- `p0306`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p0306.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p0306.txt`
- `p0307`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p0307.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p0307.txt`
- `p0308`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p0308.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p0308.txt`
- `p0309`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p0309.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p0309.txt`
- `p0310`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p0310.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p0310.txt`
- `p0311`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p0311.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p0311.txt`
- `p0312`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p0312.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p0312.txt`
- `p0313`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p0313.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p0313.txt`
- `p0314`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p0314.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p0314.txt`
- `p1005`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p1005.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p1005.txt`
- `p1006`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p1006.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p1006.txt`
- `p1007`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p1007.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p1007.txt`
- `p1008`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p1008.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p1008.txt`
- `p1009`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p1009.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p1009.txt`
- `p1010`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p1010.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p1010.txt`
- `p1011`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p1011.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p1011.txt`
- `p1012`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p1012.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p1012.txt`
- `p1013`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p1013.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p1013.txt`
- `p1014`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p1014.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p1014.txt`
- `p1015`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p1015.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p1015.txt`
- `p1016`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p1016.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p1016.txt`
- `p1017`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p1017.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p1017.txt`
- `p1018`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p1018.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p1018.txt`
- `p1019`: image `/tmp/novels/royalist-and-the-republican-anon/pages/p1019.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/royalist-and-the-republican-anon/draft/p1019.txt`
