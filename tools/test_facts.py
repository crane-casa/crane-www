"""Tests for tools/facts.py:  python3 -m unittest tools/test_facts.py

The fixtures copy the shape of the published pages (crane-casa.github.io/crane/) and the GitHub API, cut down to the
parts facts.py reads.
"""
import json
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import facts  # noqa: E402

WPT = """
<p class="headline-figure"><span class="hl-pass">1,908,500</span><span class="hl-of"> / 1,916,620</span></p>
<dl class="headline-counts"><div><dt>Test files</dt><dd>15,126</dd></div><div><dt>Blocking files</dt><dd>0</dd></div></dl>
<p class="subtitle">Crane&rsquo;s conformance record, regenerated with every run; last updated 3 December 2026</p>
<dl class="head-meta"><div><dt>This version</dt><dd>Generation 242, recorded at Crane</dd></div></dl>
<p>Scope: the 15,126 files of the 0.1 worklist &ndash; 14,513 testharness files and 613 crashtests &ndash; in 72 suites.</p>
<p>the subtest total mostly measures <code>encoding/</code>, which holds 60% of all reported subtests</p>
<p>Not counted among them: <a href="#exempt-test-bug">17 files that would block are exempt until an upstream test bug is
fixed</a>. Nor are <a href="#exempt-needs-renderer">171 files that would block, exempt until a renderer answers
geometry</a>. Nor is <a href="#x">1 file that would block, exempt because only one browser ships the feature</a>.</p>
<table><tbody>
<tr data-n="242" data-at="2026-12-03T13:47:28" data-blocking="0"><td>242</td></tr>
<tr data-n="241" data-at="2026-11-30T10:00:00" data-blocking="0"><td>241</td></tr>
<tr data-n="240" data-at="2026-11-27T10:00:00" data-blocking="1"><td>240</td></tr>
<tr data-n="236" data-at="2026-11-22T10:00:00" data-blocking="0"><td>236</td></tr>
<tr data-n="235" data-at="2026-11-21T10:00:00" data-blocking="3"><td>235</td></tr>
</tbody></table>
"""

FRAMEWORKS = """
<p class="headline-figure">19,672<span class="hl-of"> / 19,692</span></p>
<p class="fig-ref">Chrome <b>19,792</b> / 19,804 passing, by each project&#39;s own runner.</p>
<div class="fr" id="r-angular"><div class="fr-name"><span class="fr-title">Angular</span></div></div>
<div class="fr" id="r-htmx"><div class="fr-name"><span class="fr-title">htmx</span></div></div>
<div class="fr" id="r-todomvc"><div class="fr-name"><span class="fr-title">TodoMVC</span></div></div>
<p>the project&#39;s own runner on 2026-11-21: bazel</p>
<p>the project&#39;s own runner on 2026-11-14: htmx</p>
<p>the project&#39;s own runner on 2026-11-23: jest</p>
"""


class Parsers(unittest.TestCase):
    def test_wpt(self):
        d = facts.parse_wpt(WPT)
        self.assertEqual((d["pass"], d["total"], d["files"], d["blocking"]), (1908500, 1916620, 15126, 0))
        self.assertEqual((d["generation"], d["date"].isoformat()), (242, "2026-12-03"))
        self.assertEqual((d["testharness"], d["crashtests"], d["suites"], d["encoding_share"]), (14513, 613, 72, 60))
        self.assertEqual((d["exempt"], d["renderer"]), (189, 171))
        # The count first reached 0 in 236, and has held since 241 (240 had one blocking file).
        self.assertEqual(d["first_zero"][0], 236)
        self.assertEqual(d["zero_since"][0], 241)

    def test_wpt_missing_figure_raises(self):
        with self.assertRaises(facts.FactError):
            facts.parse_wpt(WPT.replace("hl-pass", "hl-gone"))

    def test_wpt_history_must_agree_with_the_headline(self):
        with self.assertRaises(facts.FactError):
            facts.parse_wpt(WPT.replace('data-n="242" data-at="2026-12-03T13:47:28" data-blocking="0"',
                                        'data-n="242" data-at="2026-12-03T13:47:28" data-blocking="2"'))

    def test_frameworks(self):
        d = facts.parse_frameworks(FRAMEWORKS)
        self.assertEqual((d["pass"], d["total"], d["chrome_pass"], d["chrome_total"]), (19672, 19692, 19792, 19804))
        self.assertEqual((d["first"].isoformat(), d["last"].isoformat()), ("2026-11-14", "2026-11-23"))
        self.assertEqual(d["names"], ["Angular", "htmx"])

    def test_frameworks_without_dates_raises(self):
        with self.assertRaises(facts.FactError):
            facts.parse_frameworks(FRAMEWORKS.replace("runner on 2026", "runner in 2026"))


class Rendering(unittest.TestCase):

    def test_every_fact_carries_a_date(self):
        d = facts.parse_wpt(WPT)
        self.assertIn('<time datetime="2026-12-03">3 Dec 2026</time>', facts.render_wpt(d))

    def test_one_blocking_file_blocks(self):
        d = dict(facts.parse_wpt(WPT), blocking=1)
        self.assertIn("<b>1 file</b> blocks the gate", facts.render_wpt(d))
        d = dict(d, blocking=2)
        self.assertIn("<b>2 files</b> block the gate", facts.render_wpt(d))

    def test_frameworks_say_which_browsers_have_not_run_them(self):
        out = facts.render_frameworks(facts.parse_frameworks(FRAMEWORKS))
        self.assertIn('<div><dt>Chrome</dt><dd>19,792 / 19,804</dd></div>', out)
        self.assertIn("Firefox and Safari have not run them.", out)

    def test_no_figure_of_speed_or_memory_is_copied(self):
        # The performance page shows them, every browser beside the others; the site links to it (PRODUCT.md, "Speed and memory").
        self.assertEqual(set(facts.FACTS), {"wpt", "frameworks", "read"})


class Rewrite(unittest.TestCase):
    PAGE = "<p><!--fact:a-->old a<!--/fact:a--> and <!--fact:b-->old b<!--/fact:b--></p>"

    def test_rewrites_only_the_marked_region(self):
        out = facts.replace_region(self.PAGE, "a", "new a")
        self.assertEqual(out, "<p><!--fact:a-->new a<!--/fact:a--> and <!--fact:b-->old b<!--/fact:b--></p>")

    def test_names_found(self):
        self.assertEqual(facts.names_in(self.PAGE), ["a", "b"])

    def test_a_fact_in_two_places_on_one_page_is_an_error(self):
        with self.assertRaises(facts.FactError):
            facts.names_in(self.PAGE + "<!--fact:a-->x<!--/fact:a-->")

    def test_a_failed_fact_leaves_the_page_untouched(self):
        def broken():
            raise facts.FactError("results site unreachable")
        out, report = facts.apply(self.PAGE, {"a": broken, "b": lambda: "new b"})
        self.assertIn("<!--fact:a-->old a<!--/fact:a-->", out)
        self.assertIn("<!--fact:b-->new b<!--/fact:b-->", out)
        self.assertEqual(report["a"], "kept: results site unreachable")

    def test_an_unknown_fact_name_is_reported_and_kept(self):
        out, report = facts.apply(self.PAGE, {"b": lambda: "new b"})
        self.assertIn("old a", out)
        self.assertTrue(report["a"].startswith("kept"))


if __name__ == "__main__":
    unittest.main()
