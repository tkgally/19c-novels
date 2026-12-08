#!/usr/bin/env python3
"""Sampled re-transcription quality audit across already-published novels.

Replaces the planted-error check with independent re-transcription from page images:
  1. sample            Draw a reproducible stratified sample across published books.
  2. fetch             Download only the needed page images from Google Drive and anonymize them.
  3. prepare           Write blind re-transcription batch tasks for Gemini Pro (and optional Flash comparison).
  4. diff              Compare re-transcriptions against published pages word-by-word and markup-by-markup.
  5. prepare-adjudicate Generate magnified scan crops and blind A/B(/C) adjudication tasks for every diff.
  6. score             Unblind verdicts (plus optional manual overrides), compute rates, 95% CIs, and model comparison.
  7. record            Append/update the completed audit summary in data/audits.json.

All scans, crops, and working files stay outside the repository (e.g. /tmp/novels/audit-001/).
"""
import argparse
import collections
import datetime
import difflib
import hashlib
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import compile_book  # noqa: E402
import drive_cache  # noqa: E402
import normalize  # noqa: E402
import ocr_batch  # noqa: E402

CATEGORIES = [
    "misread-letter",
    "wrong-word",
    "modernized-spelling",
    "dropped-word",
    "added-or-doubled-word",
    "punctuation",
    "hyphenation",
    "italics-or-sc",
    "structure-or-markup",
]

STRATA_AGES = ("older", "newer")
STRATA_TIERS = ("early", "modern_direct", "modern_fallback")

WORD_RE = re.compile(r"[A-Za-zÀ-ÿ0-9]+(?:['’\-][A-Za-zÀ-ÿ0-9]+)*")
CORR_RE = re.compile(r"\[\[corr ([^|\]]*)\|([^\]]*)\]\]")
SUPPLIED_RE = re.compile(r"\[\[supplied ([^\]]*)\]\]")
FALLBACK_NOTE_RE = re.compile(r"\b(tesseract|ocr fallback|fallback)\b", re.I)

TOKEN_RE = re.compile(
    r"⏎"
    r"|\[\[(?:cont|break|center|right|subtitle|caption|image|blank|gap|stream|fnref [^\]]*|fn [^\]]*|side:[^\]]*)\]\]"
    r"|</?(?:i|b|sc|blockquote|verse|pref(?:\s+[^>]*)?)>"
    r"|(?<=^)#{1,3}(?=\s)|(?<=⏎)#{1,3}(?=\s)"
    r"|[A-Za-zÀ-ÿ0-9]+(?:['’\-][A-Za-zÀ-ÿ0-9]+)*-?"
    r"|[^\s]"
)


def sha_seed(s):
    return int(hashlib.sha1(s.encode("utf-8")).hexdigest(), 16)


def count_words(text):
    """Deterministic plain-text word count for a page-markup file."""
    out = []
    for ln in text.splitlines():
        s = ln.strip()
        if not s or re.fullmatch(r"\[\[(?:page [^\]]*|blank|break)\]\]", s):
            continue
        if re.match(r"\[\[image:[^\]]*\]\]", s):
            continue
        if s in ("<blockquote>", "</blockquote>", "<verse>", "</verse>"):
            continue
        s = re.sub(r"^\[\[fn [^\]]*\]\]\s*", "", s)
        s = re.sub(r"\[\[fnref [^\]]*\]\]", "", s)
        s = CORR_RE.sub(r"\2", s)
        s = SUPPLIED_RE.sub(r"\1", s).replace("[[gap]]", "")
        s = re.sub(r"\[\[side:\s*([^\]]*)\]\]", r" \1 ", s)
        s = re.sub(r"\[\[(?:cont|right|center|subtitle|caption|stream)\]\]\s*", "", s)
        s = re.sub(r"^#{1,3}\s+", "", s)
        s = re.sub(r"</?[a-z]+(?: [^>]*)?>", "", s)
        out.append(s)
    return len(WORD_RE.findall(" ".join(out)))


def canonicalize(text, is_published=False):
    """Normalize page markup for fair word-by-word and markup-by-markup comparison.

    Returns (canonical_text, corr_spans) where corr_spans lists (printed, corrected) from published [[corr]].
    """
    text = normalize.norm_page(text)
    corrs = []
    if is_published:
        def _keep_printed(m):
            corrs.append((m.group(1), m.group(2)))
            return m.group(1)
        text = CORR_RE.sub(_keep_printed, text)
        text = SUPPLIED_RE.sub(r"\1", text)
    lines = []
    for ln in text.splitlines():
        s = ln.strip()
        if re.fullmatch(r"\[\[page [^\]]*\]\]", s):
            continue
        if re.match(r"\[\[image:[^\]]*\]\]", s):
            lines.append("[[image]]")
            continue
        lines.append(s)
    # Collapse multiple blank lines to single paragraph break marker ⏎
    paras, cur = [], []
    for ln in lines:
        if not ln:
            if cur:
                paras.append("\n".join(cur))
                cur = []
        else:
            cur.append(ln)
    if cur:
        paras.append("\n".join(cur))
    joined = " ⏎ ".join(paras)
    # Normalize markup equivalences that compile/render identically:
    # 1. X<sc>xxx</sc> vs <sc>Xxxx</sc>, adjacent <sc> runs, and trailing punctuation inside vs outside </sc>
    joined = re.sub(r"\b([A-Z])<sc>([a-z][^<]*)</sc>", r"<sc>\1\2</sc>", joined)
    joined = re.sub(r"</sc>(\s+)<sc>", r"\1", joined)
    joined = re.sub(r"([.,;:!?])</sc>", r"</sc>\1", joined)
    # 2. Optional blank line between </verse> and [[right]] attribution, or heading and [[subtitle]]
    joined = re.sub(r"</verse>\s*⏎\s*\[\[right\]\]", "</verse> [[right]]", joined)
    joined = re.sub(r"(^|⏎\s*)(#{1,3}\s+[^\n⏎]+?)\s*⏎\s*(\[\[subtitle\]\])", r"\1\2 \3", joined)
    # Normalize quote curliness (straight vs curly is mechanical normalization, not a reading error)
    joined = joined.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
    joined = re.sub(r"[ \t]+", " ", joined).strip()
    return joined, corrs


def tokenize(canon_text):
    return TOKEN_RE.findall(canon_text)


def join_tokens(toks):
    out = []
    for t in toks:
        if not out:
            out.append(t)
        elif t in (".", ",", ";", ":", "!", "?", ")", "]", "</i>", "</sc>", "</b>", "</pref>", "—"):
            out[-1] += t
        elif out[-1] in ("(", "[", "<i>", "<sc>", "<b>", "<pref>", "—", "[[cont]]"):
            out[-1] += t
        else:
            out.append(t)
    return " ".join(out)


def _is_markup_tok(t):
    return t == "⏎" or t.startswith("[[") or (t.startswith("<") and t.endswith(">")) or t in ("#", "##", "###")


def _is_inline_style_tok(t):
    return t in ("<i>", "</i>", "<sc>", "</sc>", "<b>", "</b>")


def _is_punct_tok(t):
    return not _is_markup_tok(t) and not re.search(r"[A-Za-zÀ-ÿ0-9]", t)


