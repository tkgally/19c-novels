"""Regression tests for the 19c-novels (Forgotten Novels) tools. Fast, deterministic, no model calls, no network.

Run: tools/run_tests.sh
Rules (GEMINI.md): run at the start of every working session and after any edit under tools/;
every tool bug fixed gets a test here in the same commit; never loosen a test to get a novel published.
"""
import collections, copy, io, json, os, re, shutil, subprocess, sys, tempfile, unittest, zipfile
from PIL import Image

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
import build_site, carousel, check_duplicate, compile_book, corrections, crop_image, drive_cache, inline, judge, ledger, normalize, ocr_batch, ocr_fallback, preflight, prep_pages, publish, quality_audit, refusal, releases, render_epub, render_html as rh, render_odt, review, running_quotes, session_meter  # noqa: E402

SAMPLE = os.path.join(REPO, "tests", "sample")
CFG = {
    "id": "t", "version": 1, "date": "2026-01-01", "title": "T",
    "authors": [{"name": "A", "sort": "A"}],
    "place": "London", "publisher": "P", "year": 1850,
    "setting": "England", "period": "1840s",
    "summary": " ".join(["word"] * 45),
    "source": {"ia_identifier": "test00auth"},
    "history": [{"version": 1, "date": "2026-01-01", "note": "First publication."}],
    "audit": {"version": 1, "date": "2026-01-01", "pages": 6, "recall": "30/30", "real_errors": 0, "fixed": 0},
}


def comp(pages, **cfg):
    c = dict(CFG, **cfg)
    return compile_book.compile_pages(c, [(f"p{i:04d}", t) for i, t in enumerate(pages, 1)])


def texts(book):
    return [s for d in book["divisions"] for b in d["blocks"] for s in rh.strings(b)]


class QuotesAndInline(unittest.TestCase):
    def test_curly_quotes(self):
        self.assertEqual(inline.smart_quotes('"Yes," he said, \'tis so; don\'t.'), "“Yes,” he said, ’tis so; don’t.")
        self.assertEqual(inline.smart_quotes("called 'a little damp.'"), "called ‘a little damp.’")
        self.assertEqual(inline.smart_quotes("<i>Paul</i>'s"), "<i>Paul</i>’s")

    def test_convert_and_plain(self):
        w = []
        s = inline.convert('A & B <i>c</i> [[corr teh|the]] p. <pref>34</pref>[[fnref *]]', w.append)
        self.assertEqual(s, 'A &amp; B <i>c</i> <corr orig="teh">the</corr> p. <pageref n="34">34</pageref><noteref mark="*"/>')
        self.assertEqual(w, [])
        self.assertEqual(inline.plain(s), "A & B c the p. 34")
        self.assertEqual(inline.plain(s, corrected=False), "A & B c teh p. 34")


class NormalizeAndCorrections(unittest.TestCase):
    def test_modern_spacing_and_contractions(self):
        raw = "[[page 1]]\n\n“ What ! ” cried he ; “ do n't say so : it cannot be ! ”\n"
        norm = normalize.norm_page(raw)
        self.assertIn("“What!” cried he; “don't say so: it cannot be!”", norm)
        fb = ocr_fallback.raw_to_markup("First para-\ngraph.\n\nSecond line.")
        self.assertIn("First paragraph.", fb)

    def test_corrections_apply(self):
        draft = "[[page 1]]\n\nHe shewed the neophyte into the parlour.\n"
        reply = '{"find": "neophyte into", "replace": "neophite into"}\n'
        out, n, sk = corrections.apply(draft, reply)
        self.assertEqual(n, 1)
        self.assertEqual(sk, [])
        self.assertIn("neophite into", out)


class CompileAndMultiVolume(unittest.TestCase):
    def test_format_identifier(self):
        book, w = comp(["[[page 1]]\n# Chapter I.\n\nIt was an autumn evening."])
        self.assertEqual(book["format"], "forgotten-novels-json/1")
        self.assertEqual(w, [])

    def test_join_and_hyphen(self):
        book, w = comp(["[[page 1]]\n# Chapter I.\n\nThe road was with-", "[[page 2]]\n[[cont]]out end, and long", "[[page 3]]\n[[cont]]as well."])
        t = texts(book)
        self.assertEqual(t[1], 'The road was with<pb n="2" leaf="p0002"/>out end, and long <pb n="3" leaf="p0003"/>as well.')
        self.assertEqual(len([x for x in w if x.startswith("hyphen join")]), 1)

    def test_join_hyphen_inside_inline_tags(self):
        book, w = comp([
            "[[page 1]]\n# Chapter I.\n\nYou have heard, <i>ad nau-</i>",
            "[[page 2]]\n[[cont]]<i>seam</i>, of the <i>well-</i>",
            "[[page 3]]\n[[cont]]<i>known</i>—",
            "[[page 4]]\n[[cont]]<i>yes</i>, indeed.",
        ], keep_hyphens=["p0003"])
        t = texts(book)
        self.assertEqual(
            t[1],
            'You have heard, <i>ad nau</i><pb n="2" leaf="p0002"/><i>seam</i>, '
            'of the <i>well-</i><pb n="3" leaf="p0003"/><i>known</i>—<pb n="4" leaf="p0004"/><i>yes</i>, indeed.',
        )
        self.assertEqual(inline.plain(t[1]), "You have heard, ad nauseam, of the well-known—yes, indeed.")
        self.assertEqual(len([x for x in w if x.startswith("hyphen join")]), 1)

    def test_multivolume_three_decker_parts_and_titlepages(self):
        """Tom (2026-11-26): multi-volume novels open with Vol. I's title page, group each volume under Volume I / II…
        as Parts keeping each volume's own chapter numbering, and keep later volumes' title pages in the JSON only."""
        pages = [
            ("p0001", "[[page ?]]\n\n[[center]] A FORGOTTEN NOVEL.\n\n[[center]] VOL. I.\n\n[[center]] LONDON: 1865."),
            ("p0002", "[[page 1]]\n# Chapter I.\n\nVolume one begins here."),
            ("p0003", "[[page 2]]\n# Chapter II.\n\nVolume one continues."),
            ("p1001", "[[page ?]]\n\n[[center]] A FORGOTTEN NOVEL.\n\n[[center]] VOL. II.\n\n[[center]] LONDON: 1865."),
            ("p1002", "[[page 1]]\n# Chapter I.\n\nVolume two restarts at chapter one."),
        ]
        cfg = dict(
            CFG,
            volumes=2,
            source={
                "ia_identifier": "novel01auth",
                "items": [
                    {"ia_identifier": "novel01auth", "first_leaf": "p0000", "hidden_leaves": [], "label": "Volume I"},
                    {"ia_identifier": "novel02auth", "first_leaf": "p1000", "hidden_leaves": [], "label": "Volume II"},
                ],
            },
            divisions=[
                {"at": "p0001", "kind": "titlepage"},
                {"at": "p1001", "kind": "front", "reading": False, "title": "Title Page (Volume II)"},
            ],
            parts=[
                {"before": "p0002", "title": "Volume I"},
                {"before": "p1002", "title": "Volume II"},
            ],
        )
        book, w = compile_book.compile_pages(cfg, pages)
        self.assertEqual(w, [])
        # JSON keeps Vol. II's title page, while reading divisions omit it
        all_kinds = [(d["kind"], d["title"], d["reading"]) for d in book["divisions"]]
        self.assertIn(("front", "Title Page (Volume II)", False), all_kinds)
        rd = rh.reading_divisions(book)
        self.assertEqual([d["title"] for d in rd], ["Title Page", "Volume I", "Chapter I", "Chapter II", "Volume II", "Chapter I"])
        # TOC nests each volume's chapters under its Volume Part
        tree = rh.toc_tree(book)
        self.assertEqual(tree[0][0], "Title Page")
        self.assertEqual(tree[1][0], "Volume I")
        self.assertEqual([c[0] for c in tree[1][3]], ["Chapter I", "Chapter II"])
        self.assertEqual(tree[2][0], "Volume II")
        self.assertEqual([c[0] for c in tree[2][3]], ["Chapter I"])
        # EPUB and ODT render cleanly with multi-volume scan links and added part bookmarks
        epub_bytes = render_epub.render(book, None)
        odt_bytes = render_odt.render(book, None)
        with zipfile.ZipFile(io.BytesIO(epub_bytes)) as zf:
            title_xhtml = zf.read("OEBPS/text/title.xhtml").decode("utf-8")
            self.assertIn("novel01auth", title_xhtml)
            self.assertIn("novel02auth", title_xhtml)
            self.assertIn("Forgotten Novels edition", title_xhtml)
        with zipfile.ZipFile(io.BytesIO(odt_bytes)) as zf:
            content_xml = zf.read("content.xml").decode("utf-8")
            self.assertIn('text:name="div-d002"', content_xml)
            self.assertIn('text:name="div-d006"', content_xml)


