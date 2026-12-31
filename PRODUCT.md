# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Delegated (the user, 2026-12-03: "your recommendation"): hand-written static HTML and CSS with a small
amount of progressive-enhancement JavaScript, no build step and no Node toolchain, deployable to GitHub
Pages or any static host. Chosen because the sibling results site (crane/tools/wpt_site) already holds
the rule "content is HTML, script only enhances", and Crane's project has no Node dependency to inherit.
Deploy target (the user, 2026-12-04): GitHub Pages for now, as a project site (the repo has no remote yet; the
results site already owns crane-casa.github.io/crane/). So every link is relative and works under any subpath, and the
deploy publishes only the site's own files (never .impeccable/, PRODUCT.md, DESIGN.md or mockups). Custom domain: later.

- Domain (the user, 2026-12-17): https://crane.casa (Namecheap DNS: GitHub Pages A/AAAA records on the apex, www CNAME to
  crane-casa.github.io, domain verified for the crane-casa org). The bare domain is canonical; www redirects to it.

## Users

Evaluators of all kinds (the user, 2026-12-03): engineers, companies and embedders deciding whether Crane
fits what they need. They arrive from a link, a post or a search, want the honest shape of what Crane is
and does within a minute, and then leave toward the entry point that fits them:
- browser-automation users (Playwright / Puppeteer over CDP);
- AI-agent builders (the built-in MCP server);
- Zig and C embedders (crane-lib);
- spec-minded engineers who want the evidence (the published results).
The site routes each of them; none is privileged over the others.

## Product Purpose

crane-www is Crane's front door: the project home that explains what Crane is, proves it with the
continuously published evidence, and gets a visitor to install it, connect to it, embed it or read the
results. Success: a first-time visitor can say what Crane is, why it is credible, and what to do next.

Crane itself (github.com/crane-casa/crane, MIT): a headless web platform engine written in Zig - "the
browser, minus the pixels". DOM, the HTML parser, the CSS cascade and computed style, Fetch with HTTP/1.1
and HTTP/2, WebSockets, Service Workers, IndexedDB, Web Storage, WebCrypto, Streams, the accessibility
tree and HTML's event loop, on V8 15.7 (Chrome 157's), with the Chrome DevTools Protocol and a built-in
Model Context Protocol server.

## Positioning

Lead claim (the user, 2026-12-03): **the spec-faithful engine**. Crane implements WHATWG and W3C
algorithms step by step in Zig, with the spec's numbered steps as comments, and measures itself in public
against the web-platform-tests and against the browsers - every number traced to a run (commit, WPT
revision, date). Conformance, framework parity and MCP parity are the proof under that claim, not the
headline.

No layout or pixel rendering in 0.1, by design. Everything non-visual follows the same specifications and
algorithms as Chrome, Firefox and Safari; geometry arrives with a renderer (roadmap `approx-layout`, 0.2).

## Operating Context

