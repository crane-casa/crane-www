# 07 Adapt, optimise, foundations (diagnostic only; nothing fixed)

Target: .impeccable/mocks/proto2/paths/index.html (1197 lines, 100 KB, inline CSS and JS, no external CSS/JS).
Evidence: Chrome via playwright-core, emulated viewports 320, 390 (touch, isMobile), 768, 1024, 1440, 2560; full-page
screenshots read; DOM measurements; response sizes; LCP/CLS observers. Engine: Chromium only. Real iOS/Android devices,
Safari, real touch drags and slow networks were NOT tested. The tab switcher was clicked only via the default state.

## Summary
Responsive behaviour is good: no horizontal page overflow at any width (scrollWidth == viewport at 320-2560), install
box is inside the first 844px viewport at 390, switcher collapses sensibly, CLS 0, weight ~355 KB total. The real
problems are (1) every root-absolute URL breaks on a GitHub project-pages subpath, (2) 320px header and video slot,
(3) the eager episode-6 cover competes with fonts on phones, (4) launch foundations are largely missing.

## A. Adapt

A1 P1 Header "Get started" wraps to two lines at 320px. `.nav .cta` (<=420px rule, line 111): brand + Install + GitHub icon
+ CTA exceed 288px so the button text wraps and the header grows beyond --header-h (60px), breaking sticky offset maths.
Fix: at <=359px hide the Install link (the hero install is on screen) or `white-space: nowrap` on `.nav a` and shrink
`.brand` letter-spacing; verify at 320.

A2 P1 Overview-video slot clips its content at 320px. `.video-frame` is fixed 16:9 (288x162) while `.slot` holds mark +
h2 + "coming soon" chip; the chip sits on/over the bottom border (seen in the screenshot). The <=560px rule hides `.slot p`
but not enough. Fix: below 400px hide `.slot-mark` or make `.video-frame` `min-height: 200px` with `aspect-ratio: auto`
until the real video lands; when the iframe arrives the 16:9 returns.

A3 P2 Touch targets under 44px. Measured at 390: nav Install 59x40, GitHub icon 34x32, CTA 102x40, Copy 77x32 (hero) and
73x30 (code boxes), tab buttons ok (~60px tall). Inline text links in 22-24px-high lines: `.pc .refs a` (WPT dom/ etc. 22px
tall, 28-136px wide, adjacent with 14px gap), `.more` (24px), hero-meta links (23px), footer links (16px tall, gap 6px),
"Crane Weekly" in the video figcaption (14px tall!). Fix: `@media (pointer: coarse)` raise `.copy`, `.nav a`, `.pc .refs a`,
`.more`, `.hero-meta a`, footer `a` to `min-height: 44px; display: inline-flex; align-items: center` (or padding block);
GitHub icon link needs an `aria-label` on the anchor since its text span is hidden at <=420px (the `<span>` is display:none,
so the link has no accessible name on phones: P1 for a11y, fix: `aria-label="GitHub"`).

A4 P2 No section navigation on phones. `.nav .wide` (Use, Results, Roadmap, Weekly) hidden <=860px; tablets in portrait
(768) and every phone get only Install / GitHub / Get started. Page is ~13,000px tall at 390. Fix: a compact "Sections"
`<details>` menu or a horizontally scrollable chip row under the header; or leave and accept (the order is fixed and short).

A5 P2 Switcher on phones works but loses detail. <=640px `.seg .d/.p` hidden, so "CLI / MCP / CDP / Zig/C" stand alone
(fine, readable, 4 equal columns ~88px). Panel content reflows (text, code, back list) via `display: contents`. Two issues:
(a) tab strip is not sticky, so after scrolling a long panel (~1000px for CLI) the user must scroll back to switch;
(b) selecting a tab on a phone does not scroll the new panel into view if the tab strip is partly offscreen (no scroll
handling). Fix (b): none needed if the strip stays visible; fix (a): `position: sticky; top: var(--header-h)` on `.seg`
at <=899px with `background: var(--paper)`.

