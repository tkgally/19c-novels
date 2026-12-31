#!/usr/bin/env python3
"""Check whether a novel's text duplicates any already-published novel in books/.

Compares texts by shared 8-word sequences (shingles), ignoring case, punctuation, and page markup,
and measures the share of the shorter text's unique 8-word sequences found in the other. Stops
(exit status 1) when any match reaches the threshold (default 10%).

Usage:
  check_duplicate.py BOOK_DIR [--books-dir DIR] [--threshold 0.10]
      Compare wip/<slug> or books/<slug> against all other published novels in books/.
  check_duplicate.py TEXT_FILE [TEXT_FILE ...] [--books-dir DIR] [--threshold 0.10]
      Compare one or more plain-text files (e.g. Internet Archive *_djvu.txt) against books/.
  check_duplicate.py --ia IDENT [IDENT ...] [--books-dir DIR] [--threshold 0.10]
      Fetch the Internet Archive _djvu.txt OCR text for one or more items and compare against books/.
  check_duplicate.py --all [--books-dir DIR] [--threshold 0.10]
      Compare every pair of published novels in books/ against each other.

Standard library only.
"""
import argparse, collections, itertools, json, os, re, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import compile_book  # noqa: E402
import ia  # noqa: E402

SHINGLE_LEN = 8
THRESHOLD = 0.10
SAMPLE_MASK = 15  # 1/16 deterministic subsample for fast --all candidate nomination

CORR_RE = re.compile(r"\[\[corr [^|\[\]]*\|([^\[\]]*)\]\]")
SUPPLIED_RE = re.compile(r"\[\[supplied ([^\[\]]+)\]\]")
CONT_HYPH_RE = re.compile(r"-\s*\n+\s*(?:\[\[page [^\]]*\]\]\s*)*\[\[cont\]\]")
MARK_RE = re.compile(r"\[\[[^\[\]]*\]\]")
INLINE_TAG_RE = re.compile(r"</?(?:i|b|sc|sup|sub|pref(?:\s+to=\"[^\"]*\")?)>")
BLOCK_TAG_RE = re.compile(r"</?(?:verse|blockquote)>")
HEADING_RE = re.compile(r"^#{1,3}\s+", re.M)
LINE_HYPH_RE = re.compile(r"([A-Za-z])-\s*\n\s*([A-Za-z])")
WORD_RE = re.compile(r"[^\W_]+")


def strip_markup(text):
    """Strip page-file markup and rejoin hyphenated line/page breaks."""
    t = CORR_RE.sub(r"\1", text)
    t = SUPPLIED_RE.sub(r"\1", t)
    t = CONT_HYPH_RE.sub("", t)
    t = MARK_RE.sub(" ", t)
    t = INLINE_TAG_RE.sub("", t)
    t = BLOCK_TAG_RE.sub(" ", t)
    t = HEADING_RE.sub("", t)
    t = LINE_HYPH_RE.sub(r"\1\2", t)
    return t


def words(text):
    """Lowercase word tokens from text, ignoring case, punctuation, and markup."""
    return WORD_RE.findall(strip_markup(text).lower())


def shingles(word_list, n=SHINGLE_LEN):
    """Set of unique n-word tuples from a list of lowercase words."""
    if len(word_list) < n:
        return set()
    return set(zip(*(itertools.islice(word_list, i, None) for i in range(n))))


def overlap_score(shingles_a, shingles_b):
    """Return (score, shared, shorter_len): share of the shorter set's sequences found in the other."""
    denom = min(len(shingles_a), len(shingles_b))
    if denom == 0:
        return 0.0, 0, 0
    if len(shingles_a) <= len(shingles_b):
        shared = len(shingles_a & shingles_b)
    else:
        shared = len(shingles_b & shingles_a)
    return shared / denom, shared, denom


def read_book_text(bookdir):
    """Read and concatenate all page files in bookdir/pages/ in page order."""
    pdir = os.path.join(bookdir, "pages")
    if not os.path.isdir(pdir):
        return ""
    files = compile_book.page_files_sorted(os.listdir(pdir))
    parts = []
    for f in files:
        with open(os.path.join(pdir, f), encoding="utf-8", errors="replace") as fh:
            parts.append(fh.read())
    return "\n".join(parts)


def read_text_files(paths):
    """Read and concatenate one or more plain-text files."""
    parts = []
    for p in paths:
        with open(p, encoding="utf-8", errors="replace") as fh:
            parts.append(fh.read())
    return "\n".join(parts)


def fetch_ia_ocr(identifiers):
    """Download and concatenate the _djvu.txt OCR text for one or more Internet Archive items."""
    parts = []
    for ident in identifiers:
        md = ia.metadata(ident)
        files = ia.pick_files(md)
        ocr = files.get("ocr_text")
        if not ocr:
            raise RuntimeError(f"IA item {ident!r} has no _djvu.txt OCR file")
        url = f"https://archive.org/download/{urllib.parse.quote(ident)}/{urllib.parse.quote(ocr['name'])}"
        raw = ia.get(url)
        parts.append(raw.decode("utf-8", errors="replace"))
    return "\n".join(parts)