class SampleBookAndPreflight(unittest.TestCase):
    def test_sample_builds_and_passes_preflight_without_external_jars(self):
        verdict, report, res = preflight.run(SAMPLE, skip_epubcheck=True, skip_odt=True)
        self.assertEqual(verdict, "INCOMPLETE", report)
        for k, (mode, _) in preflight.CHECKS.items():
            if mode == "enforce" and k not in ("epubcheck", "odt"):
                self.assertEqual(res[k], [], f"{k} failed: {res[k]}")

    def test_sample_passes_full_preflight_when_epubcheck_and_soffice_present(self):
        jar = os.environ.get("EPUBCHECK_JAR") or "/home/antigravity/.local/share/epubcheck/epubcheck-5.1.0/epubcheck.jar"
        if not (os.path.exists(jar) and shutil.which("soffice")):
            self.skipTest("epubcheck or soffice not installed in this environment")
        verdict, report, _ = preflight.run(SAMPLE, epubcheck=jar)
        self.assertEqual(verdict, "PASS", report)

    def test_italic_brackets_observe_check(self):
        items = preflight.check_italic_brackets([
            ("p0001", "[[page 1]]\n\nHe spoke (<i>aside</i>) and then <i>(loudly)</i> left."),
        ])
        self.assertEqual(len(items), 1)
        self.assertIn("<i>(loudly)</i>", items[0])

    def test_year_range_check(self):
        bad_late = dict(CFG, id="sample", year=1915)
        self.assertTrue(any("1700–1913" in x for x in preflight.check_meta(bad_late, SAMPLE)))
        bad_early = dict(CFG, id="sample", year=1688)
        self.assertTrue(any("1700–1913" in x for x in preflight.check_meta(bad_early, SAMPLE)))
        good_18c = dict(CFG, id="sample", year=1749)
        self.assertEqual(preflight.check_meta(good_18c, SAMPLE), [])

    def test_quote_balance_flags_unclosed_single_quote_without_continuation(self):
        book = {
            "divisions": [{
                "reading": True,
                "kind": "chapter",
                "blocks": [
                    {"type": "paragraph", "leaf": "p0010", "text": "“First paragraph of a two-paragraph speech."},
                    {"type": "paragraph", "leaf": "p0010", "text": "“Second paragraph closes cleanly.”"},
                    {"type": "paragraph", "leaf": "p0011", "text": "“Spoken line missing its closing mark before narration."},
                    {"type": "paragraph", "leaf": "p0012", "text": "He walked out into the lane without another word."},
                    {"type": "paragraph", "leaf": "p0013", "text": "“Listen to the bill:"},
                    {"type": "quote", "leaf": "p0013", "blocks": [{"type": "paragraph", "leaf": "p0013", "text": "Part the Second."}]},
                ],
            }]
        }
        items = preflight.check_quote_balance(book)
        self.assertEqual(len(items), 1)
        self.assertIn("p0011", items[0])

    def test_lowercase_after_stop_observe_check(self):
        book = {
            "divisions": [{
                "reading": True,
                "kind": "chapter",
                "blocks": [
                    {"type": "paragraph", "leaf": "p0020", "text": "He laughed at her. cut her short at the door."},
                    {"type": "paragraph", "leaf": "p0021", "text": "Mr. Smith paid five per cent. to Henry IV. and left."},
                    {"type": "paragraph", "leaf": "p0022", "text": "The nature of the <corr was=\"malady.\">malady,</corr> and hurried home."},
                ],
            }, {
                "reading": False,
                "kind": "advertisements",
                "blocks": [
                    {"type": "paragraph", "leaf": "p0099", "text": "Illustrated edition, sm. post 8vo. cloth."},
                ],
            }]
        }
        items = preflight.check_lowercase_after_stop(book)
        self.assertEqual(len(items), 1)
        self.assertIn("p0020", items[0])
        self.assertIn("her. cut", items[0])

    def test_ocr_fallback_apply_warns_on_skipped_patch(self):
        with tempfile.TemporaryDirectory() as tmp:
            fb = os.path.join(tmp, "_fallback")
            os.makedirs(fb)
            open(os.path.join(fb, "p0001.raw.txt"), "w", encoding="utf-8").write("[[page 1]]\n\nHello world.\n")
            open(os.path.join(fb, "p0001.corr"), "w", encoding="utf-8").write(
                '{"find": "nonexistent phrase", "replace": "replacement"}\n'
            )
            res = subprocess.run([sys.executable, os.path.join(REPO, "tools", "ocr_fallback.py"), "apply", "--draft", tmp],
                                 check=True, capture_output=True, text=True)
            self.assertIn("WARNING", res.stdout + res.stderr)
            self.assertIn("p0001", res.stdout + res.stderr)


