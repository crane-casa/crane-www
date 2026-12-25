# crane-www

The website of [Crane](https://github.com/crane-casa/crane), a headless web platform engine written in Zig: "the
browser, minus the pixels". It is published at <https://crane.casa/>.

Four pages and a not-found page, hand-written HTML with one stylesheet and one small script, no build step and no
Node toolchain:

| Path | What it is |
| :--- | :--- |
| `index.html` | The home page: what Crane is, the one-line install, four ways to use it, the published figures, the spec beside the code, the parts, the roadmap, Crane Weekly |
| `get-started/index.html` | Install, run, MCP, CDP, Zig and C, the limits, building from source, reporting a bug |
| `releases/0.2/index.html` | The 0.2 release: what is new, what to know before upgrading, what it ships, the gate, memory and time, downloads, what is next |
| `releases/0.1/index.html` | The 0.1 release, as it was; it names the newer one |
| `404.html` | Served by GitHub Pages for any missing path |
| `install`, `install-nightly` | Served as `crane.casa/install` and `crane.casa/install-nightly`: each downloads the current installer from crane-casa/crane `main` and runs it (the nightly with `--channel nightly`), since Pages cannot redirect. `sh tools/test_install.sh` tests them |
| `assets/site.css`, `assets/site.js` | The one stylesheet and the one script; every page reads without the script |
| `assets/fonts/` | Archivo, Source Serif 4 and Source Code Pro, self-hosted (SIL OFL 1.1) |
| `assets/weekly/` | Crane Weekly covers (960w and 480w WebP), each with a `.json` sidecar saying where it came from |
| `tools/facts.py` | Writes the published figures into the pages |
| `tools/drawings.py` | Draws the technical figures into the pages and stamps the asset version |
| `tools/highlight.py` | Syntax-highlights every code block (shell, JS, JSON, TOML, Zig) at build time; `--check` verifies |

Every URL in the pages is relative, so the site works under any path (it is a project site, under `/crane-www/`).
The only absolute URLs are the canonical and social-card addresses in each page's `<head>`, `robots.txt` and
`sitemap.xml`; change them together if the site moves to its own domain.

## Preview

```bash
python3 -m http.server 8765
```

then open <http://127.0.0.1:8765/>. Add `?still` to a URL to stop the one animation (for screenshots).

## The figures: `tools/facts.py`

No figure is typed into a page by hand. Each one sits between markers, `<!--fact:NAME-->...<!--/fact:NAME-->`, once
per page, and `tools/facts.py` rewrites them from their sources with the date of the run they come from:

| Fact | Source |
| :--- | :--- |
| `wpt` | The WPT results page: subtests, files and the 0.1 gate |
| `frameworks` | The frameworks page: Crane and Chrome on the frameworks' own tests, and the dates of those runs |
| `perf` | The performance page (the Linux series, in its own units since round 26L): the memory of a typical page, the time and the instructions of all tests, for Crane and each browser, in how many tests Crane is slower than Chrome, the host, the round and its date; Safari, measured weekly on macOS, is linked, not mixed in |
| `read` | The date the figures were copied (written only when all three above were fetched) |

```bash
python3 tools/facts.py            # fetch and rewrite
python3 tools/facts.py --dry-run  # fetch and print the diff; write nothing
python3 -m unittest discover -s tools -p 'test_facts.py'
```

It never invents a value: when a source cannot be fetched or does not say what the script expects, that region
keeps what it had, the script names it, and it exits 1. Python 3 standard library only. Run it before every deploy and commit the result.

The site never names a nightly tag or date (nightlies change every night; the user, 2026-12-04): it links the Releases
page instead. A release is named by its tag (`v0.1.0`), which never changes. In the browser, `assets/site.js` shows the GitHub star count when the GitHub API answers; when it does
not, the count stays hidden.

## Syntax highlighting: `tools/highlight.py`

Run `python3 tools/highlight.py` after editing any code block (the language comes from `data-lang` on the `<pre>`, set
from the box label the first time), then `python3 tools/drawings.py` to restamp the asset version.

## Announcing a release

`releases/0.2/index.html` is the pattern. For a new release `<x.y>`:

1. Copy it to `releases/<x.y>/index.html` and change the version, the tags (`v<x.y.z>`, `libcrane-v<x.y.z>`), the links
   and what the release ships.
2. Its figures are the release's own, fixed at release: they are not `tools/facts.py` regions (those follow the
   latest run). Fill every placeholder from the generation and the performance round the release cites -
   `{{GEN<N>_*}}`, `{{PERF_*}}`, `{{RELEASE_DATE}}` and `{{RELEASE_DATE_ISO}}` - and check that
   `grep -rn '{{' index.html get-started releases sitemap.xml` prints nothing before you deploy.
3. Add the page to `PAGES` in `tools/highlight.py`, to `FIGURES` in `tools/drawings.py`, to the check loop in
   `.github/workflows/pages.yml` (`releases/` is copied whole) and to `sitemap.xml`.
4. Point the install boxes, the hero status line, the roadmap and the footers of `index.html` and
   `get-started/index.html` at the release.
5. Run `python3 tools/highlight.py`, `python3 tools/drawings.py` and `python3 tools/facts.py`, and commit.

## Adding a Crane Weekly episode

1. Make the covers from the episode's `thumbnail.png`: `cwebp -q 82 -resize 960 540 thumbnail.png -o assets/weekly/epNN.webp`
   and `cwebp -q 80 -resize 480 270 thumbnail.png -o assets/weekly/epNN-480.webp`, then record their origin with
   `impeccable embed-prompt <file> --prompt "Origin: ..."` (the `.json` sidecars).
2. In `index.html` `#weekly`: the new episode becomes the `ep-latest` article (video id, title, dates, one-line
   summary); the previous latest moves to the top of the `.eps` list; the list keeps three, so drop the oldest.
3. Run `python3 tools/drawings.py` and commit.

## The drawings: `tools/drawings.py`

```bash
python3 tools/drawings.py
```

Draws the exploded view of Crane's parts (home), the daemon with its two ports (home and Get started) and the
nightly archive (Get started) between `<!--NAME:start-->` and `<!--NAME:end-->` markers, then stamps
`site.css?v=` and `site.js?v=` in every page with a hash of the two files. Run it after editing either file.

## Deploy

`.github/workflows/pages.yml` publishes on every push to `main`. It copies an allow-list into `_site`:
`index.html`, `get-started/`, `releases/`, `404.html`, `assets/`, `favicon*`, `apple-touch-icon.png`, `icon-*.png`, `robots.txt`
and `sitemap.xml`, fails if a page refers to a local file that was not copied, and deploys it with
`actions/upload-pages-artifact` and `actions/deploy-pages`. Everything else in the repository (`.impeccable/`,
`PRODUCT.md`, `DESIGN.md`, `tools/`, this README) is never published. In the repository's settings, Pages must use
"GitHub Actions" as its source.

## Licence

MIT, as Crane: see [LICENSE](LICENSE). The fonts are under the SIL Open Font License 1.1
([assets/fonts/LICENSE.txt](assets/fonts/LICENSE.txt)).