def published_slugs(books_dir):
    """Sorted slugs of published books under books_dir (those with a pages/ directory)."""
    if not os.path.isdir(books_dir):
        return []
    return sorted(
        d for d in os.listdir(books_dir)
        if os.path.isdir(os.path.join(books_dir, d, "pages"))
    )


def book_slug(bookdir):
    """Return book.json's id if present, otherwise the directory basename."""
    cfg_path = os.path.join(bookdir, "book.json")
    if os.path.exists(cfg_path):
        try:
            with open(cfg_path, encoding="utf-8") as fh:
                cfg = json.load(fh)
            if cfg.get("id"):
                return cfg["id"]
        except ValueError:
            pass
    return os.path.basename(os.path.normpath(bookdir))


def check_against_books(cand_shingles, books_dir=None, exclude_slug=None, threshold=THRESHOLD, n=SHINGLE_LEN):
    """Compare cand_shingles against every published book in books_dir.

    Returns (matches, best, n_checked), where:
      - matches: list of (score, slug, shared, denom) with score >= threshold, highest first
      - best: highest-scoring (score, slug, shared, denom) overall, or None
      - n_checked: number of published books compared
    """
    books_dir = books_dir or os.path.join(REPO, "books")
    matches = []
    best = None
    n_checked = 0
    for slug in published_slugs(books_dir):
        if exclude_slug and slug == exclude_slug:
            continue
        n_checked += 1
        ref_sh = shingles(words(read_book_text(os.path.join(books_dir, slug))), n=n)
        score, shared, denom = overlap_score(cand_shingles, ref_sh)
        entry = (score, slug, shared, denom)
        if best is None or score > best[0]:
            best = entry
        if score >= threshold:
            matches.append(entry)
    matches.sort(key=lambda x: (-x[0], x[1]))
    return matches, best, n_checked


def check_book(bookdir, books_dir=None, exclude_slug=None, threshold=THRESHOLD, n=SHINGLE_LEN):
    """Compare a book directory (wip/<slug> or books/<slug>) against all other published books."""
    slug = exclude_slug if exclude_slug is not None else book_slug(bookdir)
    cand_sh = shingles(words(read_book_text(bookdir)), n=n)
    return check_against_books(cand_sh, books_dir=books_dir, exclude_slug=slug, threshold=threshold, n=n)


def check_text(text, books_dir=None, exclude_slug=None, threshold=THRESHOLD, n=SHINGLE_LEN):
    """Compare raw text (e.g. IA _djvu.txt) against all published books."""
    cand_sh = shingles(words(text), n=n)
    return check_against_books(cand_sh, books_dir=books_dir, exclude_slug=exclude_slug, threshold=threshold, n=n)


def check_all_books(books_dir=None, threshold=THRESHOLD, n=SHINGLE_LEN):
    """Compare every pair of published books in books_dir.

    Uses a deterministic 1/16 subsample inverted index to nominate candidate pairs across large corpora
    (exact all-pairs for small corpora or short books), then computes exact full-set 8-word sequence
    overlap for every nominated pair.

    Returns (matches, best, n_books), where:
      - matches: list of (score, slug_a, slug_b, shared, denom) with score >= threshold, highest first
      - best: highest-scoring pair overall, or None
      - n_books: number of published books scanned
    """
    books_dir = books_dir or os.path.join(REPO, "books")
    slugs = published_slugs(books_dir)
    n_books = len(slugs)
    if n_books < 2:
        return [], None, n_books

    # For small test corpora, compute all pairs directly without subsampling.
    if n_books <= 25:
        all_sh = {slug: shingles(words(read_book_text(os.path.join(books_dir, slug))), n=n) for slug in slugs}
        matches = []
        best = None
        for i, sa in enumerate(slugs):
            for sb in slugs[i + 1:]:
                score, shared, denom = overlap_score(all_sh[sa], all_sh[sb])
                entry = (score, sa, sb, shared, denom)
                if best is None or score > best[0]:
                    best = entry
                if score >= threshold:
                    matches.append(entry)
        matches.sort(key=lambda x: (-x[0], x[1], x[2]))
        return matches, best, n_books

    # Large corpus: build 1/16 subsample inverted index in one streaming pass.
    inv = collections.defaultdict(list)
    counts = {}
    short_slugs = set()
    for idx, slug in enumerate(slugs):
        sh = shingles(words(read_book_text(os.path.join(books_dir, slug))), n=n)
        counts[slug] = len(sh)
        if len(sh) < 500:
            short_slugs.add(idx)
        for s in sh:
            if (hash(s) & SAMPLE_MASK) == 0:
                inv[s].append(idx)

    pair_hits = collections.Counter()
    for posting in inv.values():
        if 2 <= len(posting) <= 30:
            for a, b in itertools.combinations(posting, 2):
                pair_hits[(a, b)] += 1
    inv.clear()

    # Nominate every pair with >= 2 sampled hits, plus top sampled pairs and any short-book pairs.
    candidates = {pair for pair, c in pair_hits.items() if c >= 2}
    for pair, _ in pair_hits.most_common(50):
        candidates.add(pair)
    for idx in short_slugs:
        for other in range(n_books):
            if other != idx:
                candidates.add((min(idx, other), max(idx, other)))

    # Group candidates by first index and verify exact full-set overlap.
    needed = {i for pair in candidates for i in pair}
    cache = {}

    def get_sh(idx):
        if idx not in cache:
            cache[idx] = shingles(words(read_book_text(os.path.join(books_dir, slugs[idx]))), n=n)
        return cache[idx]

    matches = []
    best = None
    # Process in deterministic order; keep cache small by loading on demand and evicting unused?
    # Typically only a few dozen books appear in candidates; safe to cache them.
    if len(needed) <= 100:
        for a, b in sorted(candidates):
            score, shared, denom = overlap_score(get_sh(a), get_sh(b))
            entry = (score, slugs[a], slugs[b], shared, denom)
            if best is None or score > best[0]:
                best = entry
            if score >= threshold:
                matches.append(entry)
    else:
        by_a = collections.defaultdict(list)
        for a, b in candidates:
            by_a[a].append(b)
        for a in sorted(by_a):
            sh_a = shingles(words(read_book_text(os.path.join(books_dir, slugs[a]))), n=n)
            for b in sorted(by_a[a]):
                sh_b = shingles(words(read_book_text(os.path.join(books_dir, slugs[b]))), n=n)
                score, shared, denom = overlap_score(sh_a, sh_b)
                entry = (score, slugs[a], slugs[b], shared, denom)
                if best is None or score > best[0]:
                    best = entry
                if score >= threshold:
                    matches.append(entry)

    matches.sort(key=lambda x: (-x[0], x[1], x[2]))
    return matches, best, n_books


