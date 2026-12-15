"""Writes Crane's published figures into the pages, each with its date and its source.

    python3 tools/facts.py            # fetch, then rewrite the marked regions
    python3 tools/facts.py --dry-run  # fetch, then print the diff; write nothing

A figure lives in the pages between <!--fact:NAME--> and <!--/fact:NAME-->, once per page, and nowhere else: the
results site (https://zig-whatwg.github.io/crane/) is the only source, and this script is the
only writer. It never invents a value: when a source cannot be fetched, or does not say what this script expects
(a figure, its date, a run id), the region keeps what it had and the script says so and exits 1.

Python 3 standard library only.
"""
import argparse
import datetime
import difflib
import functools
import html as htmllib
import json
import os
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["index.html", "get-started/index.html"]
RESULTS = "https://zig-whatwg.github.io/crane/"
REPO = "https://github.com/zig-whatwg/crane"
TODAY = datetime.date.today()



class FactError(Exception):
    """A source did not give a value this script can vouch for."""


# ------------------------------------------------------------------ helpers

def num(s):
    return int(s.replace(",", ""))


def fmt(n):
    return f"{n:,}"


def short(d):
    return f"{d.day} {d:%b %Y}"


def long(d):
    return f"{d.day} {d:%B %Y}"


def time(d, text=None):
    return f'<time datetime="{d.isoformat()}">{text or short(d)}</time>'


def times(percent):
    """A percentage of a browser's time as 'n times', to the nearest half: 196 -> '2', 350 -> '3.5'."""
    x = round(percent / 100 * 2) / 2
    return f"{x:g}"


def esc(s):
    return htmllib.escape(s, quote=True)


def text_of(html):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", html, flags=re.S)
    t = re.sub(r"<[^>]+>", "", t)
    return re.sub(r"\s+", " ", htmllib.unescape(t))


def need(pattern, s, what, flags=0):
    m = re.search(pattern, s, flags)
    if not m:
        raise FactError(f"no {what} found")
    return m


def iso(s):
    return datetime.date.fromisoformat(s[:10])


# ------------------------------------------------------------------ sources

def fetch(url, accept=None):
    req = urllib.request.Request(url, headers={"User-Agent": "crane-www-facts"})
    if accept:
        req.add_header("Accept", accept)
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read().decode("utf-8")
    except Exception as e:  # network, HTTP status, decoding: all mean "no value"
        raise FactError(f"could not fetch {url}: {e}") from None


@functools.lru_cache(None)
def page(path):
    return fetch(RESULTS + path)


@functools.lru_cache(None)

# ------------------------------------------------------------------ parsers

def parse_wpt(html):
    m = need(r'<span class="hl-pass">([\d,]+)</span><span class="hl-of">\s*/\s*([\d,]+)</span>', html, "WPT headline")
    d = {"pass": num(m[1]), "total": num(m[2])}
    d["files"] = num(need(r"<dt>Test files</dt><dd>([\d,]+)</dd>", html, "test-file count")[1])
    d["blocking"] = num(need(r"<dt>Blocking files</dt><dd>([\d,]+)</dd>", html, "blocking count")[1])
    d["generation"] = int(need(r"This version</dt><dd>Generation (\d+)", html, "generation")[1])
    when = need(r"last updated (\d{1,2} [A-Z][a-z]+ \d{4})", html, "page date")[1]
    d["date"] = datetime.datetime.strptime(when, "%d %B %Y").date()

    text = text_of(html)
    m = need(r"([\d,]+) testharness files and ([\d,]+) crashtests", text, "worklist split")
    d["testharness"], d["crashtests"] = num(m[1]), num(m[2])
    d["suites"] = int(need(r"in (\d+) suites", text, "suite count")[1])
    d["encoding_share"] = int(need(r"encoding/\s*,?\s*which holds (\d+)% of all reported subtests", text, "encoding/ share")[1])
    exempt = [num(x) for x in re.findall(r"([\d,]+) files? that would block", text)]
    if not exempt:
        raise FactError("no exempt-file counts found")
    d["exempt"] = sum(exempt)
    d["renderer"] = num(need(r"([\d,]+) files? that would block,? (?:are )?exempt until a renderer answers geometry",
                             text, "needs-renderer count")[1])

    rows = [(int(n), iso(at), int(b)) for n, at, b in
            re.findall(r'<tr data-n="(\d+)" data-at="([\d-]+)T[^"]*"[^>]*?data-blocking="(\d+)"', html)]
    if not rows:
        raise FactError("no revision history found")
    rows.sort(reverse=True)
    if rows[0][0] != d["generation"] or rows[0][2] != d["blocking"]:
        raise FactError("the revision history disagrees with the headline")
    zeros = [r for r in rows if r[2] == 0]
    d["first_zero"] = (zeros[-1][0], zeros[-1][1]) if zeros else None
    d["zero_since"] = None
    for r in rows:
        if r[2] != 0:
            break
        d["zero_since"] = (r[0], r[1])
    return d