class SiteAndReleases(unittest.TestCase):
    def test_site_build_and_lists(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, os.path.join(REPO, "tools", "build_site.py"), "--out", tmp, "--bookdir", SAMPLE, "--only", "sample"],
                           check=True, capture_output=True, text=True)
            idx = open(os.path.join(tmp, "index.html"), encoding="utf-8").read()
            self.assertIn("Forgotten Novels", idx)
            self.assertNotIn("Travel Books", idx)
            self.assertNotIn("japan-as-they-saw-it", idx)
            books_html = open(os.path.join(tmp, "books.html"), encoding="utf-8").read()
            self.assertIn("Wiltshire · 1850s", books_html)
            self.assertIn('href="dates.html"', books_html)
            dates_html = open(os.path.join(tmp, "dates.html"), encoding="utf-8").read()
            self.assertIn("1860s", dates_html)
            bpage = open(os.path.join(tmp, "books", "sample", "index.html"), encoding="utf-8").read()
            self.assertIn("https://github.com/tkgally/19c-novels/releases/download/book-sample/sample-v1.epub", bpage)
            self.assertIn("Click<br/>to read", bpage)
            # Releases removal leaves site without .epub/.odt binaries
            removed = releases.remove(tmp)
            self.assertEqual(removed, 2)
            self.assertFalse(os.path.exists(os.path.join(tmp, "books", "sample", "sample.epub")))


class SubagentPipelineTools(unittest.TestCase):
    def test_ocr_batch_review_judge_and_audit_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            img_dir = os.path.join(tmp, "images")
            os.makedirs(img_dir)
            Image.new("L", (400, 600), 240).save(os.path.join(img_dir, "p0001.jpg"))
            draft_dir = os.path.join(tmp, "draft")
            verify_dir = os.path.join(tmp, "verify")
            judge_dir = os.path.join(tmp, "judge")
            audit_dir = os.path.join(tmp, "audit")

            subprocess.run([sys.executable, os.path.join(REPO, "tools", "ocr_batch.py"), "prepare-draft",
                            "--images", img_dir, "--prompt", os.path.join(REPO, "prompts", "transcribe.md"), "--out", draft_dir],
                           check=True, capture_output=True)
            self.assertTrue(os.path.exists(os.path.join(draft_dir, "batches", "batch-01.md")))

            long_para = (
                "[[page 1]]\n\n# Chapter I.\n\n"
                "It was on a grey morning to-day when Arthur shewed his connexion with the old squire, and walked "
                "quietly through the village street towards the grey church tower where these bells had rung for ever "
                "so many winters, and every one in the parish knew that those fields belonged to the manor house, "
                "though neither steward nor tenant spoke of the matter; for the family had kept their counsel through "
                "good fortune and bad, and the neighbours respected their silence in all seasons of the year, waiting "
                "until the young heir himself should return from London to claim his own inheritance at last.\n"
            )
            open(os.path.join(draft_dir, "p0001.txt"), "w", encoding="utf-8").write(long_para)
            subprocess.run([sys.executable, os.path.join(REPO, "tools", "ocr_batch.py"), "check-draft",
                            "--images", img_dir, "--out", draft_dir], check=True, capture_output=True)

            subprocess.run([sys.executable, os.path.join(REPO, "tools", "ocr_batch.py"), "prepare-verify",
                            "--images", img_dir, "--draft", draft_dir, "--prompt", os.path.join(REPO, "prompts", "verify.md"), "--out", verify_dir],
                           check=True, capture_output=True)
            open(os.path.join(verify_dir, "p0001.corr"), "w", encoding="utf-8").write(
                '{"find": "quietly through", "replace": "slowly through"}\n'
            )
            subprocess.run([sys.executable, os.path.join(REPO, "tools", "ocr_batch.py"), "apply-verify",
                            "--draft", draft_dir, "--out", verify_dir], check=True, capture_output=True)

            spots_p = os.path.join(tmp, "spots.json")
            subprocess.run([sys.executable, os.path.join(REPO, "tools", "review.py"), draft_dir, verify_dir, "--out", spots_p],
                           check=True, capture_output=True)
            spots = json.load(open(spots_p, encoding="utf-8"))
            self.assertEqual(len(spots["p0001"]), 1)

            # Blind judge prepare + apply
            subprocess.run([sys.executable, os.path.join(REPO, "tools", "judge.py"),
                            "--spots", spots_p, "--verified", verify_dir, "--images", img_dir, "--out", judge_dir, "--prepare"],
                           check=True, capture_output=True)
            self.assertTrue(os.path.exists(os.path.join(judge_dir, "tasks", "p0001.md")))
            self.assertIn("NEVER call `run_command`", open(os.path.join(judge_dir, "tasks", "INSTRUCTIONS.md"), encoding="utf-8").read())
            pick_draft = "A" if judge.labels("p0001", 1) else "B"
            open(os.path.join(judge_dir, "raw", "p0001.txt"), "w", encoding="utf-8").write(
                json.dumps({"n": 1, "is": pick_draft, "print": "quietly through", "sure": "high"}) + "\n"
            )
            subprocess.run([sys.executable, os.path.join(REPO, "tools", "judge.py"),
                            "--spots", spots_p, "--verified", verify_dir, "--images", img_dir, "--out", judge_dir, "--apply"],
                           check=True, capture_output=True)
            self.assertIn("quietly through", open(os.path.join(judge_dir, "p0001.txt"), encoding="utf-8").read())

    def test_quality_audit_diff_scoring_and_about_rendering(self):
        # 1. Diff handles [[corr]], italics, hyphenation, and dropped words cleanly
        pub = (
            "[[page 10]]\n\n"
            "He walked [[corr slowely|slowly]] through the <i>dark</i> wood to-day and saw a house.\n\n"
            "Second paragraph here.\n"
        )
        # Re-transcription agrees on printed 'slowely' (no false diff), catches missed italic + dropped word + hyphen
        ret = (
            "[[page 10]]\n\n"
            "He walked slowely through the dark wood today and saw a fine house.\n\n"
            "Second paragraph here.\n"
        )
        spots = quality_audit.diff_page(pub, ret)
        self.assertEqual(len(spots), 3)
        cats = [s["suggested_category"] for s in spots]
        self.assertIn("italics-or-sc", cats)
        self.assertIn("hyphenation", cats)
        self.assertIn("dropped-word", cats)

        # Equivalent <sc> and </verse> [[right]] encodings produce zero diffs
        eq_a = "[[page 5]]\n\n<verse>\nA line of verse.\n</verse>\n\n[[right]] B<sc>yron.</sc>\n"
        eq_b = "[[page 5]]\n\n<verse>\nA line of verse.\n</verse>\n[[right]] <sc>Byron</sc>.\n"
        self.assertEqual(quality_audit.diff_page(eq_a, eq_b), [])

        # 2. Poisson + cluster bootstrap CI sanity
        lo0, hi0 = quality_audit.poisson_ci(0, 10000)
        self.assertEqual(lo0, 0.0)
        self.assertAlmostEqual(hi0, 0.369, places=2)
        lo, hi, pci, bci = quality_audit.headline_ci(10, 10000, [(5, 5000), (5, 5000)], seed="test")
        self.assertLess(lo, 1.0)
        self.assertGreater(hi, 1.0)

        # 3. Full sample -> prepare -> diff -> prepare-adjudicate -> score -> record roundtrip on synthetic mini-repo
        with tempfile.TemporaryDirectory() as tmp:
            fake_repo = os.path.join(tmp, "repo")
            out_dir = os.path.join(tmp, "audit_run")
            os.makedirs(os.path.join(fake_repo, "data"))
            pub_times = {}
            for idx, (slug, yr, fb) in enumerate([
                ("early-old", 1790, False),
                ("direct-old", 1850, False),
                ("fb-old", 1880, True),
                ("early-new", 1810, False),
                ("direct-new", 1860, False),
                ("fb-new", 1900, True),
            ], 1):
                bdir = os.path.join(fake_repo, "books", slug)
                os.makedirs(os.path.join(bdir, "pages"))
                pub_times[slug] = f"2026-11-{20 + idx:02d}T00:00:00Z"
                cfg = dict(CFG, id=slug, year=yr, notes_on_text=["10 pages via Tesseract OCR fallback."] if fb else [])
                json.dump(cfg, open(os.path.join(bdir, "book.json"), "w", encoding="utf-8"))
                json.dump({"parts": [{"name": "pages-001.zip", "bytes": 100000, "files": ["p0001.jpg", "p0002.jpg"], "drive_id": "fake"}]},
                          open(os.path.join(bdir, "source.json"), "w", encoding="utf-8"))
                for p in (1, 2):
                    body = " ".join(f"word{p}_{j}" for j in range(40))
                    open(os.path.join(bdir, "pages", f"p{p:04d}.txt"), "w", encoding="utf-8").write(
                        f"[[page {p}]]\n\n# Chapter {p}.\n\n{body}.\n"
                    )
            json.dump(pub_times, open(os.path.join(fake_repo, "data", "published.json"), "w", encoding="utf-8"))

            subprocess.run([
                sys.executable, os.path.join(REPO, "tools", "quality_audit.py"), "sample",
                "--repo", fake_repo, "--out", out_dir, "--id", "audit-test", "--seed", "s1",
                "--date", "2026-12-06", "--books-per-stratum", "1", "--pages-per-book", "2",
                "--flash-pages-per-book", "1", "--min-words", "20", "--exclude-audits", "",
            ], check=True, capture_output=True)
            manifest = json.load(open(os.path.join(out_dir, "_secret", "manifest.json"), encoding="utf-8"))
            self.assertEqual(len(manifest["books"]), 6)
            self.assertEqual(len(manifest["sample"]), 12)
            self.assertEqual(sum(1 for x in manifest["sample"] if "flash" in x["models"]), 6)

            # Populate anonymized images & blind re-transcriptions (introduce 1 published error caught by flash only, 1 by pro)
            bimg = os.path.join(out_dir, "blind", "images")
            os.makedirs(bimg)
            os.makedirs(os.path.join(out_dir, "retrans_pro"))
            os.makedirs(os.path.join(out_dir, "retrans_flash"))
            first_paired = next(x for x in manifest["sample"] if "flash" in x["models"])
            for item in manifest["sample"]:
                Image.new("L", (200, 300), 240).save(os.path.join(bimg, item["aid"] + ".jpg"))
                pub_txt = open(os.path.join(fake_repo, "books", item["slug"], "pages", item["page"] + ".txt"), encoding="utf-8").read()
                open(os.path.join(out_dir, "retrans_pro", item["aid"] + ".txt"), "w", encoding="utf-8").write(pub_txt)
                if "flash" in item["models"]:
                    ftxt = pub_txt.replace("word1_5", "actualword") if item["aid"] == first_paired["aid"] else pub_txt
                    open(os.path.join(out_dir, "retrans_flash", item["aid"] + ".txt"), "w", encoding="utf-8").write(ftxt)

            subprocess.run([sys.executable, os.path.join(REPO, "tools", "quality_audit.py"), "diff",
                            "--repo", fake_repo, "--out", out_dir, "--models", "pro,flash"], check=True, capture_output=True)
            subprocess.run([sys.executable, os.path.join(REPO, "tools", "quality_audit.py"), "prepare-adjudicate",
                            "--out", out_dir, "--no-crops"], check=True, capture_output=True)
            key = json.load(open(os.path.join(out_dir, "_secret", "adjudicate_key.json"), encoding="utf-8"))
            sid = next(iter(key))
            flash_lab = next(lab for lab, who in key[sid]["sources"].items() if "flash" in who)
            open(os.path.join(out_dir, "adjudicate", "raw", "batch-01.jsonl"), "w", encoding="utf-8").write(
                json.dumps({"spot_id": sid, "verdict": flash_lab, "print": "actualword", "category": "wrong-word", "sure": "high", "note": "scan"}) + "\n"
            )
            subprocess.run([sys.executable, os.path.join(REPO, "tools", "quality_audit.py"), "score", "--out", out_dir],
                           check=True, capture_output=True)
            res = json.load(open(os.path.join(out_dir, "audit_result.json"), encoding="utf-8"))
            self.assertEqual(res["summary"]["published_errors"], 1)
            self.assertEqual(res["model_comparison"]["pub_err_flash_only"], 1)

            # 4. Record and verify About-page HTML rendering
            audits_f = os.path.join(tmp, "audits.json")
            subprocess.run([sys.executable, os.path.join(REPO, "tools", "quality_audit.py"), "record",
                            "--result", os.path.join(out_dir, "audit_result.json"), "--audits-file", audits_f],
                           check=True, capture_output=True)
            html_snip = build_site.audit_summary_html(build_site.load_audits(audits_f))
            self.assertIn("1 confirmed transcription error", html_snip)
            self.assertIn("wrong words (1)", html_snip)
            self.assertIn("2026-12-06", html_snip)