def guess_category(pub_toks, ret_toks):
    """Best-effort initial category suggestion for a diff spot (confirmed during adjudication)."""
    all_t = pub_toks + ret_toks
    if all_t and all(_is_inline_style_tok(t) for t in all_t):
        return "italics-or-sc"
    if all_t and all(_is_markup_tok(t) for t in all_t):
        return "structure-or-markup"
    if all_t and all(_is_punct_tok(t) for t in all_t):
        return "punctuation"
    pub_words = [t for t in pub_toks if not _is_markup_tok(t) and not _is_punct_tok(t)]
    ret_words = [t for t in ret_toks if not _is_markup_tok(t) and not _is_punct_tok(t)]
    if pub_words == ret_words:
        if any(_is_inline_style_tok(t) for t in all_t):
            return "italics-or-sc"
        if any(_is_markup_tok(t) for t in all_t):
            return "structure-or-markup"
        return "punctuation"
    # Hyphenation differences (e.g. to-day vs today, or split two words vs hyphenated)
    if "".join(pub_words).replace("-", "").lower() == "".join(ret_words).replace("-", "").lower():
        if "-" in "".join(pub_words) or "-" in "".join(ret_words):
            return "hyphenation"
    if not pub_words and ret_words:
        return "dropped-word"
    if pub_words and not ret_words:
        return "added-or-doubled-word"
    if len(pub_words) == 1 and len(ret_words) == 1:
        a, b = pub_words[0].lower(), ret_words[0].lower()
        if difflib.SequenceMatcher(None, a, b).ratio() >= 0.65:
            # Check classic archaic/modernized pairs
            if (a, b) in {("show", "shew"), ("shew", "show"), ("connection", "connexion"), ("connexion", "connection"),
                          ("choose", "chuse"), ("chuse", "choose"), ("gray", "grey"), ("grey", "gray")}:
                return "modernized-spelling"
            return "misread-letter"
        return "wrong-word"
    if len(ret_words) > len(pub_words):
        return "dropped-word"
    if len(pub_words) > len(ret_words):
        return "added-or-doubled-word"
    return "wrong-word"


def diff_page(pub_text, ret_text):
    """Compare published and re-transcribed page texts; return list of structured diff spots."""
    pub_c, corrs = canonicalize(pub_text, is_published=True)
    ret_c, _ = canonicalize(ret_text, is_published=False)
    ptoks = tokenize(pub_c)
    rtoks = tokenize(ret_c)
    sm = difflib.SequenceMatcher(None, ptoks, rtoks, autojunk=False)
    raw_ops = [op for op in sm.get_opcodes() if op[0] != "equal"]
    if not raw_ops:
        return []
    # Merge contiguous ops, or matching opening/closing inline style tags around a short span
    def _has_open_style(op):
        seg = ptoks[op[1]:op[2]] + rtoks[op[3]:op[4]]
        return any(t in ("<i>", "<sc>", "<b>") for t in seg)

    def _has_close_style(op):
        seg = ptoks[op[1]:op[2]] + rtoks[op[3]:op[4]]
        return any(t in ("</i>", "</sc>", "</b>") for t in seg)

    merged = [list(raw_ops[0])]
    for tag, i1, i2, j1, j2 in raw_ops[1:]:
        prev = merged[-1]
        gap_p, gap_r = i1 - prev[2], j1 - prev[4]
        is_tag_pair = _has_open_style(prev) and _has_close_style((tag, i1, i2, j1, j2)) and gap_p <= 6 and gap_r <= 6
        if (gap_p == 0 and gap_r == 0) or is_tag_pair:
            prev[0] = "replace"
            prev[2] = i2
            prev[4] = j2
        else:
            merged.append([tag, i1, i2, j1, j2])
    spots = []
    for idx, (tag, i1, i2, j1, j2) in enumerate(merged, 1):
        p_seg = ptoks[i1:i2]
        r_seg = rtoks[j1:j2]
        # Skip pure straight/curly or empty diffs (defensive)
        if p_seg == r_seg:
            continue
        p_str = join_tokens(p_seg)
        r_str = join_tokens(r_seg)
        ctx_before = join_tokens(ptoks[max(0, i1 - 10):i1])
        ctx_after = join_tokens(ptoks[i2:min(len(ptoks), i2 + 10)])
        search_toks = [t for t in ptoks[max(0, i1 - 4):min(len(ptoks), i2 + 4)] if not _is_markup_tok(t)]
        # Note if this spot overlaps a published [[corr]] printed reading
        touched_corr = [f"{pr}→{co}" for pr, co in corrs if pr and (pr in p_str or pr in (ctx_before + " " + p_str + " " + ctx_after))]
        spots.append({
            "idx": idx,
            "i1": i1,
            "i2": i2,
            "pub": p_str,
            "ret": r_str,
            "context_before": ctx_before,
            "context_after": ctx_after,
            "search_phrase": " ".join(search_toks[:6]),
            "suggested_category": guess_category(p_seg, r_seg),
            "touches_corr": touched_corr[:3],
        })
    return spots


# ------------------------------------------------------------------ statistics

def _poisson_cdf(k, lam):
    if lam <= 0:
        return 1.0
    s = 0.0
    term = math.exp(-lam)
    for i in range(k + 1):
        s += term
        if i < k:
            term *= lam / (i + 1)
    return s


def poisson_ci(k, words, alpha=0.05):
    """Exact Garwood 95% CI for rate per 1,000 words."""
    if words <= 0:
        return 0.0, 0.0
    kw = words / 1000.0
    if k <= 0:
        lo = 0.0
    else:
        a, b = 0.0, max(1.0, float(k))
        while 1.0 - _poisson_cdf(k - 1, b) < alpha / 2:
            b *= 2
        for _ in range(80):
            m = (a + b) / 2
            if 1.0 - _poisson_cdf(k - 1, m) < alpha / 2:
                a = m
            else:
                b = m
        lo = (a + b) / 2
    a, b = float(k), max(1.0, float(k) + 10.0)
    while _poisson_cdf(k, b) > alpha / 2:
        b *= 2
    for _ in range(80):
        m = (a + b) / 2
        if _poisson_cdf(k, m) > alpha / 2:
            a = m
        else:
            b = m
    hi = (a + b) / 2
    return round(lo / kw, 3), round(hi / kw, 3)


def cluster_bootstrap_ci(book_pairs, seed="boot", n_boot=2000, alpha=0.05):
    """Book-level cluster bootstrap 95% CI for errors per 1,000 words.

    book_pairs: list of (errors, words) per sampled book.
    """
    n = len(book_pairs)
    if n == 0 or sum(w for _, w in book_pairs) <= 0:
        return 0.0, 0.0
    rng = random.Random(sha_seed(seed))
    rates = []
    for _ in range(n_boot):
        es = ws = 0
        for _ in range(n):
            e, w = book_pairs[rng.randrange(n)]
            es += e
            ws += w
        if ws > 0:
            rates.append(1000.0 * es / ws)
    rates.sort()
    lo_i = max(0, int(math.floor((alpha / 2) * len(rates))))
    hi_i = min(len(rates) - 1, int(math.ceil((1 - alpha / 2) * len(rates))) - 1)
    return round(rates[lo_i], 3), round(rates[hi_i], 3)