def parse_frameworks(html):
    m = need(r'<p class="headline-figure">([\d,]+)<span class="hl-of">\s*/\s*([\d,]+)</span>', html, "frameworks headline")
    d = {"pass": num(m[1]), "total": num(m[2])}
    m = need(r"Chrome <b>([\d,]+)</b>\s*/\s*([\d,]+) passing", html, "Chrome's figure")
    d["chrome_pass"], d["chrome_total"] = num(m[1]), num(m[2])
    dates = sorted(iso(x) for x in re.findall(r"own runner on (\d{4}-\d{2}-\d{2})", html))
    if not dates:
        raise FactError("no run dates found")
    d["first"], d["last"] = dates[0], dates[-1]
    names = []
    for n in re.findall(r'<span class="fr-title">([^<]+)</span>', html):
        n = htmllib.unescape(n).strip()
        if n != "TodoMVC" and n not in names:
            names.append(n)
    if not names:
        raise FactError("no framework names found")
    d["names"] = names
    return d


def parse_performance(html):
    rnd = int(need(r'<p class="subtitle">Round (\d+):', html, "round")[1])
    d = {"round": rnd}
    d["date"] = iso(need(rf"Round {rnd}, (\d{{4}}-\d{{2}}-\d{{2}}), Crane", html, f"round {rnd}'s date")[1])
    d["machine"] = need(r"Measured on ([^,<]+),", html, "machine")[1].strip()
    table = need(r'class="listing versus".*?</table>', html, "browser table", re.S)[0]
    rows = re.findall(r'<tr><th scope="row">([^<]+)</th><td data-label="Version">([^<]+)</td>'
                      r'<td class="n[^"]*" data-label="Time">(\d+)%</td><td class="n" data-label="Time, workloads">(\d+)</td>'
                      r'<td class="n[^"]*" data-label="Memory">(\d+)%</td><td class="n" data-label="Memory, workloads">(\d+)</td></tr>',
                      table)
    if not rows:
        raise FactError("no browser rows found")
    d["rows"] = [(b, v, int(t), int(m)) for b, v, t, _tw, m, _mw in rows]
    ts = [r[2] for r in d["rows"]]
    ms = [r[3] for r in d["rows"]]
    ws = [int(r[3]) for r in rows] + [int(r[5]) for r in rows]
    d["time"], d["memory"], d["workloads"] = (min(ts), max(ts)), (min(ms), max(ms)), (min(ws), max(ws))
    return d






# ------------------------------------------------------------------ renderers

EXT = '<svg class="icon" aria-hidden="true"><use href="#i-ext"/></svg>'


def render_wpt(d):
    files, verb = ("file", "blocks") if d["blocking"] == 1 else ("files", "block")
    gate = f'<b>{fmt(d["blocking"])} {files}</b> {verb} the 0.1 gate'
    since = d["zero_since"]
    if d["blocking"] == 0 and since:
        gate += f' since generation {since[0]} ({time(since[1])})'
    return f'''
        <p class="num pass">{fmt(d["pass"])} <span class="of">/ {fmt(d["total"])}</span></p>
        <p class="note">subtests passing across {fmt(d["files"])} files of the 0.1 worklist.</p>
        <p class="note">{gate}. <a href="{RESULTS}#history">Every generation</a>.</p>
        <p class="run"><span>Generation {d["generation"]} · {time(d["date"])}</span><a class="ext" href="{RESULTS}">WPT results{EXT}</a></p>
        '''


