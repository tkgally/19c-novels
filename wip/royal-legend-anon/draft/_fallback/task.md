# OCR Fallback Corrections Task

Read `/home/antigravity/tkgally/19c-novels/prompts/verify.md`. Each page below was first read by local Tesseract OCR (`*.raw.txt`), so running heads, page numbers, italics, small capitals, `[[cont]]`, headings, and misread letters need to be corrected against the scan image (`view_file`) using ONLY JSONL `{"find": ..., "replace": ...}` lines written to `*.corr`.

- `p0009`: image `/tmp/novels/royal-legend-anon/pages/p0009.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/royal-legend-anon/draft/_fallback/p0009.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/royal-legend-anon/draft/_fallback/p0009.corr`
