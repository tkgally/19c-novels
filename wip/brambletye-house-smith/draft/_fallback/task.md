# OCR Fallback Corrections Task

Read `/home/antigravity/tkgally/19c-novels/prompts/verify.md`. Each page below was first read by local Tesseract OCR (`*.raw.txt`), so running heads, page numbers, italics, small capitals, `[[cont]]`, headings, and misread letters need to be corrected against the scan image (`view_file`) using ONLY JSONL `{"find": ..., "replace": ...}` lines written to `*.corr`.

- `p2361`: image `/tmp/novels/brambletye-house-smith/pages/p2361.jpg` | raw `/home/antigravity/tkgally/19c-novels/wip/brambletye-house-smith/draft/_fallback/p2361.raw.txt` -> write `/home/antigravity/tkgally/19c-novels/wip/brambletye-house-smith/draft/_fallback/p2361.corr`
