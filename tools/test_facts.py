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

PERF = """
<title>Crane performance: round 27L</title>
<main class="doc perf" id="main">
<header class="head">
<h1>Crane <span class="h1-rest">Performance</span></h1>
<p class="subtitle">Round 27L &middot; 2026-12-24 &middot; Linux &middot; shorter bars are better &middot; <a href="../">WPT results</a></p>
</header>
<section id="headline" class="leads" aria-label="Crane beside the other browsers">
<figure class="big"><figcaption><h2>Wall time</h2><p>to run 349 tests once</p></figcaption><ol class="bars"><li class="us" data-tip="Crane build 6a8bb02e80a|3,930.97 ms"><span class="who">Crane</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">3.93 s</span></span></li><li data-tip="Chrome 160.0.8195.19|8,003.34 ms"><span class="who">Chrome</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">8.00 s</span></span></li><li data-tip="Firefox 162.0|6,275.35 ms"><span class="who">Firefox</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">6.28 s</span></span></li><li data-tip="Ladybird 2026.50.0|16,298.21 ms"><span class="who">Ladybird</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">16.30 s</span></span></li><li data-tip="Lightpanda 1.1.0-nightly.13148+4874a55ff|13,853.17 ms"><span class="who">Lightpanda</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">13.85 s</span></span></li></ol></figure>
<figure class="big"><figcaption><h2>Memory used</h2><p>by a typical page, the middle one of 419</p></figcaption><ol class="bars"><li class="us" data-tip="Crane build 6a8bb02e80a|34,201,600 bytes"><span class="who">Crane</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">34.2 MB</span></span></li><li data-tip="Chrome 160.0.8195.19|417,525,760 bytes"><span class="who">Chrome</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">418 MB</span></span></li><li data-tip="Firefox 162.0|572,203,008 bytes"><span class="who">Firefox</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">572 MB</span></span></li><li data-tip="Ladybird 2026.50.0|227,536,896 bytes"><span class="who">Ladybird</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">228 MB</span></span></li><li data-tip="Lightpanda 1.1.0-nightly.13148+4874a55ff|115,175,424 bytes"><span class="who">Lightpanda</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">115 MB</span></span></li></ol></figure>
<figure class="big"><figcaption><h2>Instructions</h2><p>to run 354 tests once</p></figcaption><ol class="bars"><li class="us" data-tip="Crane build 6a8bb02e80a|87,592,737,361 instructions"><span class="who">Crane</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">87.6 billion</span></span></li><li data-tip="Chrome 160.0.8195.19|151,018,251,801 instructions"><span class="who">Chrome</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">151 billion</span></span></li><li data-tip="Firefox 162.0|127,531,520,533 instructions"><span class="who">Firefox</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">128 billion</span></span></li><li data-tip="Ladybird 2026.50.0|335,304,469,860 instructions"><span class="who">Ladybird</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">335 billion</span></span></li><li data-tip="Lightpanda 1.1.0-nightly.13148+4874a55ff|269,216,642,472 instructions"><span class="who">Lightpanda</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">269 billion</span></span></li></ol></figure>
<figure class="big"><figcaption><h2>CPU cycles</h2><p>to run 354 tests once</p></figcaption><ol class="bars"><li class="us" data-tip="Crane build 6a8bb02e80a|22,102,853,008 cycles"><span class="who">Crane</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">22.1 billion</span></span></li><li data-tip="Chrome 160.0.8195.19|49,407,585,680 cycles"><span class="who">Chrome</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">49.4 billion</span></span></li><li data-tip="Firefox 162.0|45,273,684,032 cycles"><span class="who">Firefox</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">45.3 billion</span></span></li><li data-tip="Ladybird 2026.50.0|104,639,746,278 cycles"><span class="who">Ladybird</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">105 billion</span></span></li><li data-tip="Lightpanda 1.1.0-nightly.13148+4874a55ff|73,928,955,748 cycles"><span class="who">Lightpanda</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">73.9 billion</span></span></li></ol></figure>
</section>
<section id="behind">
<div class="panel" data-m="t">
<h2>Where Crane is slower than Chrome</h2>
<p class="cap">73 of 359 tests. The eight widest gaps, each for one call.</p>
</div>
<div class="panel" data-m="m">
<h2>Where Crane uses more memory than Chrome</h2>
<p class="cap">2 of 419 tests.</p>
</div>
</section>
<section id="safari"><h2>Beside Safari, on a Mac</h2>
<p class="cap">Safari runs only on macOS, so it is measured on a Mac once a week: December 13, 2026, Safari 27.2 (22625.2.8.11.9) beside that day&rsquo;s Crane (<code>83955295f67</code>) on an Apple M4 Pro.</p>
<figure class="area"><figcaption><h3>Wall time</h3><p>101 tests</p></figcaption><ol class="bars"><li class="us" data-tip="Crane|3,113.73 ms"><span class="who">Crane</span><span class="track"><span class="bar" style="--v:0.4023"></span><span class="num">3.11 s</span></span></li><li data-tip="Safari|7,739.68 ms"><span class="who">Safari</span><span class="track"><span class="bar" style="--v:1.0000"></span><span class="num">7.74 s</span></span></li></ol></figure>
</section>
<section id="method"><h2>How it is measured</h2>
<ul class="facts">
<li>Each browser runs every test three times on one idle machine: AMD RYZEN AI MAX+ 395 w/ Radeon 8060S, 32 cores, Ubuntu 26.04.1 LTS (Linux 7.0.0-48-generic). A bar shows the middle run.</li>
<li>Lightpanda decodes no images and lays nothing out. Its short bars there are work that it leaves out.</li>
</ul>
</section>
</main>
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

    def test_performance(self):
        d = facts.parse_performance(PERF)
        self.assertEqual((d["round"], d["date"].isoformat()), ("27L", "2026-12-24"))
        self.assertEqual((d["cpu"], d["cores"], d["os"]), ("AMD RYZEN AI MAX+ 395", 32, "Ubuntu 26.04.1 LTS"))
        # Each browser: memory, time and instructions, as the page writes them; the time in ms, to compare.
        self.assertEqual(d["rows"], [
            ("Crane", "34.2 MB", "3.93 s", "87.6 billion", 3930.97),
            ("Chrome", "418 MB", "8.00 s", "151 billion", 8003.34),
            ("Firefox", "572 MB", "6.28 s", "128 billion", 6275.35),
            ("Ladybird", "228 MB", "16.30 s", "335 billion", 16298.21),
            ("Lightpanda", "115 MB", "13.85 s", "269 billion", 13853.17),
        ])
        self.assertEqual((d["timed"], d["pages"]), (349, 419))
        # Test by test, where Crane takes longer than Chrome; not the pages on which it uses more memory.
        self.assertEqual(d["slower"], (73, 359))
        self.assertTrue(d["safari"])

    def test_performance_reads_only_the_headline(self):
        # Safari's weekly figure has the same shape; it is not one of the round's browsers.
        d = facts.parse_performance(PERF)
        self.assertNotIn("Safari", [r[0] for r in d["rows"]])

    def test_performance_without_a_safari_section(self):
        d = facts.parse_performance(PERF.replace('id="safari"', 'id="other"'))
        self.assertFalse(d["safari"])

    def test_performance_missing_parts_raise(self):
        for old, new in [("Round 27L &middot; 2026-12-24", "Round 27L"),
                         ('<section id="headline"', '<section id="top"'),
                         ("on one idle machine: AMD", "on AMD"),
                         ("<h2>Memory used</h2>", "<h2>Memory</h2>"),
                         ("73 of 359 tests", "Some tests"),
                         ('<span class="num">8.00 s</span>', ""),
                         # A measure without one of the browsers is no comparison.
                         ('<span class="who">Firefox</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">572 MB', '<span class="who">Fire</span><span class="track"><span class="bar" style="--v:0.5"></span><span class="num">572 MB')]:
            with self.subTest(old=old), self.assertRaises(facts.FactError):
                facts.parse_performance(PERF.replace(old, new))


class Rendering(unittest.TestCase):

    def test_every_fact_carries_a_date(self):
        d = facts.parse_wpt(WPT)
        self.assertIn('<time datetime="2026-12-03">3 Dec 2026</time>', facts.render_wpt(d))

    def test_one_blocking_file_blocks(self):
        d = dict(facts.parse_wpt(WPT), blocking=1)
        self.assertIn("<b>1 file</b> blocks the gate", facts.render_wpt(d))
        d = dict(d, blocking=2)
        self.assertIn("<b>2 files</b> block the gate", facts.render_wpt(d))

    def test_perf_states_the_round_in_plain_figures(self):
        out = facts.render_perf(facts.parse_performance(PERF))
        self.assertIn('<p class="num">34.2 MB</p>', out)
        self.assertIn("of memory for a typical page", out)
        self.assertIn('<p class="num">3.93 s</p>', out)
        self.assertIn("to run 349 tests once", out)
        self.assertIn('<tr><th scope="row">Chrome</th><td>418 MB</td><td>8.00 s</td><td>151 bn</td></tr>', out)
        self.assertIn("Linux, AMD RYZEN AI MAX+ 395, 32 cores", out)
        self.assertIn('performance/#safari">', out)
        self.assertIn('Round 27L · <time datetime="2026-12-24">24 Dec 2026</time>', out)
        self.assertIn("Performance, round 27L", out)
        # The page of a round has no per cent, nor has what is copied from it.
        self.assertNotIn("%", out)

    def test_perf_says_where_crane_is_slower(self):
        out = facts.render_perf(facts.parse_performance(PERF))
        self.assertIn('<p class="slower"><span>Test by test, Crane is slower than Chrome in <a href="https://crane-casa.github.io/crane/performance/#behind">73 of 359</a>.</span></p>', out)

    def test_perf_without_safari_section_names_no_safari_link(self):
        out = facts.render_perf(facts.parse_performance(PERF.replace('id="safari"', 'id="other"')))
        self.assertNotIn("Safari", out)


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