A6 P2 Code on phones is clipped silently. `.code pre` and `.install pre` use `overflow-x:auto`; measured scrollWidth/clientWidth:
CLI shell 435/310 at 390 (the trailing `# about:blank` comments are cut off with no cue), Playwright 685/622 even at 1440,
Puppeteer, `main.zig`, MCP JSON longer than their boxes at 1024 (605/482, 685/482, 524/482). The scroll regions are not
keyboard focusable (axe `scrollable-region-focusable`): 1 `pre` without tabindex at the default state. Fix: `tabindex="0"`
and `role="region"` + `aria-label` on each `.code pre`; for the CLI example drop trailing comments on <=560px or wrap
(`white-space: pre-wrap` as `.install` does); add a right-edge fade (mask) as the cue.

A7 P2 The drawing on phones. `.drawing` is capped at 420px wide, max-height 460, so it renders ~358px wide with 9 balloons
about 20px across; labels are not on the drawing (names hidden), only balloon numbers. Hover-to-lift is pointerenter-based
and a tap triggers it; `click` scrolls to the grid cell, which sits directly below, so on a phone the tap moves the page
for no gain, and the plates are not keyboard-reachable (no tabindex on `.plate`; the grid cells' links are). Fix: on
`(hover: none)` make plate click only toggle `is-active` (no scroll); add `tabindex="0"` and `role="img"` or `button` with
an accessible name to plates, or state in the figure's `aria-labelledby` text that the list is the accessible equivalent.

A8 P3 Detector: 8.8px text "/ 1,916,620", "/ 19,692", "/ 112" (`.num .of`, font-size .55em of a 2rem number). Also
`.pc .b`, `.not` labels at 11.5px. Fix: `.num .of { font-size: max(0.55em, 12px) }`, and `.pc.absent .not` to 12px.

A9 P3 Tablet (768): single column switcher panel is fine; the four tabs show description and port (good); proof strip
2-up; spec side by side only >=900px so at 768 the spec/source rows alternate (good). Landscape phone (e.g. 844x390) not
tested; the sticky `.drawing` is >=1000px only so no height trap. No `viewport-fit=cover`/safe-area handling: harmless
(no fixed bottom bars), skip unless a cookie/ footer bar is added.

A10 P3 Wide (2560): content held at 1200px max, centred, 1.3M px of empty ground at both sides; fine for the dark
ground. Hero h1 clamp max 5.4rem is correct. Nothing stretches.

A11 P3 Hover-only: `.step:hover` highlights, `a.media:hover` scale: decorative only; no function depends on hover.
No `@media (hover: hover)` guards; on touch the `:hover` highlight sticks after tap (cosmetic). Wrap in `@media (hover: hover)`.

A12 info Desktop-only things already right: reduced-motion guard (line 475) covers all animation; `html{overflow-x:clip}`
hides rather than fixes overflow, but measured overflow is zero so nothing is hidden today.

## B. Optimise

Weights over the wire (uncompressed from the dev server; GitHub Pages will gzip HTML/CSS/JS, woff2 and webp are already
compressed): HTML 100 KB (~20 KB gzip est.), fonts loaded on first view 215 KB (Source Serif latin 51 KB, Archivo latin
90 KB, Source Serif italic 52 KB, Source Code Pro latin 22 KB), ep06 cover 39 KB, favicon 0.5 KB. Nothing else. 7 requests
at load. No JS library; ~115 lines of inline JS. DOM 969 elements. CLS 0.000 (both viewports). LCP (local): desktop
`span.minus` of the h1 at ~100 ms; phone `p.lede` at ~76 ms. Both are text, so LCP is bounded by font swap and server TTFB.

B1 P1 Eager episode-6 cover is the first request on phones and is below the fold. `.eps li.ep-latest img` has
`loading="eager"` (line 1009), 39 KB at 960px, ~1,000 CSS px down the page. It starts before the fonts and competes
with them on a slow link. Fix: `loading="lazy"` plus keep `width/height` (already present); do not eager-load anything
below the hero. The other five are already lazy.

B2 P2 Font weight is the largest cost and the italic file may be avoidable. Four files ~215 KB; `latin-ext` files (8 more
KB-heavy: archivo-ext 86 KB, serif-ext 42/44 KB, code-ext 34 KB) are correctly unicode-range gated and not fetched.
Only Archivo and Source Serif regular are `preload`ed; Source Serif italic (52 KB, used for `<var>`/`<em>` in the spec
section) and Source Code Pro (22 KB, used by the install box in the first viewport!) are not. Result: the install
command renders in the fallback mono, then swaps (`font-display: swap`), a visible reflow on `.ln` wrapping at 390.
Fix: preload `source-code-pro-latin.woff2`, add `size-adjust`/`ascent-override` fallback `@font-face` for Archivo and
Source Code Pro to cut swap shift (measured CLS is 0 on a local server where fonts arrive in ms; on real latency the
swap shift becomes real); consider subsetting Archivo (variable wght+wdth axes, 90 KB) to the used width range (62%-125%
declared, only ~78-118 used) with pyftsubset; ~35% saving is typical. Italic: load only if `var`/`em` is used above the
fold (it is not); it is already requested late since only used in spec section? It was fetched at load in the trace, so
check the `.lede`/`var` usage that triggers it; if only the spec section uses italic, use `font-display: optional`
for that face.

B3 P2 Root-absolute paths break on GitHub Pages project sites. Every reference is `/assets/...`, `/favicon.svg`,
`/get-started/`, `href="/"` (lines 9-11, @font-face, 6 cover `src`, nav, footer). If the site is served from
`https://crane-casa.github.io/crane-www/` (default for a repo called crane-www, and note
`crane-casa.github.io/crane/` is already the results site, so crane-www can NOT be the root of that org site and
must be a project site or have a custom domain) all of them 404 and the page renders unstyled. Fix: decide the URL first
(foundations rule: custom domain via `CNAME` strongly preferred: root paths then work); otherwise convert to relative
paths (`assets/...`, `get-started/`) or add `<base href>`. Fonts in CSS `url()` are relative to the HTML when CSS is inline.

B4 P2 Single inline stylesheet (≈50 KB inline in HTML, repeated per page). The home page inlines everything, and
Get started has its own `assets/site.css` (50 KB, light-theme era). Two pages, two CSS systems. Fix: when promoting the
mock extract the shared tokens/base/components into one cached `assets/site.css` (header, hero, install, code, footer),
keep page-specific CSS inline or in a second file; otherwise every page view re-downloads the same 40 KB.

B5 P3 Cover images: 960x540 webp at ~33-58 KB, displayed at 356 px (phone) and up to 790 px (latest, desktop) and 382 px
(rest, desktop). 960 is right for the latest 2x, wasteful for the five small ones (retina 764 px needed). Fix: optional,
`srcset` with 480w/960w for the five small ones saves ~15 KB each on phones; low priority since they are lazy.
Alt text is empty (`alt=""`) while the link has `aria-label`, which is acceptable (the link names the episode).

B6 P3 YouTube embeds are already facades: covers are `<a data-play>` links that swap in an `youtube-nocookie` iframe
on click (works with JS off: the anchor opens YouTube). Good, no third-party at load, no cookies before consent action.
Gaps: (a) the iframe has no `loading`, not needed as injected on click; (b) the overview video slot injects an iframe at
page load as soon as `data-youtube` is set (script, line ~1160) which will load ~600 KB of YouTube player in the hero
and delay the LCP/INP of a page whose main task is install. Fix: when the id arrives, make it a facade too (poster image
+ play button, same code path as Weekly) or use `loading="lazy"` on the iframe. (c) `?autoplay=1` after a click is fine.

B7 P3 JS: no long tasks, no scroll handlers, no layout thrash; the one `getBoundingClientRect`-free script is deferred
by position (end of body). Fine. `IntersectionObserver` not needed. Copy handler: `lbl` may be null if markup changes
(`b.querySelector(".lbl")`): fine today.

B8 P3 CSS containment: `content-visibility: auto` + `contain-intrinsic-size` on the six `.band` sections below the
fold would cut initial style/layout of the 969-element page; gain is small (page already loads fast), skip unless the
proof/spec sections grow. Do not add it before the anchor links (#use etc.) are verified: it can shift scroll targets.

B9 P3 `.top` header uses `color-mix(...96%)` with no `backdrop-filter`: cheap. The settle animation is two transforms,
reduced-motion guarded. The panel switcher keeps all four panels in one grid cell on desktop (visibility:hidden) to stop
height jumps: costs rendering of four panels (~2.5k px of hidden DOM) but is cheap; on phones inactive panels are
`hidden`, so height changes on tab switch (CLI 1024 px, MCP/CDP/Zig different): content below jumps. Expected for tabs.

## C. Foundations (impeccable foundations, run on the repo root; it inspects the CURRENT root files, not the mock)

CLI result: 4 of 12 in place. Next up: not-found page. Items the CLI could not check ("·") are noted from my own reading.

| Item | CLI | Status and what the site needs |
|---|---|---|
| not-found page (`404.html`) | missing | P1. No `404.html` in repo root. GitHub Pages serves a root `404.html` for any miss. Write one in Crane's voice (dark, nav, link home, link to /get-started/, link to the results site). Use root-relative or absolute URLs carefully (a 404 can be served at any depth; use absolute URLs from the final domain, or relative-to-root with `<base>`). |
| app icons | ✗ | P1. Only `favicon.svg` (adaptive light/dark, good) and `assets/mark.svg`. Missing: `apple-touch-icon.png` (180x180, dark bg `#16171a` with the mark), `icon-192.png`/`icon-512.png`, optional `site.webmanifest` (name Crane, theme_color `#16171a`, background_color `#16171a`), and `favicon.ico` fallback (browsers request /favicon.ico; GitHub Pages 404s it noisily). Use the approved mark only; do not invent. The mock links only the svg. |
| social previews | ✗ | P1. No `og:image`/`twitter:image` on any page. The mock has no OG at all. Needed: a 1200x630 PNG (dark ground, mark, "The browser, minus the pixels.", the one-line install or "WHATWG and W3C, in Zig"; no figures unless dated) and the tags: `og:title`, `og:description`, `og:type=website`, `og:url`, `og:image` (+width/height/alt), `twitter:card=summary_large_image`. Must be absolute URLs, so the domain is required. Build from the real mark; do not use a generated brand image. |
| meta in the mock | n/a | P1. Mock has `<title>`, `description`, `theme-color` but no `canonical`, no OG, no `color-scheme`/`theme-color` media pair (single `#16171a`: correct for a dark-only site; old pages still declare a light value, remove it). `<html lang="en">` present. Add `<link rel="canonical">` once the domain is set. |
| robots / sitemap | ✗ (CLI does not list) | P2. Neither `robots.txt` nor `sitemap.xml` exists. Add `robots.txt` (`User-agent: *`, `Allow: /`, `Sitemap: https://<domain>/sitemap.xml`) and a 2-URL sitemap (/, /get-started/) with `lastmod`. `Sitemap:` in robots.txt also makes it the "site URL" the foundations CLI uses for its network checks (HTTPS, headers). |
| site URL / domain | none | P0 for launch planning. PRODUCT.md says "deploy target and domain undecided". Everything above (canonical, OG, sitemap, absolute paths, CNAME, HTTPS check) hangs on it. Note the org site `crane-casa.github.io/crane/` is occupied by the results site, so crane-www needs either its own custom domain (add `CNAME` file) or a project path `/crane-www/` (then see B3). Ask the user. |
| legal pages | ✗ | P3 / decision. CLI flags no privacy/terms page. The site has no analytics, forms or cookies (YouTube uses `youtube-nocookie` and only on click), so a privacy page is not legally forced; a one-line statement in the footer ("No cookies, no analytics. Videos load from YouTube only when you press play") is the honest substitute. Do not draft legal text unless asked. MIT licence lives in the Crane repo; crane-www has NO LICENSE file: add one (the user's choice) as the font licences are in `assets/fonts/LICENSE.txt`. |
| README that runs | ✗ | P2. crane-www has no README. Add: what the repo is, how to preview (`python3 -m http.server`; no build), how to regenerate drawings (`tools/drawings.py`), deploy notes. |
| CI | ✗ | P2. No `.github/workflows`. Pages needs none for a plain static push, but a workflow is worthwhile: HTML validation (e.g. `html-validate`/`vnu`), link check (`lychee`) for the many external evidence links, and the foundations/detect scan; deploy via `actions/upload-pages-artifact` + `deploy-pages` if you want the source tree not served as is (the repo root contains `.impeccable/`, `DESIGN.md`, `PRODUCT.md`: ALL of it would be published and crawlable on Pages from `/`, including `.impeccable/research/`, mocks and screenshots). That is a real leak risk for drafts. Fix: deploy from a `dist` step or a `docs/`-style folder, or at minimum move the working files out of the served tree. P1. |
| secrets | ✓ | None found. |
| design tokens | ✓ | Custom properties on `:root`; the CLI check passes on the old site. In the mock, 20+ colour tokens including five group hue families (`--proto`, `--run`, `--net`, `--doc`, `--eng` each with tint/mid/shade/on): fine, but is it "restrained colour"? It only appears in the drawing and grid badges. Out of scope here. |
| reduced motion | ✓ | Guard present (line 126 `no-preference` gate for the settle animation and line 475 blanket `reduce`). Note the blanket `*{animation:none!important;transition:none!important}` also kills copy-button colour transitions: harmless. Smooth scroll is disabled under reduce: good. |
| no giant files | ✓ | The mock is 1197 lines; the foundations rule is >1000 lines for hand-written source. As a single self-contained page it will trip this once promoted: split into `index.html` + `assets/site.css` + `assets/site.js` (also fixes B4). |
| infrastructure as code | ✗ | P3. No hosting config in repo. For GitHub Pages this is the `.github/workflows/pages.yml` (same file as CI above) and a `CNAME`. If Pages "deploy from branch" is used there is nothing to put in the repo. |
| error tracking | ✗ | P3, decline. A static page with no app code does not need Sentry. Mark as intentionally skipped; it adds a third party and conflicts with "no analytics". |
| HTTPS / certificate / security headers / security.txt / email auth | not checked | HTTPS is automatic on Pages with "Enforce HTTPS". Security headers (`nosniff`, referrer policy, CSP) cannot be set on GitHub Pages; use `<meta http-equiv="Content-Security-Policy">` (script is inline, so `script-src 'unsafe-inline'` or hash) and `<meta name="referrer" content="strict-origin-when-cross-origin">`; frames: only `youtube-nocookie.com`. `.well-known/security.txt` needs a `Contact:`; ask the user (the Crane repo's SECURITY policy is the natural target). SPF/DMARC only if the domain sends mail. |
| contrast / generic-patterns | not checked on root | The detector on the mock: 3 `undersized-ui-text` findings (8.8px, A8), no contrast failures, no generic-AI patterns. Advisory: literal colours outside DESIGN.md (stale; DESIGN.md describes the retired light/Exploded View system). |
| analytics | none | By design none. If wanted later, a cookieless privacy-first counter (needs a decision and a footer sentence). PRODUCT.md is silent; ask. |
| `get-started/index.html` | stale | P1 for launch. 25 KB, still the old light-theme page with its own `assets/site.css`, its theme-color pair includes light, and the home links `/get-started/#run`, `#agents`, `#automate`, `#embed` anchors that must exist there (verify each id). Out of this report's scope but a launch blocker. |
| root `index.html` | stale | The current root is the old site (47 KB, `assets/site.css`/`site.js`). Replacing it with the mock is the promotion step; the mock's three `#`-anchors and `/get-started/` links depend on the page above. |

## Launch checklist for GitHub Pages (ordered)
1. Decide the URL (custom domain + `CNAME`, or project path). Everything absolute hangs on it (B3, social previews, canonical, sitemap).
2. Stop publishing working files: serve from a build/dist folder, not the repo root (`.impeccable/`, PRODUCT/DESIGN.md, mocks, research shots, tools).
3. Promote the mock to `index.html`, split CSS/JS to `assets/`, fix relative paths, refresh Get started to match.
4. `404.html`, apple-touch/192/512 icons, `favicon.ico`, OG/Twitter image 1200x630 and tags, canonical, `robots.txt`, `sitemap.xml`.
5. README, LICENSE, one CI workflow (link check and HTML validation, Pages deploy).
6. Fixes from A1, A2, A3 (GitHub link aria-label), A6 (pre focusability), B1 (lazy cover), B2 (preload mono), B6b (overview facade).
7. Test on a real iPhone (Safari) and a mid-range Android: tab drag/scroll across `.seg`, copy button (clipboard needs secure context: Pages is HTTPS, so fine; the fallback "Selected: press Ctrl-C" text is wrong on phones, say "Selected" only).
