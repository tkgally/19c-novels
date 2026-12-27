# OCR Fallback Corrections Task

Read `/home/antigravity/tkgally/19c-novels/prompts/verify.md`. Each page below was first read by local Tesseract OCR (`*.raw.txt`), so running heads, page numbers, italics, small capitals, `[[cont]]`, headings, and misread letters need to be corrected against the scan image (`view_file`) using ONLY JSONL `{"find": ..., "replace": ...}` lines written to `*.corr`.

- `p0264`: image `/tmp/novels/that-girl-from-texas-walworth/pages/p0264.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/that-girl-from-texas-walworth/draft/_fallback/p0264.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/that-girl-from-texas-walworth/draft/_fallback/p0264.corr`
- `p0265`: image `/tmp/novels/that-girl-from-texas-walworth/pages/p0265.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/that-girl-from-texas-walworth/draft/_fallback/p0265.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/that-girl-from-texas-walworth/draft/_fallback/p0265.corr`
- `p0266`: image `/tmp/novels/that-girl-from-texas-walworth/pages/p0266.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/that-girl-from-texas-walworth/draft/_fallback/p0266.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/that-girl-from-texas-walworth/draft/_fallback/p0266.corr`