def headline_ci(total_errors, total_words, book_pairs, seed="boot"):
    """Conservative 95% CI: exact Poisson when errors==0, envelope of Poisson & cluster bootstrap otherwise."""
    p_lo, p_hi = poisson_ci(total_errors, total_words)
    b_lo, b_hi = cluster_bootstrap_ci(book_pairs, seed=seed)
    if total_errors == 0 or len(book_pairs) < 2:
        return p_lo, p_hi, (p_lo, p_hi), (b_lo, b_hi)
    return round(min(p_lo, b_lo), 3), round(max(p_hi, b_hi), 3), (p_lo, p_hi), (b_lo, b_hi)


# --------------------------------------------------------------- book metadata

def load_previously_audited(path):
    """Return set of (slug, page) already audited in data/audits.json."""
    if not path or not os.path.exists(path):
        return set()
    data = json.load(open(path, encoding="utf-8"))
    runs = data.get("audits", []) if isinstance(data, dict) else data
    seen = set()
    for run in runs:
        for item in run.get("sample", []):
            seen.add((item["slug"], item["page"]))
    return seen


def reading_leaves(bookdir):
    """Return set of leaf IDs belonging to reading divisions of a book."""
    book, _ = compile_book.compile_book(bookdir)
    leaves = set()
    for d in book.get("divisions", []):
        if not d.get("reading"):
            continue
        if d.get("first_leaf"):
            leaves.add(d["first_leaf"])
        for b in d.get("blocks", []):
            if b.get("leaf"):
                leaves.add(b["leaf"])
            for s in _block_strings(b):
                leaves.update(re.findall(r'<pb [^>]*leaf="(p\d+[a-z]?)"', s))
        for n in d.get("notes", []):
            if n.get("leaf"):
                leaves.add(n["leaf"])
    return leaves


def _block_strings(b):
    out = []
    for k in ("text", "caption"):
        if isinstance(b.get(k), str):
            out.append(b[k])
    for p in b.get("paragraphs", []):
        if isinstance(p, dict) and isinstance(p.get("text"), str):
            out.append(p["text"])
        elif isinstance(p, str):
            out.append(p)
    for st in b.get("stanzas", []):
        out.extend(st)
    for row in b.get("rows", []):
        out.extend(row)
    return out


def scan_corpus(repo):
    """Collect metadata and stratification features for every published book."""
    broot = os.path.join(repo, "books")
    pub_f = os.path.join(repo, "data", "published.json")
    pub_times = json.load(open(pub_f, encoding="utf-8")) if os.path.exists(pub_f) else {}
    books = []
    if not os.path.isdir(broot):
        return books
    for slug in sorted(os.listdir(broot)):
        bdir = os.path.join(broot, slug)
        bf = os.path.join(bdir, "book.json")
        if not os.path.exists(bf):
            continue
        cfg = json.load(open(bf, encoding="utf-8"))
        sf = os.path.join(bdir, "source.json")
        src = json.load(open(sf, encoding="utf-8")) if os.path.exists(sf) else {}
        pdir = os.path.join(bdir, "pages")
        pfiles = sorted(f for f in os.listdir(pdir) if re.fullmatch(r"p\d+[a-z]?\.txt", f)) if os.path.isdir(pdir) else []
        corrs = 0
        for pf in pfiles:
            corrs += open(os.path.join(pdir, pf), encoding="utf-8").read().count("[[corr ")
        corr_rate = 100.0 * corrs / max(len(pfiles), 1)
        total_bytes = sum(p.get("bytes", 0) for p in src.get("parts", []))
        total_files = sum(len(p.get("files", [])) for p in src.get("parts", []))
        kb_per_page = (total_bytes / max(total_files, 1)) / 1024.0 if total_files else 0.0
        notes = " ".join(cfg.get("notes_on_text", []))
        has_fb = bool(FALLBACK_NOTE_RE.search(notes))
        year = int(cfg.get("year", 0) or 0)
        tier = "early" if year < 1830 else ("modern_fallback" if has_fb else "modern_direct")
        books.append({
            "slug": slug,
            "version": cfg.get("version", 1),
            "year": year,
            "published_at": pub_times.get(slug, cfg.get("date", "")),
            "tier": tier,
            "has_fallback": has_fb,
            "contributor": cfg.get("source", {}).get("contributor", ""),
            "n_pages": len(pfiles),
            "corr_per_100": round(corr_rate, 2),
            "kb_per_page": round(kb_per_page, 1),
            "has_drive": bool(src.get("parts") and all(p.get("drive_id") for p in src["parts"])),
        })
    # Assign pipeline age (older vs newer half by published_at)
    by_pub = sorted(books, key=lambda b: (b["published_at"], b["slug"]))
    mid = len(by_pub) // 2
    older_slugs = {b["slug"] for b in by_pub[:mid]}
    # Assign scan_noise_proxy percentile rank across corpus
    by_corr = {b["slug"]: i / max(len(books) - 1, 1) for i, b in enumerate(sorted(books, key=lambda x: (x["corr_per_100"], x["slug"])))}
    by_kb = {b["slug"]: i / max(len(books) - 1, 1) for i, b in enumerate(sorted(books, key=lambda x: (x["kb_per_page"], x["slug"])))}
    for b in books:
        b["age"] = "older" if b["slug"] in older_slugs else "newer"
        b["stratum"] = f"{b['age']}:{b['tier']}"
        b["scan_noise_proxy"] = round(0.5 * (by_corr[b["slug"]] + by_kb[b["slug"]]), 3)
    return books


# ------------------------------------------------------------- subcommand 1: sample

