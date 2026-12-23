# Draft Transcription Batch 18 (25 pages)

1. First read the transcription rules and markup specification in `/home/antigravity/tkgally/19c-novels/prompts/transcribe.md`.
2. For each page listed below, inspect the scan image directly with `view_file` (do NOT use IA's `_djvu.txt` or OCR files; transcribe strictly from the visual scan) and write the exact page-markup transcription to its output `.txt` file using `write_to_file`.
3. Watch carefully for two known pitfalls: NEVER modernize or normalize unusual/old spellings (e.g. keep `neophite`, `shew`, `connexion`, `to-day` exactly as printed), and keep roman parentheses/brackets OUTSIDE `<i>…</i>` tags.
4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase that page; instead append `{"page": "<stem>", "error": "recitation"}` to `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/log.jsonl` and continue to the next page.

5. **1791 Minerva Press printing notes:** Convert long s (`ſ`) to `s` carefully (watch `f` vs `s` in words and proper names). OMIT bottom-right catchwords (e.g. `Edward,`, `LET-`, `ſufficient`), printer’s signatures (`VOL. I. B`, `B 2`, `VOL. II. O`), running heads (`LAKE OF WINDERMERE.`), and drop-head titles (`THE LAKE OF WINDERMERE.`) above Letter I (`p0011`) and Letter LXVI (`p0263`). Format letter headings as `# Letter I.` followed by `[[subtitle]] Major Umphreville to Edward.` (combining the centered sender / `TO` / recipient lines into one `[[subtitle]]` line in title case; if `THE SAME TO THE SAME.`, write `[[subtitle]] The Same to the Same.`). Drop initials followed by full capitals stay in full capitals without `<sc>` (e.g. `WILL`, `STRANGE`). Keep genuine 1791 spellings and misprints untouched (e.g. `syren`, `honor`, `morgages`, `moment’s`, `burthen`).

## Pages in this batch

- `p0444`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0444.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0444.txt`
- `p0445`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0445.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0445.txt`
- `p0446`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0446.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0446.txt`
- `p0447`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0447.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0447.txt`
- `p0448`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0448.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0448.txt`
- `p0449`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0449.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0449.txt`
- `p0450`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0450.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0450.txt`
- `p0451`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0451.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0451.txt`
- `p0452`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0452.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0452.txt`
- `p0453`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0453.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0453.txt`
- `p0454`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0454.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0454.txt`
- `p0455`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0455.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0455.txt`
- `p0456`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0456.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0456.txt`
- `p0457`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0457.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0457.txt`
- `p0458`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0458.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0458.txt`
- `p0459`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0459.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0459.txt`
- `p0460`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0460.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0460.txt`
- `p0461`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0461.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0461.txt`
- `p0462`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0462.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0462.txt`
- `p0463`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0463.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0463.txt`
- `p0464`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0464.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0464.txt`
- `p0465`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0465.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0465.txt`
- `p0466`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0466.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0466.txt`
- `p0467`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0467.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0467.txt`
- `p0468`: image `/tmp/novels/lake-of-windermere-anonymous/pages/p0468.jpg` -> write `/home/antigravity/tkgally/19c-novels/wip/lake-of-windermere-anonymous/draft/p0468.txt`