class PrepAndDriveCache(unittest.TestCase):
    def test_prep_pages_offset_and_drive_pack(self):
        with tempfile.TemporaryDirectory() as tmp:
            src1, src2, pages_out, parts_out = (os.path.join(tmp, x) for x in ("v1", "v2", "pages", "parts"))
            os.makedirs(src1); os.makedirs(src2)
            for sdir, arcname in ((src1, "book01_jp2.zip"), (src2, "book02_jp2.zip")):
                buf = io.BytesIO()
                Image.new("RGB", (200, 300), (220, 220, 220)).save(buf, "JPEG")
                with zipfile.ZipFile(os.path.join(sdir, arcname), "w") as zf:
                    zf.writestr("leaf_0001.jpg", buf.getvalue())
            subprocess.run([sys.executable, os.path.join(REPO, "tools", "prep_pages.py"), src1, pages_out, "--workers", "1"],
                           check=True, capture_output=True)
            subprocess.run([sys.executable, os.path.join(REPO, "tools", "prep_pages.py"), src2, pages_out, "--offset", "1000", "--workers", "1"],
                           check=True, capture_output=True)
            self.assertTrue(os.path.exists(os.path.join(pages_out, "p0001.jpg")))
            self.assertTrue(os.path.exists(os.path.join(pages_out, "p1001.jpg")))
            source_json = os.path.join(tmp, "source.json")
            drive_cache.pack(pages_out, parts_out, source_json)
            src_data = json.load(open(source_json, encoding="utf-8"))
            self.assertEqual(len(src_data["parts"]), 1)
            self.assertIn("p1001.jpg", src_data["parts"][0]["files"])

    def test_extract_id_ignores_long_hyphenated_slug(self):
        slug = "browns-and-the-smiths-davies"
        banner_out = f'Created folder "{slug}"\n[{{"id": "1IZzd2wsmJwRPMe2aMuGKuCwGL9XxYO-C", "name": "{slug}"}}]\n'
        self.assertEqual(drive_cache._extract_id(banner_out, exclude=(slug,)), "1IZzd2wsmJwRPMe2aMuGKuCwGL9XxYO-C")
        plain_out = f'Created folder {slug} (id: 1IZzd2wsmJwRPMe2aMuGKuCwGL9XxYO-C)'
        self.assertEqual(drive_cache._extract_id(plain_out, exclude=(slug,)), "1IZzd2wsmJwRPMe2aMuGKuCwGL9XxYO-C")

    def test_italic_brackets_ignores_corr_markup(self):
        pages = [
            ("p0010", "[[page 10]]\n\nHe said <i>[[corr bonjour|bonjour]]</i> and <i>(aside)</i>.\n"),
        ]
        hits = preflight.check_italic_brackets(pages)
        self.assertEqual(len(hits), 1)
        self.assertIn("(aside)", hits[0])

    def test_catchwords_check_flags_repeats_and_ignores_dialogue_echo(self):
        pages = [
            ("p0010", "[[page 10]]\n\nShe resolved to prevent\n"),
            ("p0011", "[[page 11]]\n\n[[cont]]prevent it, if possible. “Where is he going?”\n"),
            ("p0012", "[[page 12]]\n\n“Going! I know not.” And their Ma-\n"),
            ("p0013", "[[page 13]]\n\n[[cont]]Majesties arrived.\n"),
        ]
        hits = preflight.check_catchwords(pages)
        self.assertEqual(len(hits), 2)
        self.assertTrue(any("p0010→p0011" in h for h in hits))
        self.assertTrue(any("p0012→p0013" in h for h in hits))

    def test_upload_creates_subfolder_when_root_id_in_source(self):
        from unittest import mock
        with tempfile.TemporaryDirectory() as tmp:
            slug = "sample-novel-author"
            bdir = os.path.join(tmp, slug)
            parts = os.path.join(tmp, "parts")
            os.makedirs(bdir); os.makedirs(parts)
            zpath = os.path.join(parts, "pages-001.zip")
            open(zpath, "wb").write(b"PK\x05\x06" + b"\x00" * 18)
            src_path = os.path.join(bdir, "source.json")
            json.dump({
                "ia_identifier": "sample01",
                "drive_folder_id": drive_cache.ROOT_FOLDER_ID,
                "parts": [{"name": "pages-001.zip", "sha256": "abc", "bytes": 22, "files": ["p0001.jpg"]}],
            }, open(src_path, "w", encoding="utf-8"))
            calls = []
            def fake_run(cmd, **kw):
                calls.append(cmd)
                r = mock.Mock(returncode=0)
                if cmd[:3] == ["gdrive", "readonly", "ls"]:
                    r.stdout = "[]"
                elif cmd[:3] == ["gdrive", "mutate", "mkdir"]:
                    r.stdout = '{"id": "1SubFolderId123456789012345"}'
                elif cmd[:3] == ["gdrive", "mutate", "upload"]:
                    r.stdout = '{"id": "1UploadedFileId123456789012"}'
                return r
            with mock.patch("shutil.which", return_value="/opt/antigravity/bin/gdrive"), \
                 mock.patch("subprocess.run", side_effect=fake_run):
                drive_cache.upload(src_path, parts, slug=slug)
            updated = json.load(open(src_path, encoding="utf-8"))
            self.assertEqual(updated["drive_folder_id"], "1SubFolderId123456789012345")
            self.assertEqual(updated["parts"][0]["drive_id"], "1UploadedFileId123456789012")
            upload_call = next(c for c in calls if c[:3] == ["gdrive", "mutate", "upload"])
            self.assertIn("1SubFolderId123456789012345", upload_call)