- Distribution: releases on GitHub Releases (`v0.1.0` first, December 15, 2026; macOS binaries signed with a Developer ID
  and notarized), and nightly pre-releases of `main` by the same pipeline (`nightly-YYYY-MM-DD`, last three kept); four targets (linux-x86_64, linux-arm64 with glibc 2.31+, macos-arm64,
  macos-x86_64, macOS 13+), checked with SHA256SUMS. Three archives per target (since 2026-12-08):
  `crane-<tag>-<target>.tar.gz` (`bin/crane-nightly` with the startup snapshot compiled in - renamed from
  whatwg_snapshot.bin to crane_snapshot.bin - licences, BUILD_INFO.txt); `crane-<tag>-<target>-symbols.tar.gz`
  (optional debug info: .dSYM on macOS, .debug on Linux); and a separate `libcrane-<tag>` release with
  `libcrane-<tag>-<target>.tar.gz` (self-contained `lib/libcrane.a`, `lib/crane-link.txt`, `lib/crane_snapshot.bin`,
  `include/crane.h`; Crane issue #116 closed 2026-12-08).
- Install (since 0.1): `curl -fsSL https://crane.casa/install | bash` (since 2026-12-24; before, the raw GitHub URL). `install` and `install-nightly` in this repo fetch the current installer from crane-casa/crane main and run it, the nightly with `--channel nightly`: Pages cannot redirect, and curl would not follow a page. The home install boxes have Release and Nightly tabs. The line installs the latest release (`~/.crane/release/<tag>/`, linking `~/.local/bin/crane`; `--version vX.Y.Z` pins one), then `crane --version`; `--channel nightly` installs a nightly beside it as `crane-nightly`. Before 0.1 (the user, 2026-12-04; README since 2026-12-03): one line, `curl -fsSL https://raw.githubusercontent.com/crane-casa/crane/main/install | bash`, then `crane-nightly --version`. The installer picks the newest nightly for the machine, checks SHA256SUMS, unpacks into `~/.crane/nightly/<tag>/` and links `~/.local/bin/crane-nightly`; options after `bash -s --` (`--version`, `--bin-dir`, `--modify-path`, `--list`, `--rollback`, `--uninstall`). Nightlies install as `crane-nightly`, a release (none yet) as `crane`; they never share a name. Installation must be one of the first things a visitor sees (the user, 2026-12-04).
- Use: `crane-nightly [url]` (a release: `crane [url]`) starts a daemon - CDP on 127.0.0.1:9222, MCP on 127.0.0.1:9223/mcp (or stdio with
  `--mcp`); Playwright `chromium.connectOverCDP`, Puppeteer `connect({browserURL})`, or crane as the
  `executablePath`; `claude mcp add crane -- crane --mcp`; Zig `zig fetch --save
  git+https://github.com/crane-casa/crane#main` and the C ABI.
- Evidence lives at https://crane-casa.github.io/crane/ (WPT), /frameworks/, /performance/, /mcp/,
  regenerated with every run. crane-www links to it and must never restate a figure without its date
  and source.
- Development is public and agent-driven: AGENTS.md is the rulebook for people and agents alike; work
  lands as named lanes with A/B WPT gates, bug-finding builds and cost checks.

## Capabilities and Constraints

- One binary with every external library compiled in (V8 + ICU, Chromium's libc++, libcurl, mbedTLS,
  nghttp2, zlib, Brotli, libjpeg-turbo, Expat, NanoSVG, SQLite); loads only the system C library (and
  macOS system frameworks). ReleaseSafe with debug info: a crash prints a stack trace and an
  issue-ready block.
- MCP: matches chrome-devtools-mcp's tools in the browser's own process - no Node, no separate Chrome.
- Layout (since 0.2): approximate - good for clicks at a point, scrolling, drag and drop and the geometry that a
  script reads. No pixels: no screenshots, and a canvas draws nothing. The site must say both plainly wherever it
  compares Crane with a browser.
- Speed and memory (the user, 2026-12-26: "not in the primary marketing material, but it is refleted in the
  performance page"): marketing - the front page, the README's opening, a release's page, announcements - makes no
  claim that Crane is faster or lighter than another browser. The performance page shows each round with its date,
  every browser beside the others, and where Crane is slower; other pages link to it by its name. A comparison with
  an earlier Crane is no such claim. A dated page of a past release stays as it was.
- Browsers (the user, 2026-12-26): a sentence that says what a browser does, or how Crane compares, names Chrome,
  Firefox and Safari alike, or says which of them was not measured.
- Snapshot figures as of 2026-12-03 (must be shown dated and linked, never as timeless):
  WPT 1,908,500 / 1,916,620 subtests passing over 15,126 files of the 0.1 worklist, 0 blocking files,
  `encoding/` holding 60% of subtests; frameworks' own tests 19,672 / 19,692 (jQuery, htmx, React, Vue,
  Svelte, Angular) beside Chrome's 19,792 / 19,804; MCP 98 / 112 cases equal on the published /mcp/ page
  (the README cites a newer, not yet published run at 106 / 120), 14 expected differences, 0 unexpected;
  perf as above.
- Building from source needs a pinned Zig (0.17.1-dev+77c319a0f0) and V8 15.7.112.43; never a bare
  `zig build`.
- Status: 0.1.0 released (December 15, 2026); 0.2 next (approximate geometry, CDP part 2, WebMCP, canvas pixels, HTTP/3).

## Site decisions (the user, 2026-12-04, design pass)

- No analytics. Encourage visitors to star and fork Crane on GitHub (header star button, closing band, footer).
- Roadmap: a static scope of what 0.1 and 0.2 are for, with links to the GitHub milestones; no status, counts or
  in-progress marks to keep current (the user, 2026-12-04).
- No MCP parity number on the home page; link the parity report.
- State prominently that Crane is built in public by people and AI agents (AGENTS.md, merge gates).
- The overview video is "Crane Intro" (https://youtu.be/-gtOFwEf8cA, new cut 2026-12-17): a click-to-play cover in the hero
  (self-hosted thumbnail, privacy-enhanced embed on click).
- Never name a nightly tag or date anywhere on the site (it would need updating every night); link the Releases page.
- CDP clicks do not work before 0.2 approximate layout (tested 2026-12-04); the site says so and points agents to MCP.

## Consulting

All Crane consulting goes through DockYard (https://dockyard.com) (the user, 2026-12-04). The site carries a note along
the lines of "Want to integrate Crane into your product? Reach out to DockYard for all Crane consulting services" -
wording may be refined, the routing may not. No other service providers, partners or customers are named.
Wording in use (made more approachable at the user's request, 2026-12-04): "Building Crane into your product?
DockYard handles all Crane consulting. Whether you're embedding Crane in your stack, wiring it into an AI agent, or
planning around what lands in 0.1 and 0.2, they'll help you scope it and get it running." CTA: "Talk to DockYard about
your project →"; footer: "Crane consulting: DockYard →".

## Media

- Crane Weekly (the user's weekly video series): playlist https://www.youtube.com/playlist?list=PLP0yDTwEK-aI ; ten episodes as of 2026-12-31 (Ep 1 dpp-nEZfR5M "What six weeks built", Ep 2 f8Pcc0NqjPE "Deterministic tests", Ep 3 jSwhRgzCNig "The memory diet", Ep 4 n0LcDh2_oNU "Past 1.9 million", Ep 5 gnBaNBQpPug "Unblocked", Ep 6 6I92EVW68qY "Audit week", Ep 7 8dFBcDTbVhQ "Hardening", 3-10 Dec 2026, Ep 8 N81rTUy8RpY "Crane 0.1", 10-17 Dec 2026, Ep 9 Z2dYcj5Y1RM "Faster", 17-24 Dec 2026, Ep 10 _YFYz8GVee0 "Crane 0.2", 24-31 Dec 2026); covers in ~/projects/crane_explainer/videos/crane-weekly-0N-*/thumbnail.png. Videos play inline on the site, never redirecting (the user, 2026-12-04).
- An overview video of what Crane is and its goals is "Crane Intro", https://youtu.be/-gtOFwEf8cA (new cut published 2026-12-17; poster in crane_explainer/videos/crane-intro-poster.png).
- Roadmap content comes from docs/roadmap.toml (0.1 requirements, 0.2 items, later), shown dated.

## Brand Commitments

- Name: Crane. Tagline: "the browser, minus the pixels" (README: "A headless web platform engine written
  in Zig - the browser, minus the pixels").
- Voice: plain, exact, evidential - sentences that name the spec, the run and the date; no hype.
- Mark: three stacked isometric plates, the lower two filled, the top one dashed ("minus the pixels"), `assets/mark.svg` and `favicon.svg`. Approved by the user, 2026-12-03 ("the logo is fine").
- The results site's "Living Standard" world (crane/tools/wpt_site/DESIGN.md) is the evidence site's
  identity. crane-www must not clash with it - a visitor crossing from one to the other should feel the
  same project (the user, 2026-12-03) - yet must not read as dry or spec-document-like either. Its
  semantic colour meanings (green = passing, red = failure, grey = blocking) carry across wherever
  crane-www shows results.
- The user, 2026-12-03, named as wrong: a generic dev-tool look (dark + neon, gradients, terminal
  costume, "blazing fast"), overclaiming, clashing with the results site, and a dry spec-like page.

- Redesign decisions (the user, 2026-12-04, after the research round): a fresh visual direction (the
  "Exploded View" technical-drawing world is retired as the identity); colour restrained throughout -
  small accents only (links, the selected control, status marks), no coloured bands; the parts list
  becomes a compact 3x3 grid; home order: headline + one-line install, four ways to use it (CLI, MCP,
  CDP, Zig/C) full width, a proof strip (WPT, frameworks; MCP parity and the performance page linked), spec beside code,
  parts grid, roadmap 0.1 -> 0.2, Crane Weekly (inline) with the overview video, a closing install band;
  the bill of materials and revision table move to Get started. Research: .impeccable/research/oss-sites.md.
- Dark ground (the user, 2026-12-04: "I don't like the lighter themes"): the redesign is set on a dark
  ground, with restrained colour and none of the neon/glow dev-tool look ruled out on 2026-12-03.
- Direction after the second mock round (the user, 2026-12-04): no themed metaphors ("forced metaphor", "wrong
  mood" for the station-board, film-titles and deep-dive mockups). Keep the original technical-drawing world in its
  dark rendition (what the user saw and liked), finished to the polish of the "dark OSS standard" mockup. A calm,
  centred hero that will hold the overview video. The exploded drawing stays but is not the centrepiece: it lives in
  the parts section beside the 3x3 grid. Drop the zone rails, numbered strip, "Sheet 1 of 2" and drafting jargon.

## Evidence on Hand

Real: the published results pages above, the README, CHANGELOG.md, docs/roadmap.toml, the GitHub repo
(17 stars, 2026-12-03), examples/zig-consumer. Absent and never to be invented: customers, testimonials,
logos of adopters, endorsements, press, pricing.

## Product Principles

1. Prove, don't claim: every figure links to the run that produced it, with its date.
2. Scope beside every number: no layout in 0.1, testharness-only WPT, `encoding/`'s share.
3. The spec is the authority: Crane's claim is fidelity to WHATWG/W3C algorithms, shown not asserted.
4. Every evaluator leaves with a next step that works today (install, connect, embed, read).
5. Honest about trade-offs: what Crane leaves out stands beside what it does.