def render_frameworks(d):
    names = ", ".join(sorted(d["names"], key=str.lower))
    more = d["chrome_total"] - d["total"]
    span = time(d["first"], f"{d['first'].day} {d['first']:%b}") if d["first"].year == d["last"].year else time(d["first"])
    when = f'{span}–{time(d["last"])}' if d["first"] != d["last"] else time(d["last"])
    return f'''
        <p class="num pass">{fmt(d["pass"])} <span class="of">/ {fmt(d["total"])}</span></p>
        <p class="note">framework tests pass in Crane.</p>
        <dl class="vs">
          <div><dt>Crane</dt><dd>{fmt(d["pass"])} / {fmt(d["total"])}</dd></div>
          <div><dt>Chrome</dt><dd>{fmt(d["chrome_pass"])} / {fmt(d["chrome_total"])}</dd></div>
        </dl>
        <p class="method">{names}. <a href="{RESULTS}frameworks/#not-run">Why Chrome runs {fmt(more)} more</a>.</p>
        <p class="run"><span>Runs of {when}</span><a class="ext" href="{RESULTS}frameworks/">Frameworks results{EXT}</a></p>
        '''


def render_perf(d):
    rows = "\n".join(f'            <tr><th scope="row">{esc(b)}</th><td>{m}%</td><td>{t}%</td></tr>'
                     for b, _v, t, m in d["rows"])
    (t0, t1), (m0, m1), (w0, w1) = d["time"], d["memory"], d["workloads"]
    return f'''
        <div class="duo">
          <div><p class="num">{m0}–{m1}%</p><p class="lbl">of the memory each browser uses</p></div>
          <div><p class="num">{t0}–{t1}%</p><p class="lbl">of the time each browser takes</p></div>
        </div>
        <p class="slower">Crane is slower: about {times(t0)} to {times(t1)} times each browser's time.</p>
        <table class="br">
          <thead><tr><th scope="col">Browser</th><th scope="col">Memory</th><th scope="col">Time</th></tr></thead>
          <tbody>
{rows}
          </tbody>
        </table>
        <p class="method">{esc(d["machine"])}, geometric means over {w0} to {w1} workloads.</p>
        <p class="run"><span>Round {d["round"]} · {time(d["date"])}</span><a class="ext" href="{RESULTS}performance/">Performance, round {d["round"]}{EXT}</a></p>
        '''




# ------------------------------------------------------------------ the facts

def wpt():
    return parse_wpt(page(""))


def frameworks():
    return parse_frameworks(page("frameworks/"))


def perf():
    return parse_performance(page("performance/"))





def read_date():
    # Only claim a fresh copy when every figure it introduces was fetched.
    wpt(), frameworks(), perf()
    return time(TODAY, long(TODAY))


FACTS = {
    "wpt": lambda: render_wpt(wpt()),
    "frameworks": lambda: render_frameworks(frameworks()),
    "perf": lambda: render_perf(perf()),
    "read": read_date,
}


# ------------------------------------------------------------------ rewriting

MARK = re.compile(r"<!--fact:([a-z0-9-]+)-->(.*?)<!--/fact:\1-->", re.S)


def names_in(html):
    names = [m[1] for m in MARK.finditer(html)]
    dupes = sorted({n for n in names if names.count(n) > 1})
    if dupes:
        raise FactError(f"a fact appears twice on one page: {', '.join(dupes)}")
    return names


def replace_region(html, name, content):
    pattern = re.compile(rf"<!--fact:{re.escape(name)}-->.*?<!--/fact:{re.escape(name)}-->", re.S)
    return pattern.sub(lambda _m: f"<!--fact:{name}-->{content}<!--/fact:{name}-->", html, count=1)


def apply(html, facts):
    """Rewrites every marked region it can; a region whose fact fails keeps its content. Returns (html, report)."""
    report = {}
    for name in names_in(html):
        if name not in facts:
            report[name] = "kept: no such fact in tools/facts.py"
            continue
        try:
            content = facts[name]()
        except Exception as e:  # never write a value this script could not vouch for
            report[name] = f"kept: {e}"
            continue
        new = replace_region(html, name, content)
        report[name] = "unchanged" if new == html else "updated"
        html = new
    return html, report


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--dry-run", action="store_true", help="print the diff and write nothing")
    args = ap.parse_args(argv)
    failed = False
    for rel in PAGES:
        path = ROOT / rel
        old = path.read_text()
        try:
            new, report = apply(old, FACTS)
        except FactError as e:
            print(f"{rel}: {e}", file=sys.stderr)
            failed = True
            continue
        for name, what in report.items():
            print(f"{rel}: {name}: {what}", file=sys.stderr if what.startswith("kept") else sys.stdout)
            failed |= what.startswith("kept")
        if new == old:
            continue
        if args.dry_run:
            sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True), f"a/{rel}", f"b/{rel}"))
        else:
            path.write_text(new)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