def format_match(score, slug, shared, denom):
    return f"{slug}: {score * 100:.2f}% ({shared}/{denom} shared {SHINGLE_LEN}-word sequences)"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("targets", nargs="*", help="Book directory (wip/<slug> or books/<slug>) or text file(s) (*_djvu.txt)")
    ap.add_argument("--ia", nargs="+", metavar="IDENT", help="Fetch and check Internet Archive _djvu.txt for these identifiers")
    ap.add_argument("--all", action="store_true", help="Compare every pair of published novels in books/")
    ap.add_argument("--books-dir", default=os.path.join(REPO, "books"), help="Directory of published books (default: books/)")
    ap.add_argument("--exclude", default=None, help="Published slug to exclude from comparison")
    ap.add_argument("--threshold", type=float, default=THRESHOLD, help=f"Match threshold as fraction (default: {THRESHOLD})")
    a = ap.parse_args(argv)

    modes = sum([bool(a.targets), bool(a.ia), bool(a.all)])
    if modes != 1:
        ap.error("provide exactly one of: TARGETS, --ia IDENT ..., or --all")

    if a.all:
        matches, best, n_books = check_all_books(books_dir=a.books_dir, threshold=a.threshold)
        if matches:
            print(f"check_duplicate FAIL: {len(matches)} pair(s) >= {a.threshold * 100:.1f}% across {n_books} published novels:")
            for score, sa, sb, shared, denom in matches:
                print(f"  {sa} <-> {sb}: {score * 100:.2f}% ({shared}/{denom} shared {SHINGLE_LEN}-word sequences)")
            return 1
        top = (f"highest: {best[0] * 100:.4f}% ({best[1]} <-> {best[2]}, {best[3]}/{best[4]})"
               if best else "no pairs")
        print(f"check_duplicate PASS: 0 pairs >= {a.threshold * 100:.1f}% across {n_books} published novels ({top})")
        return 0

    if a.ia:
        text = fetch_ia_ocr(a.ia)
        label = ", ".join(a.ia)
        matches, best, n_checked = check_text(text, books_dir=a.books_dir, exclude_slug=a.exclude, threshold=a.threshold)
    elif len(a.targets) == 1 and os.path.isdir(a.targets[0]):
        label = a.targets[0]
        matches, best, n_checked = check_book(a.targets[0], books_dir=a.books_dir, exclude_slug=a.exclude, threshold=a.threshold)
    else:
        for p in a.targets:
            if not os.path.isfile(p):
                ap.error(f"not a file: {p}")
        label = ", ".join(a.targets)
        text = read_text_files(a.targets)
        matches, best, n_checked = check_text(text, books_dir=a.books_dir, exclude_slug=a.exclude, threshold=a.threshold)

    if matches:
        print(f"check_duplicate FAIL ({label}): {len(matches)} match(es) >= {a.threshold * 100:.1f}% across {n_checked} published novels:")
        for score, slug, shared, denom in matches:
            print("  " + format_match(score, slug, shared, denom))
        return 1
    top = f"highest: {format_match(*best)}" if best else "no published novels"
    print(f"check_duplicate PASS ({label}): 0 matches >= {a.threshold * 100:.1f}% across {n_checked} published novels ({top})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