class RepoLedgerAndPublishedBooks(unittest.TestCase):
    def test_ledger_consistency(self):
        q, b = ledger.load(REPO)
        self.assertEqual(ledger.check(q, b, REPO), [])
        self.assertEqual(len(b.get("books", [])), 50)

    def test_all_published_books_compile_cleanly(self):
        bdir = os.path.join(REPO, "books")
        if not os.path.isdir(bdir):
            return
        for slug in sorted(os.listdir(bdir)):
            full = os.path.join(bdir, slug)
            if not os.path.exists(os.path.join(full, "book.json")):
                continue
            src_path = os.path.join(full, "source.json")
            if os.path.exists(src_path):
                src = json.load(open(src_path, encoding="utf-8"))
                self.assertNotEqual(
                    src.get("drive_folder_id"), drive_cache.ROOT_FOLDER_ID,
                    f"{slug}/source.json points to root Drive folder instead of per-book subfolder",
                )
            _, warnings = compile_book.compile_book(full)
            blockers = [w for w in warnings if not w.startswith("hyphen join")]
            self.assertEqual(blockers, [], f"{slug} has compile warnings: {blockers}")
            for img in os.listdir(os.path.join(full, "images")) if os.path.isdir(os.path.join(full, "images")) else []:
                if img.lower().endswith((".jpg", ".jpeg", ".png")):
                    im = Image.open(os.path.join(full, "images", img))
                    self.assertLessEqual(max(im.size), 1000, f"{slug}/images/{img} exceeds 1000 px: {im.size}")

    def test_italic_brackets_enforced(self):
        self.assertEqual(preflight.CHECKS["italic-brackets"][0], "enforce")
        self.assertEqual(preflight.check_italic_brackets([("p0001", "[[page 1]]\n\n(<i>aside</i>) and <i>[[corr foo|bar]]</i>.\n")]), [])
        bad = preflight.check_italic_brackets([("p0002", "[[page 2]]\n\n<i>(aside)</i>.\n")])
        self.assertEqual(len(bad), 1)
        self.assertIn("p0002", bad[0])

    def test_lowercase_after_stop_exempts_sterling_pounds(self):
        fake_book = {
            "divisions": [{
                "kind": "chapter",
                "reading": True,
                "blocks": [{
                    "type": "paragraph",
                    "leaf": "p0010",
                    "text": "She had 20,000l. into the bargain and 300l. yearly, while he was penurious. my father said so.",
                }],
            }]
        }
        hits = preflight.check_lowercase_after_stop(fake_book)
        self.assertEqual(len(hits), 1)
        self.assertIn("penurious. my", hits[0])

    def test_chapter_levels_flags_subordinate_chapter_heading(self):
        pages = [
            ("p0001", "[[page 1]]\n\n# Chap. I.\n\nFirst chapter.\n"),
            ("p0002", "[[page 2]]\n\n# Chap. II.\n\nSecond chapter.\n"),
            ("p0003", "[[page 3]]\n\n## Chap. III.\n\nBuried chapter.\n"),
            ("p0004", "[[page 4]]\n\n## A Section Heading\n\nOrdinary subheading.\n"),
        ]
        hits = preflight.check_chapter_levels(pages)
        self.assertEqual(len(hits), 1)
        self.assertIn("p0003", hits[0])
        self.assertIn("## Chap. III.", hits[0])

    def test_prep_pages_accepts_archive_file_path(self):
        import prep_pages
        with tempfile.TemporaryDirectory() as td:
            zpath = os.path.join(td, "sample_jp2.zip")
            with zipfile.ZipFile(zpath, "w") as zf:
                zf.writestr("sample_jp2/sample_0000.jp2", b"fake")
            self.assertEqual(prep_pages.archive(zpath), zpath)
            self.assertEqual(prep_pages.archive(td), zpath)
            info, hidden = prep_pages.scandata(zpath)
            self.assertEqual((info, hidden), ({}, []))

    def test_chapter_levels_is_enforced(self):
        self.assertEqual(preflight.CHECKS["chapter-levels"][0], "enforce")

    def test_worddiff_catches_dropped_line(self):
        import worddiff
        with tempfile.TemporaryDirectory() as td:
            with open(os.path.join(td, "p0001.txt"), "w") as f:
                f.write("[[page 1]]\n\nThe coach rattled over the [[corr cobles|cobbles]] in the rain.\n")
            with open(os.path.join(td, "p0002.txt"), "w") as f:
                f.write("[[page 2]]\n\nMorning broke clear over the distant hills.\n")
            djvu = (
                "The coach rattled over the cobbles in the rain. "
                "A forgotten sentence at the foot of the page was dropped here. "
                "Morning broke clear over the distant hills."
            )
            pw = worddiff.extract_page_words(td)
            _, _, hits = worddiff.find_dropped_runs(djvu, pw, min_net=5)
            self.assertEqual(len(hits), 1)
            self.assertIn("forgotten sentence", hits[0][3])

    def test_norm_page_inserts_blank_line_after_page_marker(self):
        import normalize
        self.assertEqual(
            normalize.norm_page("[[page 42]]\nFirst paragraph.\n"),
            "[[page 42]]\n\nFirst paragraph.\n",
        )
        self.assertEqual(
            normalize.norm_page("[[page ?]]\n[[blank]]\n"),
            "[[page ?]]\n\n[[blank]]\n",
        )
        self.assertEqual(
            normalize.norm_page("[[page 42]]\n\nAlready spaced.\n"),
            "[[page 42]]\n\nAlready spaced.\n",
        )

    def test_title_page_is_enforced(self):
        self.assertEqual(preflight.CHECKS["title-page"][0], "enforce")

    def test_contents_reading_flags_leaked_contents(self):
        fake_book = {
            "divisions": [
                {"id": "d01", "kind": "titlepage", "reading": True, "title": "Title Page", "first_leaf": "p0005"},
                {"id": "d02", "kind": "contents", "reading": False, "title": "Contents", "first_leaf": "p0009"},
                {"id": "d03", "kind": "chapter", "reading": True, "title": "Contents", "first_leaf": "p0010"},
                {"id": "d04", "kind": "chapter", "reading": True, "title": "Chapter I", "first_leaf": "p0011"},
            ]
        }
        hits = preflight.check_contents_reading(fake_book)
        self.assertEqual(len(hits), 1)
        self.assertIn("p0010", hits[0])

    def test_contents_reading_is_enforced(self):
        self.assertEqual(preflight.CHECKS["contents-reading"][0], "enforce")

    def test_draft_stubs_treated_as_missing(self):
        import ocr_batch, ocr_fallback
        with tempfile.TemporaryDirectory() as td:
            p_empty = os.path.join(td, "p0001.txt")
            p_ws = os.path.join(td, "p0002.txt")
            p_hdr = os.path.join(td, "p0003.txt")
            p_ok = os.path.join(td, "p0004.txt")
            p_blank = os.path.join(td, "p0005.txt")
            open(p_empty, "w").close()
            open(p_ws, "w").write("   \n\n")
            open(p_hdr, "w").write("[[page 3]]\n")
            open(p_ok, "w").write("[[page 4]]\n\nSome text.\n")
            open(p_blank, "w").write("[[page ?]]\n\n[[blank]]\n")
            self.assertFalse(ocr_batch.is_complete_draft(p_empty))
            self.assertFalse(ocr_batch.is_complete_draft(p_ws))
            self.assertFalse(ocr_batch.is_complete_draft(p_hdr))
            self.assertTrue(ocr_batch.is_complete_draft(p_ok))
            self.assertTrue(ocr_batch.is_complete_draft(p_blank))
            with open(os.path.join(td, "log.jsonl"), "w") as lf:
                for st in ("p0001", "p0002", "p0003", "p0004"):
                    lf.write(json.dumps({"page": st, "error": "recitation"}) + "\n")
            self.assertEqual(ocr_fallback.refused_pages(td), ["p0001", "p0002", "p0003"])

    def test_drop_head_title_check(self):
        pages = [
            ("p0009", "[[page ?]]\n\n[[center]] ONSLOW,\n\n[[center]] A TALE OF THE SOUTH.\n\n# Introductory Chapter.\n\nText.\n"),
            ("p0010", "[[page 6]]\n\nEnding of prior chapter.\n\n[[center]] * * *\n\n# Chapter II.\n\nText.\n"),
            ("p0011", "[[page 7]]\n\n# Chapter III.\n\nText.\n"),
        ]
        hits = preflight.check_drop_head_title(pages)
        self.assertEqual(len(hits), 1)
        self.assertIn("p0009", hits[0])
        self.assertIn("ONSLOW,", hits[0])
        self.assertEqual(preflight.CHECKS["drop-head-title"][0], "observe")

    def test_hidden_front_reading_check(self):
        book = {
            "divisions": [
                {"id": "d001", "first_leaf": "p0005", "kind": "front", "reading": False, "title": "Half-Title"},
                {"id": "d002", "first_leaf": "p0007", "kind": "titlepage", "reading": True, "title": "Title Page"},
                {"id": "d003", "first_leaf": "p0009", "kind": "front", "reading": False, "title": "Dedication"},
                {"id": "d004", "first_leaf": "p0011", "kind": "dedication", "reading": True, "title": "Dedication"},
                {"id": "d005", "first_leaf": "p0013", "kind": "front", "reading": True, "title": "Epigraph"},
            ]
        }
        hits = preflight.check_hidden_front_reading(book)
        self.assertEqual(len(hits), 1)
        self.assertIn("p0009", hits[0])
        self.assertIn("Dedication", hits[0])
        self.assertEqual(preflight.CHECKS["hidden-front-reading"][0], "enforce")

    def test_review_lists_inline_markup_changes(self):
        self.assertTrue(review.inline_markup_changed("Lady <i>Monro</i>’s", "Lady <i>Monro’s</i>"))
        self.assertTrue(review.inline_markup_changed("the word", "the <i>word</i>"))
        self.assertFalse(review.inline_markup_changed("[[cont]]The word", "The word"))
        with tempfile.TemporaryDirectory() as td:
            d, v = os.path.join(td, "draft"), os.path.join(td, "verify")
            os.makedirs(d); os.makedirs(v)
            open(os.path.join(d, "p0001.txt"), "w").write("[[page 1]]\n\nLady <i>Monro</i>’s cloak.\n")
            open(os.path.join(v, "p0001.txt"), "w").write("[[page 1]]\n\nLady <i>Monro’s</i> cloak.\n")
            open(os.path.join(v, "p0001.corr"), "w").write(
                json.dumps({"find": "Lady <i>Monro</i>’s", "replace": "Lady <i>Monro’s</i>"}) + "\n"
            )
            res = subprocess.run(
                [sys.executable, os.path.join(REPO, "tools", "review.py"), d, v],
                capture_output=True, text=True, check=True,
            )
            self.assertIn("inline markup (<i>/<sc>/<b>) changed by the verifier, applied unjudged: check on the scan (1):", res.stdout)
            self.assertIn("p0001:", res.stdout)

    def test_blockquote_cont_aligned_first_line(self):
        book, warnings = comp([
            "[[page 1]]\n\n# Chapter I.\n\n<blockquote>\nFirst line of a quoted letter.\n</blockquote>\n",
            "[[page 2]]\n\n<blockquote>\n[[cont]][[center]] Postscript.\n[[right]] Jane Doe.\n</blockquote>\n",
        ])
        self.assertEqual(warnings, [])
        q = [b for b in book["divisions"][0]["blocks"] if b["type"] == "quote"]
        self.assertEqual(len(q), 1)
        paras = q[0]["paragraphs"]
        self.assertEqual(len(paras), 3)
        self.assertEqual(paras[1].get("align"), "center")
        self.assertEqual(paras[2].get("align"), "right")
        self.assertEqual(paras[1]["text"], '<pb n="2" leaf="p0002"/>Postscript.')
        self.assertEqual(paras[2]["text"], "Jane Doe.")

    def test_rare_forms_long_s_and_li_h(self):
        corpus = collections.Counter({"might": 80, "passion": 60, "defined": 50, "house": 100})
        pages = [("p0001", "[[page 1]]\n\nHe miglit feel pasfion when desined at the house.\n")]
        hits = preflight.check_rare_forms(pages, corpus)
        joined = "\n".join(hits)
        self.assertIn("“miglit” — “might”", joined)
        self.assertIn("“pasfion” — “passion”", joined)
        self.assertIn("“desined” — “defined”", joined)
        self.assertNotIn("house", joined)

    def test_extract_id_preserves_trailing_hyphen(self):
        slug = "tremaine-ward"
        plain_out = f"Created folder {slug} (id: 18QRe4GNoM4eKGw7b1RkJSuXd_GYt7AD-)\n"
        self.assertEqual(
            drive_cache._extract_id(plain_out, exclude=(slug,)),
            "18QRe4GNoM4eKGw7b1RkJSuXd_GYt7AD-",
        )

    def test_note_tail_ignores_fnref_at_line_start(self):
        pages = [
            ("p0174", "[[page 166]]\n\n[[fnref *]]The letter begins here.\n\nSecond paragraph.\n\n[[fn *]] A genuine footnote.\n"),
            ("p0175", "[[page 167]]\n\nBody text.\n\n[[fn *]] First footnote line.\n\nStray non-note tail line.\n"),
        ]
        hits = preflight.check_note_tail(pages)
        self.assertEqual(len(hits), 1)
        self.assertIn("p0175", hits[0])

    def test_lowercase_after_stop_exempts_bart(self):
        fake_book = {
            "divisions": [{
                "kind": "chapter",
                "reading": True,
                "blocks": [{
                    "type": "paragraph",
                    "leaf": "p0010",
                    "text": "Sir John Falstaff, Bart. called on the baroness. she answered at once.",
                }],
            }]
        }
        hits = preflight.check_lowercase_after_stop(fake_book)
        self.assertEqual(len(hits), 1)
        self.assertIn("baroness. she", hits[0])

    def test_extract_id_allows_three_or_more_hyphens(self):
        slug = "female-politician-anon"
        plain_out = f"---------------------------------\nCreated folder {slug} (id: 1vAKLPqq-UU-udfUCzdHn3HDq-rFnfGX8)\n"
        self.assertEqual(
            drive_cache._extract_id(plain_out, exclude=(slug,)),
            "1vAKLPqq-UU-udfUCzdHn3HDq-rFnfGX8",
        )
        slug_only = "Created folder browns-and-the-smiths-davies without id\n"
        self.assertIsNone(drive_cache._extract_id(slug_only))

    def test_quality_audit_canonicalizes_heading_subtitle_blank_line(self):
        pub = "[[page 1]]\n\n# Chapter I.\n\n[[subtitle]] An Opening.\n\nFirst line.\n"
        ret = "[[page 1]]\n\n# Chapter I.\n[[subtitle]] An Opening.\n\nFirst line.\n"
        self.assertEqual(quality_audit.diff_page(pub, ret), [])


