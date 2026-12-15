"""Tests for tools/facts.py:  python3 -m unittest tools/test_facts.py

The fixtures copy the shape of the published pages (zig-whatwg.github.io/crane/) and the GitHub API, cut down to the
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
<title>Crane performance: round 19L</title>
<main class="doc perf" id="main">
<header class="head">
<h1>Crane <span class="h1-rest">Performance</span></h1>
<p class="subtitle">Round 19L, 2026-12-15: Crane beside Chrome, Firefox, Lightpanda and Ladybird on Linux, the same pages in every engine. Instructions are the first measure; wall time, steady memory and the peak are beside them. <a href="../">WPT results</a>.</p>
</header>
<p class="banner" id="method-change">Since round 14L (2026-12-10) the series is measured on Linux and read in instructions (method change: macOS wall time -&gt; Linux instructions). Rounds 0-14, the macOS wall-time series, are <a href="macos/">archived</a>; Safari, which runs on macOS only, has a weekly section of its own below.</p>
<section id="headline"><h2>Crane against each browser</h2>
<div class="table-wrap versus-wrap"><table class="listing versus"><thead><tr><th scope="col">Browser</th><th scope="col" class="n">Instructions</th><th scope="col" class="n">Wall time</th><th scope="col" class="n">Steady memory</th><th scope="col" class="n">Peak memory</th><th scope="col" class="n">Workloads</th></tr></thead><tbody>
<tr><th scope="row">Chrome 160.0.8195.19</th><td class="n" data-label="Instructions">165%</td><td class="n" data-label="Wall time">169%</td><td class="n" data-label="Steady memory">6%</td><td class="n" data-label="Peak memory">8%</td><td class="n" data-label="Workloads">109</td></tr>
<tr><th scope="row">Firefox 162.0</th><td class="n" data-label="Instructions">175%</td><td class="n" data-label="Wall time">213%</td><td class="n" data-label="Steady memory">4%</td><td class="n" data-label="Peak memory">6%</td><td class="n" data-label="Workloads">109</td></tr>
<tr><th scope="row">Lightpanda 1.1.0-nightly.13148+4874a55ff</th><td class="n" data-label="Instructions">618%</td><td class="n" data-label="Wall time">635%</td><td class="n" data-label="Steady memory">32%</td><td class="n" data-label="Peak memory">42%</td><td class="n" data-label="Workloads">100</td></tr>
<tr><th scope="row">Ladybird 2026.50.0</th><td class="n" data-label="Instructions">130%</td><td class="n" data-label="Wall time">122%</td><td class="n" data-label="Steady memory">14%</td><td class="n" data-label="Peak memory">18%</td><td class="n" data-label="Workloads">109</td></tr>
</tbody></table></div>
</section>
<section id="fairness"><h2>What each figure counts</h2>
<p class="host-line">Measured on AMD RYZEN AI MAX+ 395 w/ Radeon 8060S, 32 cores, Ubuntu 26.04.1 LTS (Linux 7.0.0-44-generic), 122 GB, every engine on the same host in alternating order.</p>
</section>
<section id="safari"><h2>Safari, weekly on a Mac</h2>
<p>2026-12-13: Safari 27.2 (22625.2.8.11.9) and Crane <code>83955295f67</code> on Apple M4 Pro, 14 cores, macOS 27.2.1 (26B131).</p>
<div class="table-wrap versus-wrap"><table class="listing versus"><thead><tr><th scope="col">Against</th><th scope="col" class="n">Wall time</th><th scope="col" class="n">Instructions</th><th scope="col" class="n">Steady memory</th><th scope="col" class="n">Peak memory</th><th scope="col" class="n">Workloads</th></tr></thead><tbody>
<tr><th scope="row">Safari 27.2 (22625.2.8.11.9)</th><td class="n" data-label="Wall time">168%</td><td class="n" data-label="Instructions">236%</td><td class="n" data-label="Steady memory">17%</td><td class="n" data-label="Peak memory">16%</td><td class="n" data-label="Workloads">101</td></tr>
</tbody></table></div>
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
        self.assertEqual((d["round"], d["date"].isoformat()), ("19L", "2026-12-15"))
        self.assertEqual((d["cpu"], d["cores"], d["os"]), ("AMD RYZEN AI MAX+ 395", 32, "Ubuntu 26.04.1 LTS"))
        # Name, version, instructions %, wall time %, steady memory %, peak memory %, workloads.
        self.assertEqual(d["rows"], [
            ("Chrome", "160.0.8195.19", 165, 169, 6, 8, 109),
            ("Firefox", "162.0", 175, 213, 4, 6, 109),
            ("Lightpanda", "1.1.0-nightly.13148+4874a55ff", 618, 635, 32, 42, 100),
            ("Ladybird", "2026.50.0", 130, 122, 14, 18, 109),
        ])
        self.assertEqual((d["instructions"], d["wall"], d["steady"], d["peak"], d["workloads"]),
                         ((130, 618), (122, 635), (4, 32), (6, 42), (100, 109)))
        self.assertTrue(d["safari"])

    def test_performance_reads_only_the_headline_table(self):
        # Safari's weekly macOS table has the same class; its row is not one of the round's browsers.
        d = facts.parse_performance(PERF)
        self.assertNotIn("Safari", [r[0] for r in d["rows"]])

    def test_performance_without_a_safari_section(self):
        d = facts.parse_performance(PERF.replace('id="safari"', 'id="other"'))
        self.assertFalse(d["safari"])

    def test_performance_missing_parts_raise(self):
        for old, new in [("Round 19L, 2026-12-15:", "Round 19L:"),
                         ('<section id="headline">', '<section id="top">'),
                         ("Measured on AMD", "Run on AMD"),
                         ('data-label="Wall time">169%', 'data-label="Wall time">n/a')]:
            with self.subTest(old=old), self.assertRaises(facts.FactError):
                facts.parse_performance(PERF.replace(old, new))


class Rendering(unittest.TestCase):

    def test_every_fact_carries_a_date(self):
        d = facts.parse_wpt(WPT)
        self.assertIn('<time datetime="2026-12-03">3 Dec 2026</time>', facts.render_wpt(d))

    def test_one_blocking_file_blocks(self):
        d = dict(facts.parse_wpt(WPT), blocking=1)
        self.assertIn("<b>1 file</b> blocks the 0.1 gate", facts.render_wpt(d))
        d = dict(d, blocking=2)
        self.assertIn("<b>2 files</b> block the 0.1 gate", facts.render_wpt(d))

    def test_times(self):
        # A percentage as a multiple, to one decimal, rounded half up from the published whole percent.
        self.assertEqual(facts.times(130), "1.3")
        self.assertEqual(facts.times(635), "6.4")
        self.assertEqual(facts.times(200), "2.0")
        self.assertEqual(facts.times(96), "1.0")

    def test_perf_states_round_19l(self):
        out = facts.render_perf(facts.parse_performance(PERF))
        self.assertIn('<p class="num">4–32%</p>', out)
        self.assertIn("steady memory", out)
        self.assertIn('<p class="num">130–618%</p>', out)
        self.assertIn("instructions", out)
        self.assertIn("Crane is slower: about 1.3 to 6.2 times each browser's instructions, "
                      "and 1.2 to 6.4 times its wall time.", out)
        self.assertIn('<tr><th scope="row">Lightpanda</th><td>32%</td><td>618%</td><td>635%</td></tr>', out)
        self.assertIn("Linux, AMD RYZEN AI MAX+ 395, 32 cores", out)
        self.assertIn("100 to 109 workloads", out)
        self.assertIn('performance/#safari">', out)
        self.assertIn('Round 19L · <time datetime="2026-12-15">15 Dec 2026</time>', out)
        self.assertIn("Performance, round 19L", out)
        self.assertNotIn("Apple", out)

    def test_perf_without_safari_section_names_no_safari_link(self):
        out = facts.render_perf(facts.parse_performance(PERF.replace('id="safari"', 'id="other"')))
        self.assertNotIn("Safari", out)

    def test_perf_sentence_follows_the_figures(self):
        d = facts.parse_performance(PERF)
        faster = dict(d, rows=[r[:2] + (80, 90) + r[4:] for r in d["rows"]], instructions=(80, 80), wall=(90, 90))
        self.assertIn("Crane is faster: about 0.8 times each browser's instructions, and 0.9 times its wall time.",
                      facts.render_perf(faster))
        mixed = dict(d, instructions=(80, 618), wall=(90, 635))
        out = facts.render_perf(mixed)
        self.assertIn("Crane is faster than some browsers and slower than others", out)
        self.assertNotIn("Crane is slower:", out)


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