def cmd_sample(a):
    os.makedirs(os.path.join(a.out, "_secret"), exist_ok=True)
    books = [b for b in scan_corpus(a.repo) if b["has_drive"] or a.allow_no_drive]
    if not books:
        sys.exit("No eligible published books found.")
    exclude = load_previously_audited(a.exclude_audits)
    rng = random.Random(sha_seed(a.seed))

    # Group by stratum
    by_stratum = collections.defaultdict(list)
    for b in books:
        by_stratum[b["stratum"]].append(b)

    chosen_books = []
    strata_keys = [f"{age}:{tier}" for age in STRATA_AGES for tier in STRATA_TIERS]
    for sk in strata_keys:
        pool = sorted(by_stratum.get(sk, []), key=lambda b: (b["scan_noise_proxy"], b["slug"]))
        if not pool:
            continue
        k = min(a.books_per_stratum, len(pool))
        # Split pool into k scan-noise quantiles so cleaner & noisier scans are both picked
        picks = []
        for qi in range(k):
            lo = (qi * len(pool)) // k
            hi = ((qi + 1) * len(pool)) // k
            bucket = pool[lo:max(hi, lo + 1)]
            picks.append(rng.choice(bucket))
        chosen_books.extend(picks)

    sample_items = []
    for b in chosen_books:
        bdir = os.path.join(a.repo, "books", b["slug"])
        rleaves = reading_leaves(bdir)
        pdir = os.path.join(bdir, "pages")
        cands = []
        for pf in sorted(os.listdir(pdir)):
            if not re.fullmatch(r"p\d+[a-z]?\.txt", pf):
                continue
            stem = pf[:-4]
            if rleaves and stem not in rleaves:
                continue
            if (b["slug"], stem) in exclude:
                continue
            txt = open(os.path.join(pdir, pf), encoding="utf-8").read()
            if "[[blank]]" in txt:
                continue
            wc = count_words(txt)
            if wc >= a.min_words:
                cands.append((stem, wc))
        if len(cands) < a.pages_per_book:
            sys.exit(f"Book {b['slug']} has only {len(cands)} eligible pages (< {a.pages_per_book})")
        picked = sorted(rng.sample(cands, a.pages_per_book))
        flash_set = set()
        if a.flash_pages_per_book > 0:
            fk = min(a.flash_pages_per_book, len(picked))
            flash_set = {p[0] for p in rng.sample(picked, fk)}
        for stem, wc in picked:
            sample_items.append({
                "slug": b["slug"],
                "version": b["version"],
                "page": stem,
                "stratum": b["stratum"],
                "age": b["age"],
                "tier": b["tier"],
                "year": b["year"],
                "published_at": b["published_at"],
                "contributor": b["contributor"],
                "scan_noise_proxy": b["scan_noise_proxy"],
                "words": wc,
                "models": ["pro", "flash"] if stem in flash_set else ["pro"],
            })

    # Shuffle deterministically and assign anonymized page IDs p0001..pNNNN
    rng.shuffle(sample_items)
    for i, item in enumerate(sample_items, 1):
        item["aid"] = f"p{i:04d}"

    manifest = {
        "id": a.id,
        "date": a.date or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"),
        "seed": a.seed,
        "corpus_books": len(books),
        "books_per_stratum": a.books_per_stratum,
        "pages_per_book": a.pages_per_book,
        "flash_pages_per_book": a.flash_pages_per_book,
        "min_words": a.min_words,
        "books": [
            {
                "slug": b["slug"],
                "version": b["version"],
                "year": b["year"],
                "stratum": b["stratum"],
                "published_at": b["published_at"],
                "contributor": b["contributor"],
                "corr_per_100": b["corr_per_100"],
                "kb_per_page": b["kb_per_page"],
                "scan_noise_proxy": b["scan_noise_proxy"],
            }
            for b in chosen_books
        ],
        "sample": sample_items,
    }
    mpath = os.path.join(a.out, "_secret", "manifest.json")
    json.dump(manifest, open(mpath, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    open(mpath, "a", encoding="utf-8").write("\n")

    tot_w = sum(x["words"] for x in sample_items)
    n_flash = sum(1 for x in sample_items if "flash" in x["models"])
    lines = [
        f"Audit {manifest['id']} (date={manifest['date']}, seed={manifest['seed']})",
        f"Sampled {len(sample_items)} pages across {len(chosen_books)} books ({tot_w:,} words; {n_flash} paired Flash pages):",
        "",
    ]
    for b in chosen_books:
        b_items = [x for x in sample_items if x["slug"] == b["slug"]]
        bw = sum(x["words"] for x in b_items)
        pgs = ", ".join(x["page"] for x in sorted(b_items, key=lambda x: x["page"]))
        lines.append(
            f"  [{b['stratum']:21}] {b['slug']} ({b['year']}, v{b['version']}, "
            f"noise={b['scan_noise_proxy']:.2f}, corr={b['corr_per_100']}/100p, {b['kb_per_page']}KB/p, {b['contributor']}): "
            f"{len(b_items)} pp, {bw:,} words ({pgs})"
        )
    summary = "\n".join(lines) + "\n"
    open(os.path.join(a.out, "sample_summary.txt"), "w", encoding="utf-8").write(summary)
    print(summary)


# -------------------------------------------------------------- subcommand 2: fetch

def cmd_fetch(a):
    manifest = json.load(open(os.path.join(a.out, "_secret", "manifest.json"), encoding="utf-8"))
    blind_imgs = os.path.join(a.out, "blind", "images")
    os.makedirs(blind_imgs, exist_ok=True)
    by_slug = collections.defaultdict(list)
    for item in manifest["sample"]:
        by_slug[item["slug"]].append(item)

    fetched = 0
    for slug, items in sorted(by_slug.items()):
        raw_dir = os.path.join(a.out, "_raw", slug)
        os.makedirs(raw_dir, exist_ok=True)
        need = [x["page"] for x in items if not any(os.path.exists(os.path.join(raw_dir, x["page"] + ext)) for ext in (".jpg", ".jpeg", ".png"))]
        if need:
            src_json = os.path.join(a.repo, "books", slug, "source.json")
            drive_cache.fetch(src_json, raw_dir, pages=",".join(sorted(set(need))))
        for item in items:
            src_img = next((os.path.join(raw_dir, item["page"] + ext) for ext in (".jpg", ".jpeg", ".png")
                            if os.path.exists(os.path.join(raw_dir, item["page"] + ext))), None)
            if not src_img:
                sys.exit(f"fetch: missing image for {slug} {item['page']}")
            ext = os.path.splitext(src_img)[1].lower()
            dst = os.path.join(blind_imgs, item["aid"] + ext)
            if not os.path.exists(dst):
                shutil.copyfile(src_img, dst)
            fetched += 1
    print(f"fetch: {fetched} anonymized page images ready in {blind_imgs}")


# ------------------------------------------------------------ subcommand 3: prepare

def cmd_prepare(a):
    manifest = json.load(open(os.path.join(a.out, "_secret", "manifest.json"), encoding="utf-8"))
    blind_imgs = os.path.join(a.out, "blind", "images")
    out_dir = os.path.join(a.out, f"retrans_{a.model}")
    bdir = os.path.join(out_dir, "batches")
    os.makedirs(bdir, exist_ok=True)
    prompt_abs = os.path.abspath(a.prompt)

    todo = []
    for item in manifest["sample"]:
        if a.model not in item.get("models", ["pro"]):
            continue
        aid = item["aid"]
        out_txt = os.path.abspath(os.path.join(out_dir, aid + ".txt"))
        if ocr_batch.is_complete_draft(out_txt):
            continue
        img = next((os.path.abspath(os.path.join(blind_imgs, aid + ext))
                    for ext in (".jpg", ".jpeg", ".png")
                    if os.path.exists(os.path.join(blind_imgs, aid + ext))), None)
        if not img:
            sys.exit(f"prepare: missing anonymized image for {aid} in {blind_imgs}")
        todo.append((aid, img, out_txt))

    batches = [todo[i:i + a.batch_size] for i in range(0, len(todo), a.batch_size)]
    log_p = os.path.abspath(os.path.join(out_dir, "log.jsonl"))
    batch_manifest = []
    for idx, batch in enumerate(batches, 1):
        bpath = os.path.abspath(os.path.join(bdir, f"batch-{idx:02d}.md"))
        lines = [
            f"# Blind Re-Transcription Batch {idx} ({a.model}, {len(batch)} pages)",
            "",
            "STRICT BLINDNESS & QUALITY RULES:",
            f"1. First read `{prompt_abs}` carefully.",
            "2. Use ONLY `view_file` and `write_to_file` — NEVER call `run_command` and NEVER read `books/`, `_secret/`, or any published transcription.",
            "3. For each anonymized scan image below, transcribe the page independently from scratch into page markup following every rule in `transcribe.md` (exact spelling, punctuation, capitals, italics `<i>…</i>`, small capitals `<sc>…</sc>`, `[[cont]]`, `[[break]]`, headings, footnotes; keep roman brackets outside `<i>…</i>`; never modernize old spellings).",
            f"4. If the platform blocks outputting any page due to a recitation/content filter, do NOT retry or rephrase; instead append `{{\"page\": \"<aid>\", \"error\": \"recitation\"}}` to `{log_p}` and continue to the next page.",
            "",
            "## Pages in this batch",
            "",
        ]
        for aid, img, out_txt in batch:
            lines.append(f"- `{aid}`: image `{img}` -> write `{out_txt}`")
        Path(bpath).write_text("\n".join(lines) + "\n", encoding="utf-8")
        batch_manifest.append({"batch": idx, "file": bpath, "pages": [x[0] for x in batch]})
    Path(os.path.join(bdir, "manifest.json")).write_text(json.dumps(batch_manifest, indent=2) + "\n", encoding="utf-8")
    print(f"prepare ({a.model}): {len(todo)} pages -> {len(batches)} batch(es) in {bdir}")


# --------------------------------------------------------------- subcommand 4: diff

def _merge_model_spots(pub_text, model_spots_by_name):
    """Merge diff spots across models (e.g. pro and flash) on the same page.

    Two model spots that overlap on published token indices [i1, i2) are merged into one adjudication spot.
    """
    all_raw = []
    for mname, spots in model_spots_by_name.items():
        for sp in spots:
            all_raw.append((sp["i1"], sp["i2"], mname, sp))
    all_raw.sort(key=lambda x: (x[0], x[1], x[2]))
    groups = []
    for i1, i2, mname, sp in all_raw:
        if groups:
            g = groups[-1]
            # Overlap or touch at identical insertion point
            if (i1 < g["i2"]) or (i1 == i2 == g["i1"] == g["i2"]):
                g["i2"] = max(g["i2"], i2)
                g["by_model"][mname] = sp
                continue
        groups.append({"i1": i1, "i2": i2, "by_model": {mname: sp}})

    merged = []
    for g in groups:
        # Pick primary metadata from pro if present else first model
        first_m = "pro" if "pro" in g["by_model"] else sorted(g["by_model"])[0]
        base = g["by_model"][first_m]
        readings = {m: sp["ret"] for m, sp in sorted(g["by_model"].items())}
        # Unique alternative readings (excluding exact match with pub)
        pub_s = base["pub"]
        # If models have slightly different i1/i2 span, keep each model's exact (pub, ret) pair
        pub_variants = {m: sp["pub"] for m, sp in sorted(g["by_model"].items())}
        if len(set(pub_variants.values())) > 1:
            # Keep separate spots when published spans differ so A/B comparison stays exact
            for m, sp in sorted(g["by_model"].items()):
                merged.append({
                    "i1": sp["i1"],
                    "i2": sp["i2"],
                    "pub": sp["pub"],
                    "readings": {m: sp["ret"]},
                    "caught_by": [m],
                    "context_before": sp["context_before"],
                    "context_after": sp["context_after"],
                    "search_phrase": sp["search_phrase"],
                    "suggested_category": sp["suggested_category"],
                    "touches_corr": sp["touches_corr"],
                })
        else:
            merged.append({
                "i1": g["i1"],
                "i2": g["i2"],
                "pub": pub_s,
                "readings": readings,
                "caught_by": sorted(g["by_model"]),
                "context_before": base["context_before"],
                "context_after": base["context_after"],
                "search_phrase": base["search_phrase"],
                "suggested_category": base["suggested_category"],
                "touches_corr": base["touches_corr"],
            })
    return merged


def cmd_diff(a):
    manifest = json.load(open(os.path.join(a.out, "_secret", "manifest.json"), encoding="utf-8"))
    models = [m.strip() for m in a.models.split(",") if m.strip()]
    fallback_sets = {}
    for m in models:
        fb_p = os.path.join(a.out, f"retrans_{m}", "fallback.json")
        fallback_sets[m] = set(json.load(open(fb_p, encoding="utf-8"))) if os.path.exists(fb_p) else set()

    all_spots = []
    missing = []
    per_model_counts = collections.Counter()
    exact_match_pages = collections.Counter()

    for item in manifest["sample"]:
        aid = item["aid"]
        pub_path = os.path.join(a.repo, "books", item["slug"], "pages", item["page"] + ".txt")
        pub_text = open(pub_path, encoding="utf-8").read()
        page_models = [m for m in models if m in item.get("models", ["pro"])]
        model_spots = {}
        item_methods = {}
        for m in page_models:
            rpath = os.path.join(a.out, f"retrans_{m}", aid + ".txt")
            if not ocr_batch.is_complete_draft(rpath):
                missing.append(f"{m}:{aid}")
                continue
            item_methods[m] = "ocr_fallback" if aid in fallback_sets[m] else "direct"
            rtext = open(rpath, encoding="utf-8").read()
            sp = diff_page(pub_text, rtext)
            model_spots[m] = sp
            per_model_counts[m] += len(sp)
            if not sp:
                exact_match_pages[m] += 1
        item["methods"] = item_methods
        merged = _merge_model_spots(pub_text, model_spots)
        for k, sp in enumerate(merged, 1):
            sp["spot_id"] = f"{aid}#{k}"
            sp["aid"] = aid
            sp["slug"] = item["slug"]
            sp["page"] = item["page"]
            sp["stratum"] = item["stratum"]
            all_spots.append(sp)

    # Save updated manifest (with direct/ocr_fallback method per page)
    mpath = os.path.join(a.out, "_secret", "manifest.json")
    json.dump(manifest, open(mpath, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    open(mpath, "a", encoding="utf-8").write("\n")

    dpath = os.path.join(a.out, "_secret", "diffs.json")
    json.dump(all_spots, open(dpath, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    open(dpath, "a", encoding="utf-8").write("\n")

    print(f"diff: {len(all_spots)} merged spot(s) across {len(manifest['sample'])} pages (missing={len(missing)})")
    for m in models:
        n_m = sum(1 for x in manifest["sample"] if m in x.get("models", ["pro"]))
        print(f"  {m:6}: {per_model_counts[m]} raw spot(s), {exact_match_pages[m]}/{n_m} exact-match pages")
    if missing:
        print("  MISSING:", ", ".join(missing[:20]))
        sys.exit(1)


# ------------------------------------------------- subcommand 5: prepare-adjudicate

ADJ_TASK = """# Blind Adjudication Batch {idx} ({n} spots)

You are checking disagreements between two (or three) independent transcriptions of pre-1914 English novel pages.
For EVERY spot below, inspect the scan image (magnified crop when available, plus the full anonymized page image if needed) with `view_file` and decide which option matches what is PRINTED on the scan, letter for letter, mark for mark, and format for format (`<i>`, `<sc>`, `[[cont]]`, `[[break]]`, paragraph breaks `⏎`).

CRITICAL RULES:
1. Use ONLY `view_file` and `write_to_file` — NEVER call `run_command` and NEVER read `books/` or `_secret/`.
2. The printed text ALWAYS wins, even for archaic spellings (`shew`, `connexion`, `to-day`), dialect, or obvious printer's misprints. Never prefer a modernized spelling over what is printed.
3. Ignore straight vs. curly quotes and spacing around punctuation (those are normalized automatically).
4. Keep roman parentheses/brackets OUTSIDE `<i>…</i>` (`(<i>aside</i>)`, NOT `<i>(aside)</i>`).
5. Categories (pick the single best match): `{cats}`.
6. If the print is genuinely illegible or defensibly either way (e.g. a smudged dot that could be either a comma or a period even zoomed in), choose `"verdict": "ambiguous"`.

Write ONE JSON object per spot, one per line, and nothing else, to `{out_file}`:
{{"spot_id": "p0001#1", "verdict": "A" | "B" | "C" | "neither" | "ambiguous", "print": "exact text/markup shown on scan", "category": "<category>", "sure": "high" | "medium" | "low", "note": "brief note on what you see"}}

## Spots

{spots_block}
"""


def assign_blind_options(spot):
    """Deterministically shuffle published + unique re-transcribed reading(s) into A, B [, C].

    Returns (options_dict, sources_dict) where options_dict maps 'A' -> text and sources_dict maps 'A' -> ['published', ...].
    """
    by_text = collections.OrderedDict()
    by_text.setdefault(spot["pub"], []).append("published")
    for m, txt in sorted(spot["readings"].items()):
        by_text.setdefault(txt, []).append(m)
    entries = list(by_text.items())
    rng = random.Random(sha_seed(f"blind:{spot['spot_id']}"))
    rng.shuffle(entries)
    labels = ["A", "B", "C", "D"]
    opts, srcs = {}, {}
    for lab, (txt, who) in zip(labels, entries):
        opts[lab] = txt
        srcs[lab] = who
    return opts, srcs


def cmd_prepare_adjudicate(a):
    spots = json.load(open(os.path.join(a.out, "_secret", "diffs.json"), encoding="utf-8"))
    blind_imgs = os.path.join(a.out, "blind", "images")
    adj_dir = os.path.join(a.out, "adjudicate")
    crops_dir = os.path.join(adj_dir, "crops")
    tasks_dir = os.path.join(adj_dir, "tasks")
    raw_dir = os.path.join(adj_dir, "raw")
    for d in (crops_dir, tasks_dir, raw_dir):
        os.makedirs(d, exist_ok=True)

    # Optionally generate magnified crops per spot via crop_spot.py
    crop_script = os.path.join(HERE, "crop_spot.py")
    blind_key = {}
    prepared = []
    for sp in spots:
        aid = sp["aid"]
        img = next((os.path.abspath(os.path.join(blind_imgs, aid + ext))
                    for ext in (".jpg", ".jpeg", ".png")
                    if os.path.exists(os.path.join(blind_imgs, aid + ext))), None)
        crop_p = os.path.abspath(os.path.join(crops_dir, sp["spot_id"].replace("#", "_") + ".png"))
        if not a.no_crops and not os.path.exists(crop_p) and img and sp.get("search_phrase"):
            r = subprocess.run(
                [sys.executable, crop_script, img, sp["search_phrase"], crop_p, "--scale", "3"],
                capture_output=True, text=True,
            )
            if r.returncode != 0 or not os.path.exists(crop_p):
                crop_p = None
        elif not os.path.exists(crop_p):
            crop_p = None

        opts, srcs = assign_blind_options(sp)
        blind_key[sp["spot_id"]] = {"options": opts, "sources": srcs, "crop": crop_p, "image": img}
        prepared.append((sp, opts, crop_p, img))

    kpath = os.path.join(a.out, "_secret", "adjudicate_key.json")
    json.dump(blind_key, open(kpath, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    open(kpath, "a", encoding="utf-8").write("\n")

    batches = [prepared[i:i + a.batch_size] for i in range(0, len(prepared), a.batch_size)]
    bmanifest = []
    for idx, batch in enumerate(batches, 1):
        out_f = os.path.abspath(os.path.join(raw_dir, f"batch-{idx:02d}.jsonl"))
        tfile = os.path.abspath(os.path.join(tasks_dir, f"batch-{idx:02d}.md"))
        blocks = []
        for sp, opts, crop_p, img in batch:
            lines = [f"### `{sp['spot_id']}` (suggested: `{sp['suggested_category']}`)"]
            if crop_p:
                lines.append(f"- Magnified crop: `{crop_p}` (full page if needed: `{img}`)")
            else:
                lines.append(f"- Full page image: `{img}`")
            lines.append(f"- Context: …{sp['context_before']} **[DIFF]** {sp['context_after']}…")
            for lab, txt in opts.items():
                lines.append(f"  - **{lab}**: `{txt}`")
            blocks.append("\n".join(lines))
        Path(tfile).write_text(
            ADJ_TASK.format(
                idx=idx, n=len(batch), cats=", ".join(CATEGORIES),
                out_file=out_f, spots_block="\n\n".join(blocks),
            ),
            encoding="utf-8",
        )
        bmanifest.append({"batch": idx, "task": tfile, "out": out_f, "spots": [x[0]["spot_id"] for x in batch]})
    Path(os.path.join(tasks_dir, "manifest.json")).write_text(json.dumps(bmanifest, indent=2) + "\n", encoding="utf-8")
    print(f"prepare-adjudicate: {len(spots)} spot(s) -> {len(batches)} batch(es) in {tasks_dir}")


# --------------------------------------------------------------- subcommand 6: score

def parse_verdicts(raw_dir):
    verdicts = {}
    if not os.path.isdir(raw_dir):
        return verdicts
    for f in sorted(os.listdir(raw_dir)):
        if not (f.endswith(".jsonl") or f.endswith(".txt")):
            continue
        for ln in open(os.path.join(raw_dir, f), encoding="utf-8"):
            ln = ln.strip().strip("`").rstrip(",")
            if not ln.startswith("{"):
                continue
            try:
                d = json.loads(ln)
                if d.get("spot_id"):
                    verdicts[d["spot_id"]] = d
            except ValueError:
                pass
    return verdicts


def classify_verdict(v, sources):
    """Unblind a verdict into ('published_error' | 'retrans_error' | 'both_wrong' | 'ambiguous', winning_models)."""
    choice = (v.get("verdict") or "").strip()
    if choice == "ambiguous":
        return "ambiguous", []
    if choice == "neither":
        return "both_wrong", []
    who = sources.get(choice, [])
    if "published" in who:
        return "retrans_error", who
    if who:
        return "published_error", who
    return "ambiguous", []


def cmd_score(a):
    manifest = json.load(open(os.path.join(a.out, "_secret", "manifest.json"), encoding="utf-8"))
    spots = json.load(open(os.path.join(a.out, "_secret", "diffs.json"), encoding="utf-8"))
    key = json.load(open(os.path.join(a.out, "_secret", "adjudicate_key.json"), encoding="utf-8"))
    verdicts = parse_verdicts(os.path.join(a.out, "adjudicate", "raw"))
    overrides = {}
    ov_path = a.overrides or os.path.join(a.out, "_secret", "overrides.json")
    if ov_path and os.path.exists(ov_path):
        overrides = json.load(open(ov_path, encoding="utf-8"))
    verdicts.update(overrides)

    # Optional scan quality tags per book (e.g. {"slug": "clean"|"moderate"|"rough"})
    sq_path = os.path.join(a.out, "_secret", "scan_quality.json")
    scan_qual = json.load(open(sq_path, encoding="utf-8")) if os.path.exists(sq_path) else {}

    unanswered = []
    review_list = []
    confirmed_errors = []
    ambiguous_list = []

    by_page_stats = {x["aid"]: {"diffs": 0, "published_errors": 0, "retrans_errors": 0, "ambiguous": 0} for x in manifest["sample"]}
    by_cat = collections.Counter()

    # Paired model tracking (for pages where both pro and flash ran)
    paired_aids = {x["aid"] for x in manifest["sample"] if set(x.get("models", [])) >= {"pro", "flash"}}
    model_stats = {
        "paired_pages": len(paired_aids),
        "paired_words": sum(x["words"] for x in manifest["sample"] if x["aid"] in paired_aids),
        "pub_err_both": 0,
        "pub_err_pro_only": 0,
        "pub_err_flash_only": 0,
        "retrans_err_pro": 0,
        "retrans_err_flash": 0,
        "retrans_err_both": 0,
        "ambiguous_paired": 0,
    }

    for sp in spots:
        sid = sp["spot_id"]
        aid = sp["aid"]
        by_page_stats[aid]["diffs"] += 1
        v = verdicts.get(sid)
        if not v:
            unanswered.append(sid)
            continue
        kinfo = key[sid]
        outcome, winners = classify_verdict(v, kinfo["sources"])
        cat = v.get("category") if v.get("category") in CATEGORIES else sp["suggested_category"]
        sure = v.get("sure", "medium")
        is_pub_err = outcome in ("published_error", "both_wrong")

        if is_pub_err:
            by_page_stats[aid]["published_errors"] += 1
            by_cat[cat] += 1
            confirmed_errors.append({
                "spot_id": sid,
                "slug": sp["slug"],
                "page": sp["page"],
                "stratum": sp["stratum"],
                "category": cat,
                "published": sp["pub"],
                "print": v.get("print", ""),
                "caught_by": sp["caught_by"],
                "outcome": outcome,
                "sure": sure,
                "note": v.get("note", ""),
                "context": f"…{sp['context_before']} [{sp['pub']}] {sp['context_after']}…",
                "crop": kinfo.get("crop"),
                "image": kinfo.get("image"),
            })
        elif outcome == "retrans_error":
            by_page_stats[aid]["retrans_errors"] += 1
        else:
            by_page_stats[aid]["ambiguous"] += 1
            ambiguous_list.append({
                "spot_id": sid,
                "slug": sp["slug"],
                "page": sp["page"],
                "published": sp["pub"],
                "readings": sp["readings"],
                "note": v.get("note", ""),
                "crop": kinfo.get("crop"),
                "image": kinfo.get("image"),
            })

        if is_pub_err or outcome == "ambiguous" or sure != "high":
            review_list.append({
                "spot_id": sid,
                "slug": sp["slug"],
                "page": sp["page"],
                "outcome": outcome,
                "sure": sure,
                "category": cat,
                "published": sp["pub"],
                "readings": sp["readings"],
                "print": v.get("print", ""),
                "note": v.get("note", ""),
                "crop": kinfo.get("crop"),
                "image": kinfo.get("image"),
            })

        # Paired Pro vs Flash accounting
        if aid in paired_aids:
            caught = set(sp["caught_by"])
            if is_pub_err:
                # Which model(s) differed from published AND either got it right or flagged the error
                if caught >= {"pro", "flash"}:
                    model_stats["pub_err_both"] += 1
                elif "pro" in caught:
                    model_stats["pub_err_pro_only"] += 1
                elif "flash" in caught:
                    model_stats["pub_err_flash_only"] += 1
            elif outcome == "retrans_error":
                # Models that disagreed with the correct published text made a re-transcription error
                if caught >= {"pro", "flash"}:
                    model_stats["retrans_err_both"] += 1
                elif "pro" in caught:
                    model_stats["retrans_err_pro"] += 1
                elif "flash" in caught:
                    model_stats["retrans_err_flash"] += 1
            else:
                model_stats["ambiguous_paired"] += 1

    if unanswered:
        print(f"WARNING: {len(unanswered)} unanswered spot(s): {unanswered[:10]}", file=sys.stderr)

    # Aggregate overall, per-book, and per-stratum
    tot_words = sum(x["words"] for x in manifest["sample"])
    tot_errs = sum(by_page_stats[x["aid"]]["published_errors"] for x in manifest["sample"])
    tot_amb = sum(by_page_stats[x["aid"]]["ambiguous"] for x in manifest["sample"])
    tot_retrans = sum(by_page_stats[x["aid"]]["retrans_errors"] for x in manifest["sample"])
    overall_rate = round(1000.0 * tot_errs / max(tot_words, 1), 3)

    by_book = []
    book_pairs = []
    for b in manifest["books"]:
        slug = b["slug"]
        items = [x for x in manifest["sample"] if x["slug"] == slug]
        bw = sum(x["words"] for x in items)
        be = sum(by_page_stats[x["aid"]]["published_errors"] for x in items)
        ba = sum(by_page_stats[x["aid"]]["ambiguous"] for x in items)
        br = sum(by_page_stats[x["aid"]]["retrans_errors"] for x in items)
        lo, hi = poisson_ci(be, bw)
        book_pairs.append((be, bw))
        by_book.append({
            "slug": slug,
            "version": b["version"],
            "year": b["year"],
            "stratum": b["stratum"],
            "scan_quality": scan_qual.get(slug, ""),
            "pages": len(items),
            "words": bw,
            "published_errors": be,
            "ambiguous": ba,
            "retrans_errors": br,
            "rate_per_1000": round(1000.0 * be / max(bw, 1), 3),
            "ci95_low": lo,
            "ci95_high": hi,
        })

    ci_lo, ci_hi, p_ci, b_ci = headline_ci(tot_errs, tot_words, book_pairs, seed=manifest["seed"] + ":boot")

    # By stratum & by pipeline method
    by_stratum = {}
    for sk in sorted({x["stratum"] for x in manifest["sample"]}):
        items = [x for x in manifest["sample"] if x["stratum"] == sk]
        sw = sum(x["words"] for x in items)
        se = sum(by_page_stats[x["aid"]]["published_errors"] for x in items)
        slo, shi = poisson_ci(se, sw)
        by_stratum[sk] = {"pages": len(items), "words": sw, "errors": se,
                          "rate_per_1000": round(1000.0 * se / max(sw, 1), 3), "ci95": [slo, shi]}

    sample_out = []
    for x in manifest["sample"]:
        st = by_page_stats[x["aid"]]
        sample_out.append({
            "slug": x["slug"],
            "version": x["version"],
            "page": x["page"],
            "stratum": x["stratum"],
            "scan_quality": scan_qual.get(x["slug"], ""),
            "models": x.get("models", ["pro"]),
            "methods": x.get("methods", {}),
            "words": x["words"],
            "diffs": st["diffs"],
            "published_errors": st["published_errors"],
            "retrans_errors": st["retrans_errors"],
            "ambiguous": st["ambiguous"],
        })

    result = {
        "id": manifest["id"],
        "date": manifest["date"],
        "seed": manifest["seed"],
        "corpus_books": manifest["corpus_books"],
        "summary": {
            "books": len(manifest["books"]),
            "pages": len(manifest["sample"]),
            "words": tot_words,
            "published_errors": tot_errs,
            "ambiguous": tot_amb,
            "retrans_errors": tot_retrans,
            "rate_per_1000": overall_rate,
            "ci95_low": ci_lo,
            "ci95_high": ci_hi,
            "poisson_ci95": list(p_ci),
            "bootstrap_ci95": list(b_ci),
            "by_category": {k: by_cat[k] for k in CATEGORIES if by_cat[k]},
            "by_stratum": by_stratum,
        },
        "model_comparison": model_stats if paired_aids else None,
        "by_book": by_book,
        "errors": [
            {k: e[k] for k in ("slug", "page", "stratum", "category", "published", "print", "caught_by", "outcome", "note")}
            for e in confirmed_errors
        ],
        "sample": sample_out,
    }

    rpath = os.path.join(a.out, "audit_result.json")
    json.dump(result, open(rpath, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    open(rpath, "a", encoding="utf-8").write("\n")

    revpath = os.path.join(a.out, "to_verify.json")
    json.dump(review_list, open(revpath, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    open(revpath, "a", encoding="utf-8").write("\n")

    # Write human-readable report.md
    md = [
        f"# Quality Audit {result['id']} ({result['date']})",
        "",
        f"- **Seed:** `{result['seed']}`",
        f"- **Sample:** {result['summary']['pages']} pages across {result['summary']['books']} of {result['corpus_books']} published books ({tot_words:,} words)",
        f"- **Confirmed published errors:** **{tot_errs}** (**{overall_rate:.2f} per 1,000 words**, 95% CI **{ci_lo:.2f}–{ci_hi:.2f}**; Poisson {p_ci[0]:.2f}–{p_ci[1]:.2f}, cluster bootstrap {b_ci[0]:.2f}–{b_ci[1]:.2f})",
        f"- **Ambiguous spots:** {tot_amb} | **Re-transcription errors:** {tot_retrans}",
        "",
        "## Errors by category",
        "",
    ]
    if by_cat:
        md.append("| Category | Count | Share |")
        md.append("|---|---:|---:|")
        for k in CATEGORIES:
            if by_cat[k]:
                md.append(f"| `{k}` | {by_cat[k]} | {100 * by_cat[k] / max(tot_errs, 1):.0f}% |")
    else:
        md.append("No confirmed published errors.")
    md += ["", "## Per-book results", "", "| Book | Stratum | Pages | Words | Errors | Rate / 1,000 | 95% CI |", "|---|---|---:|---:|---:|---:|---|"]
    for b in by_book:
        md.append(f"| `{b['slug']}` (v{b['version']}, {b['year']}) | `{b['stratum']}` | {b['pages']} | {b['words']:,} | {b['published_errors']} | {b['rate_per_1000']:.2f} | {b['ci95_low']:.2f}–{b['ci95_high']:.2f} |")
    if paired_aids:
        md += [
            "",
            "## Paired model comparison (Pro vs. Flash)",
            "",
            f"- Paired pages: {model_stats['paired_pages']} ({model_stats['paired_words']:,} words)",
            f"- Published errors caught by **both**: {model_stats['pub_err_both']} | **Pro only**: {model_stats['pub_err_pro_only']} | **Flash only** (Pro blind spots): {model_stats['pub_err_flash_only']}",
            f"- Re-transcription errors (false alarms): **Pro only**: {model_stats['retrans_err_pro']} | **Flash only**: {model_stats['retrans_err_flash']} | **both**: {model_stats['retrans_err_both']}",
        ]
    open(os.path.join(a.out, "report.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print(f"score: {tot_errs} confirmed published errors in {tot_words:,} words = {overall_rate:.2f}/1,000 (95% CI {ci_lo:.2f}–{ci_hi:.2f}); {len(review_list)} spot(s) in {revpath}")


# -------------------------------------------------------------- subcommand 7: record

def cmd_record(a):
    res = json.load(open(a.result, encoding="utf-8"))
    db_path = a.audits_file
    if os.path.exists(db_path):
        db = json.load(open(db_path, encoding="utf-8"))
    else:
        db = {"audits": []}
    audits = [x for x in db.get("audits", []) if x.get("id") != res["id"]]
    audits.append(res)
    audits.sort(key=lambda x: (x.get("date", ""), x.get("id", "")))
    db["audits"] = audits
    os.makedirs(os.path.dirname(os.path.abspath(db_path)), exist_ok=True)
    json.dump(db, open(db_path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    open(db_path, "a", encoding="utf-8").write("\n")
    print(f"record: saved {res['id']} into {db_path} ({len(audits)} total audit(s))")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("sample")
    s.add_argument("--repo", default=REPO)
    s.add_argument("--out", required=True)
    s.add_argument("--id", required=True)
    s.add_argument("--seed", required=True)
    s.add_argument("--date")
    s.add_argument("--books-per-stratum", type=int, default=2)
    s.add_argument("--pages-per-book", type=int, default=5)
    s.add_argument("--flash-pages-per-book", type=int, default=0)
    s.add_argument("--min-words", type=int, default=30)
    s.add_argument("--exclude-audits", default=os.path.join(REPO, "data", "audits.json"))
    s.add_argument("--allow-no-drive", action="store_true")
    s.set_defaults(f=cmd_sample)

    s = sub.add_parser("fetch")
    s.add_argument("--repo", default=REPO)
    s.add_argument("--out", required=True)
    s.set_defaults(f=cmd_fetch)

    s = sub.add_parser("prepare")
    s.add_argument("--out", required=True)
    s.add_argument("--model", default="pro")
    s.add_argument("--prompt", default=os.path.join(REPO, "prompts", "transcribe.md"))
    s.add_argument("--batch-size", type=int, default=12)
    s.set_defaults(f=cmd_prepare)

    s = sub.add_parser("diff")
    s.add_argument("--repo", default=REPO)
    s.add_argument("--out", required=True)
    s.add_argument("--models", default="pro")
    s.set_defaults(f=cmd_diff)

    s = sub.add_parser("prepare-adjudicate")
    s.add_argument("--out", required=True)
    s.add_argument("--batch-size", type=int, default=25)
    s.add_argument("--no-crops", action="store_true")
    s.set_defaults(f=cmd_prepare_adjudicate)

    s = sub.add_parser("score")
    s.add_argument("--out", required=True)
    s.add_argument("--overrides")
    s.set_defaults(f=cmd_score)

    s = sub.add_parser("record")
    s.add_argument("--result", required=True)
    s.add_argument("--audits-file", default=os.path.join(REPO, "data", "audits.json"))
    s.set_defaults(f=cmd_record)

    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
