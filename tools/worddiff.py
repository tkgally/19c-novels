#!/usr/bin/env python3
"""Compare transcribed page files against Internet Archive _djvu.txt to catch dropped lines or sentences.

Diagnostic only: never copy text from _djvu.txt — always inspect flagged pages on the scan.
"""

import argparse, difflib, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compile_book  # noqa: E402

KNOWN_TAG_RE = re.compile(r"</?(?:i|b|sc|verse|blockquote|sup|sub|pref(?:\s+to=\"[^\"]*\")?)>")
CORR_RE = re.compile(r"\[\[corr [^|\[\]]*\|([^\[\]]*)\]\]")
SUPPLIED_RE = re.compile(r"\[\[supplied ([^\[\]]+)\]\]")
MARK_RE = re.compile(r"\[\[[^\[\]]*\]\]")
HEADING_RE = re.compile(r"^#{1,3}\s+", re.M)
WORD_RE = re.compile(r"[A-Za-z]+")


def strip_page_markup(text):
    """Strip only known page-markup tags so stray '<' cannot swallow prose."""
    t = CORR_RE.sub(r"\1", text)
    t = SUPPLIED_RE.sub(r"\1", t)
    t = MARK_RE.sub(" ", t)
    t = KNOWN_TAG_RE.sub(" ", t)
    t = HEADING_RE.sub("", t)
    return t


def extract_page_words(pages_dir, prefix=""):
    """Return list of (lowercase_word, leaf_stem) across sorted page files."""
    files = compile_book.page_files_sorted(os.listdir(pages_dir))
    if prefix:
        files = [f for f in files if f.startswith(prefix)]
    words = []
    for fname in files:
        stem = fname[:-4]
        text = strip_page_markup(open(os.path.join(pages_dir, fname), encoding="utf-8").read())
        for w in WORD_RE.findall(text):
            words.append((w.lower(), stem))
    return words


def find_dropped_runs(djvu_text, page_words, min_net=5):
    """Return list of (leaf_stem, djvu_len, our_len, snippet) for net-dropped runs >= min_net."""
    djvu_words = [w.lower() for w in WORD_RE.findall(djvu_text)]
    our_words = [w for w, _ in page_words]
    sm = difflib.SequenceMatcher(None, djvu_words, our_words, autojunk=False)
    hits = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        dlen = i2 - i1
        olen = j2 - j1
        if tag in ("delete", "replace") and dlen >= min_net + 1 and (dlen - olen) >= min_net:
            stem = page_words[min(j1, len(page_words) - 1)][1] if page_words else "p0000"
            snippet = " ".join(djvu_words[i1:min(i2, i1 + 18)])
            hits.append((stem, dlen, olen, snippet))
    return djvu_words, our_words, hits


def main():
    ap = argparse.ArgumentParser(description="Check transcribed pages against IA _djvu.txt for dropped lines.")
    ap.add_argument("pages_dir", help="Directory containing pNNNN.txt files")
    ap.add_argument("djvu_txt", help="Path to Internet Archive *_djvu.txt file")
    ap.add_argument("--prefix", default="", help="Optional filename prefix to filter a single volume (e.g. p0, p1, p2)")
    ap.add_argument("--min-net", type=int, default=5, help="Minimum net dropped words to report (default: 5)")
    args = ap.parse_args()

    djvu_text = open(args.djvu_txt, encoding="utf-8", errors="replace").read()
    page_words = extract_page_words(args.pages_dir, prefix=args.prefix)
    djvu_words, our_words, hits = find_dropped_runs(djvu_text, page_words, min_net=args.min_net)
    print(f"worddiff ({args.prefix or 'all'}): djvu={len(djvu_words)} ours={len(our_words)} flagged={len(hits)}")
    for stem, dlen, olen, snippet in hits:
        print(f"  {stem}: -{dlen}/+{olen}  {snippet}")


if __name__ == "__main__":
    main()