class DuplicateCheckAndRedirects(unittest.TestCase):
    def _write_book(self, root, slug, pages):
        bdir = os.path.join(root, slug)
        pdir = os.path.join(bdir, "pages")
        os.makedirs(pdir, exist_ok=True)
        json.dump({"id": slug, "version": 1, "title": slug}, open(os.path.join(bdir, "book.json"), "w", encoding="utf-8"))
        for i, txt in enumerate(pages, 1):
            open(os.path.join(pdir, f"p{i:04d}.txt"), "w", encoding="utf-8").write(txt)
        return bdir

    def test_normalization_ignores_case_punctuation_and_markup(self):
        markup = (
            "[[page 1]]\n# Chapter I.\n\n"
            "D<sc>ouglas</sc> walked over one [[corr mouniain|mountain]] and down "
            "<i>another</i>, crying: “Alas! what [[supplied a]] fan-\n"
            "[[page 2]]\n[[cont]]ciful journey!”\n"
        )
        plain = "Chapter I. douglas walked over one mountain and down another crying alas what a fan-\nciful journey"
        self.assertEqual(check_duplicate.words(markup), check_duplicate.words(plain))
        sh_a = check_duplicate.shingles(check_duplicate.words(markup))
        sh_b = check_duplicate.shingles(check_duplicate.words(plain))
        score, shared, denom = check_duplicate.overlap_score(sh_a, sh_b)
        self.assertEqual(score, 1.0)
        self.assertGreater(denom, 0)
        self.assertEqual(shared, denom)

    def test_shorter_text_denominator_and_threshold(self):
        base = [f"alpha{i}" for i in range(40)]
        extra = [f"beta{i}" for i in range(120)]
        # Shorter text (40 words -> 33 shingles) is fully embedded inside longer text (160 words -> 153 shingles)
        sh_short = check_duplicate.shingles(base)
        sh_long = check_duplicate.shingles(base + extra)
        score, shared, denom = check_duplicate.overlap_score(sh_short, sh_long)
        self.assertEqual(denom, len(sh_short))
        self.assertEqual(shared, len(sh_short))
        self.assertEqual(score, 1.0)

        # Distinct texts share 0%
        sh_other = check_duplicate.shingles(extra)
        score0, shared0, _ = check_duplicate.overlap_score(sh_short, sh_other)
        self.assertEqual(score0, 0.0)
        self.assertEqual(shared0, 0)

        # Below 10% passes; >= 10% triggers match
        with tempfile.TemporaryDirectory() as tmp:
            books = os.path.join(tmp, "books")
            os.makedirs(books)
            # 107 words -> 100 unique 8-word shingles
            ref_words = [f"refw{i}" for i in range(107)]
            self._write_book(books, "ref-book", [" ".join(ref_words)])
            # Share 9 shingles (16 shared words -> 9 8-word shingles) out of 100 = 9% (< 10%)
            cand_low = ref_words[:16] + [f"loww{i}" for i in range(91)]
            m_low, best_low, _ = check_duplicate.check_text(" ".join(cand_low), books_dir=books)
            self.assertEqual(m_low, [])
            self.assertAlmostEqual(best_low[0], 0.09, places=4)
            # Share 10 shingles (17 shared words -> 10 8-word shingles) out of 100 = 10% (>= 10%)
            cand_hit = ref_words[:17] + [f"hitw{i}" for i in range(90)]
            m_hit, _, _ = check_duplicate.check_text(" ".join(cand_hit), books_dir=books)
            self.assertEqual(len(m_hit), 1)
            self.assertAlmostEqual(m_hit[0][0], 0.10, places=4)

    def test_check_book_text_all_and_publish_guard(self):
        prose_a = (
            "Shipwrecked upon the rocky northern coast of Caithness, the young orphan "
            "Alfred Douglas found unexpected shelter inside the stone walls of Strathmay "
            "Castle, where the solitary Laird Macleod dwelled beside the restless sea."
        )
        prose_b = (
            "Far southward in the crowded counting houses of Bristol, a cautious merchant "
            "examined ledgers of colonial sugar shipments while autumn rain drummed "
            "steadily against the narrow leaded panes of his upper parlour window."
        )
        with tempfile.TemporaryDirectory() as tmp:
            books = os.path.join(tmp, "books")
            wip = os.path.join(tmp, "wip")
            os.makedirs(books)
            os.makedirs(wip)
            pub_a = self._write_book(books, "novel-a", [f"[[page 1]]\n\n{prose_a}\n"])
            self._write_book(books, "novel-b", [f"[[page 1]]\n\n{prose_b}\n"])

            # Republishing novel-a itself excludes its own slug -> 0 blockers
            self.assertEqual(publish.duplicate_blockers(pub_a, books_dir=books), [])

            # Reissue under a different slug with slightly varied punctuation/markup -> blocked
            reissue = self._write_book(wip, "novel-a-reissue", [
                "[[page 1]]\n\n" + prose_a.replace("Caithness,", "<i>Caithness</i>;") + "\n"
            ])
            blockers = publish.duplicate_blockers(reissue, books_dir=books)
            self.assertEqual(len(blockers), 1)
            self.assertIn("novel-a:", blockers[0])

            # publish.main() refuses to publish a duplicate in wip/
            old_repo, old_argv = publish.REPO, sys.argv
            try:
                publish.REPO = tmp
                sys.argv = ["publish.py", "novel-a-reissue"]
                with self.assertRaises(SystemExit) as cm:
                    publish.main()
                self.assertIn("matches an already-published novel", str(cm.exception))
                self.assertIn("novel-a", str(cm.exception))
            finally:
                publish.REPO, sys.argv = old_repo, old_argv

            # OCR text file check (CLI) catches duplicate with exit 1 and passes distinct text with exit 0
            ocr_dup = os.path.join(tmp, "dup_djvu.txt")
            with open(ocr_dup, "w", encoding="utf-8") as fh:
                fh.write(prose_a.upper())
            self.assertEqual(check_duplicate.main([ocr_dup, "--books-dir", books]), 1)

            ocr_new = os.path.join(tmp, "new_djvu.txt")
            with open(ocr_new, "w", encoding="utf-8") as fh:
                fh.write(
                    "Across the sunlit meadows of Devonshire, three cousins planned an ambitious "
                    "botanical excursion along the winding riverbanks before the harvest moon rose."
                )
            self.assertEqual(check_duplicate.main([ocr_new, "--books-dir", books]), 0)

            # --all passes on distinct books, fails once duplicate is added to books/
            self.assertEqual(check_duplicate.main(["--all", "--books-dir", books]), 0)
            self._write_book(books, "novel-a-copy", [f"[[page 1]]\n\n{prose_a}\n"])
            matches, _, n_books = check_duplicate.check_all_books(books_dir=books)
            self.assertEqual(n_books, 3)
            self.assertEqual(len(matches), 1)
            self.assertEqual({matches[0][1], matches[0][2]}, {"novel-a", "novel-a-copy"})
            self.assertEqual(check_duplicate.main(["--all", "--books-dir", books]), 1)

    def test_check_all_books_large_corpus_branch(self):
        with tempfile.TemporaryDirectory() as tmp:
            books = os.path.join(tmp, "books")
            os.makedirs(books)
            # 27 distinct books of 600 unique words each (>500 shingles, >25 books)
            for i in range(27):
                txt = " ".join(f"book{i}word{j}" for j in range(600))
                self._write_book(books, f"book-{i:02d}", [txt])
            matches, _, n_books = check_duplicate.check_all_books(books_dir=books)
            self.assertEqual(n_books, 27)
            self.assertEqual(matches, [])
            # Add a duplicate of book-05 under a different slug
            dup_txt = " ".join(f"book5word{j}" for j in range(600))
            self._write_book(books, "book-reissue", [dup_txt])
            matches, _, n_books = check_duplicate.check_all_books(books_dir=books)
            self.assertEqual(n_books, 28)
            self.assertEqual(len(matches), 1)
            self.assertEqual({matches[0][1], matches[0][2]}, {"book-05", "book-reissue"})
            self.assertAlmostEqual(matches[0][0], 1.0, places=4)

    def test_build_site_copies_redirects(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "site")
            r = subprocess.run(
                [sys.executable, os.path.join(REPO, "tools", "build_site.py"),
                 "--out", out, "--bookdir", SAMPLE, "--only", "sample-novel-author"],
                capture_output=True, text=True, check=True,
            )
            self.assertEqual(r.returncode, 0)
            dst = os.path.join(out, "_redirects")
            self.assertTrue(os.path.exists(dst))
            self.assertIn("/books/strathmay-scott", open(dst, encoding="utf-8").read())


if __name__ == "__main__":
    unittest.main()
