# Technical audit: "Four paths" mockup

Target: `.impeccable/mocks/proto2/paths/index.html` (1,197 lines, one self-contained page), served at
`http://127.0.0.1:8765/.impeccable/mocks/proto2/paths/`. Audited 2026-12-04.

How it was measured: Google Chrome (headless, driven by playwright-core) at 320, 390, 768, 1024, 1280 and 1440 px;
WCAG 2.x contrast computed from computed colours for every visible text node, in the default state and in the
hover/selected/active states (tabs, spec-step hover, Copy "done", each parts cell active); a full forward Tab walk at
1440 and 390, a Shift+Tab walk with instant scroll to look for focus hidden under the sticky header; the tablist driven
with Arrow/Home/End; Copy driven with Enter and the clipboard read back; an episode played with Enter and with a
synthesized touch tap; a plate tapped under touch emulation; JavaScript disabled; `prefers-reduced-motion: reduce`;
200% text approximated by `html { font-size: 200% }` (what Chrome's font-size setting does) at 1280 and 390; the
network log for weights; console and `pageerror` capture; `impeccable detect` on the URL (1280 and 390) and on the
file; every evidence and recipe link fetched (all 200, and `#exempt-needs-renderer` exists on the results page).
Untested: real screen readers (VoiceOver/NVDA), Safari and Firefox engines (one finding below is Chrome-specific),
physical touch devices.

## Audit Health Score

| # | Dimension | Score | Key Finding |
|---|-----------|-------|-------------|
| 1 | Accessibility | 3 | Nine SVG plates are Tab stops with no role, name or action; the V8 cell's active state is 2.9:1 |
| 2 | Performance | 3 | 551 KB total, 24 KB gzipped HTML, no JS errors; one below-the-fold cover loads eagerly |
| 3 | Theming | 3 | Tokens throughout, but the `--eng-*` ramp is inverted and DESIGN.md still describes the retired light theme |
| 4 | Responsive Design | 3 | No overflow at any of the six widths; at 200% text the header and the memory/time figures clip |
| 5 | Implementation Integrity | 3 | Coherent, Crane-specific system; drift is in the documentation and root-absolute paths, not the page |
| **Total** | | **15/20** | **Good (address weak spots before it becomes index.html)** |

## Implementation Integrity Verdict

**Pass.** The page is one coherent, product-specific system, not a template: a single token set on `:root` (lines
21-53), one sans/serif/mono trio loaded from the repo, a group colour system (`.g-proto` ... `.g-eng`, lines 56-60)
shared by the drawing, the parts grid and the key, and every figure carries its date and a working link to the run
that produced it (all 15 evidence/recipe URLs return 200). The code snippets match the README and
`examples/zig-consumer/src/main.zig`; the install one-liner and `claude mcp add crane -- crane-nightly --mcp` match
README lines 59-60 and 114; every `/get-started/#...` anchor the page uses (`#run`, `#agents`, `#automate`, `#embed`)
exists on the current Get started page. No console errors, no failed requests.

Detector results: the URL scan (`impeccable detect`, 1280 and 390) reports **0 findings**. The file scan reports 3
warnings and 23 advisories, all verified as false positives or as symptoms of finding P2-5:
- "8.8px functional text" on `.num .of` (lines 719, 728, 739): false positive. The static scan resolved `0.55em`
  against 16px; rendered, the parent `.num` is 35-39px, so the text is 19-21px.
- 20 "font-size off the DESIGN.md ramp" and 6 "colour outside the DESIGN.md palette" advisories: the scan compares
  the dark mock against `DESIGN.md`, which still documents the retired light "Exploded View" sheet (`paper: #f7f8f9`,
  `ink: #1a1b1e`). The page is not drifting; the design document is stale.
- "Heading/body ratio < 1.25x": an artefact of footer `h2` (13.4px) and parts `h3` (16px) being counted as the
  dominant roles; section `h2`s render at 32-50px.

## Executive Summary

- Audit Health Score: **15/20** (Good)
- Issues: **P0: 0, P1: 3, P2: 3, P3: 4** (10 total)
- Top issues:
  1. **[P1] The nine plates in the drawing are keyboard Tab stops that do nothing** (Chrome makes an SVG `<g>`
     focusable when it has `focusin`/`focusout` listeners). They have no role or name and ignore Enter and Space,
     and they add 9 dead stops between the spec section and the parts grid.
  2. **[P1] The V8 parts cell fails contrast when active** (hover, or keyboard focus on its links): light text on
     `--eng-tint` = 2.90:1, links 1.77:1. Cause: the `--eng-*` ramp is inverted against the other four groups.
  3. **[P1] At 200% text the header breaks**: on a phone the "Get started" CTA is pushed off-screen and, because
     `html { overflow-x: clip }`, it cannot be scrolled to; the skip link shows through the top edge; "196–350%"
     overflows its proof cell at every width.
  4. [P2] Copy gives sighted users "Copied" but tells screen-reader users nothing (no status message).
  5. [P2] DESIGN.md describes the retired light theme, so tools and agents check the new page against the wrong system.
- Next steps: fix the plates' focus model and the eng ramp (one `$impeccable harden` pass), make the header and the
  nowrap figures reflow (`$impeccable adapt`), then refresh DESIGN.md from this page (`$impeccable document`).

## Detailed Findings by Severity

### P1 Major

**[P1-1] The drawing's plates are focusable but have no role, name or keyboard action**
- **Location**: script lines 1150-1158 (`focusin`/`focusout` listeners added to every `.exploded .plate`); plates at
  lines 830-892 (`<g class="plate" data-part="...">`, no `tabindex`, no role).
- **Category**: Accessibility
- **Measured**: Tab walk at 1440 and 390: stops 26-34 (1440) and 23-31 (390) are the nine `g.plate` elements, in DOM
  order 9 → 1 (bottom to top), each drawing a 2px blue rectangle around a 326×153 box. `document.activeElement.tabIndex`
  reports -1, yet sequential navigation lands on them: Blink treats SVG elements with focus-event listeners as
  focusable. Enter does nothing; Space scrolls the page. Their computed name is the hidden `.name`/`.sub` text plus the
  balloon digit ("9 V8 15.7JavaScript · ICU · Temporal"). Firefox and Safari do not do this, so the behaviour differs
  by engine.
- **Impact**: A keyboard user crosses nine unlabelled stops that look actionable and do nothing, between the spec
  section and the grid that already offers the real links. A screen reader announces nine nameless groups.
  On the page whose reader is likely to be an accessibility-literate engineer (Crane ships an accessibility tree),
  this is the kind of defect that gets noticed.
- **WCAG/Standard**: 2.4.3 Focus Order, 4.1.2 Name, Role, Value.
- **Recommendation**: Keep the plates pointer-only and decorative to AT: drop the `focusin`/`focusout` listeners on
  plates (keep them on the cells, where they already lift the matching plate: verified, focusing a cell link sets
  `.plate.is-active`), or listen on the `.drawing` figure and resolve the plate from `event.target`. If plates must be
  keyboard targets, make each an `<a href="#part-N">` with an `aria-label` and give the cells ids. Either way the
  drawing's group should not expose nine stray children.
- **Suggested command**: `$impeccable harden`

**[P1-2] V8 cell (part 9) fails contrast in its active state; the `--eng-*` ramp is inverted**
- **Location**: line 44 (`--eng-tint: oklch(0.62 0.025 262)`, `--eng-mid: 0.52`, `--eng-shade: 0.46`); applied by
  `.pc.is-active { background: var(--c-tint) }` (line 337) and `.pc.is-active p { color: var(--ink) }` (line 338).
- **Category**: Accessibility / Theming
- **Measured** (screenshot confirmed: light grey cell with pale text): `--ink` on `--eng-tint` **2.90:1**,
  `--blue` links on it **1.77:1**, `--ink-2` 1.56:1. The other four tints pass comfortably (ink 8.05-9.82:1, links
  4.92-6.00:1). Every other group's ramp runs tint (L 0.33-0.38) < mid < shade; eng runs tint 0.62 > mid > shade,
  so it looks carried over from the light theme.
- **Impact**: The state is reached by hover and by keyboard focus on "Web IDL" / "WPT webidl/", so the keyboard user
  lands on a cell they cannot read. It also lights the V8 plate top in a pale grey that breaks the dark drawing.
- **WCAG/Standard**: 1.4.3 Contrast (Minimum).
- **Recommendation**: Rebuild the eng ramp in the dark pattern, e.g. `--eng-tint: oklch(0.34 0.012 262)`,
  `--eng-mid: oklch(0.42 0.016 262)`, `--eng-shade: oklch(0.48 0.02 262)`; re-measure ink ≥ 7:1 and links ≥ 4.5:1 on
  all five tints. Add the five tint pairs to whatever contrast check guards the tokens.
- **Suggested command**: `$impeccable harden`

**[P1-3] 200% text: the header clips its CTA, the skip link shows, and nowrap figures overflow**
- **Location**: `.top .wrap { height: var(--header-h) }` (line 100, fixed 60px) with a non-wrapping `.nav` (line
  103); `html { overflow-x: clip }` (line 64); `.skip { top: -60px }` (line 89); `.duo .num { white-space: nowrap }`
  (line 277); `:not(pre) > code { white-space: nowrap }` (line 83); `.seg .t` at ≤640px (line 235).
- **Category**: Responsive / Accessibility
- **Measured** at 390px with text at 200%: `.nav` right edge 454px in a 390px viewport; "Get started" (`a.cta`) spans
  330-454px and is cut off, and `overflow-x: clip` makes the overflow unreachable instead of scrollable; the 60px
  header is taller than its box so nav text spills below the rule; the skip link (taller than 60px at 200%) shows as
  a bar at the top of every screen; the h1's "browser," is cut at the right edge; the "Zig/C" tab label runs to 399px
  and the MCP/CDP/Zig tab buttons overflow their 88px cells; `~/.local/bin/crane-nightly` in the closing paragraph
  overflows to 472px. At **1280px** with 200% text, "196–350%" and its label run to 1353px, outside the proof strip
  and the viewport. At normal text size, none of this happens: 0 overflowing elements at 320, 390, 768, 1024, 1280 and
  1440 px.
- **Impact**: A reader who enlarges text (common among the engineers this site wants) loses the primary nav CTA
  on mobile and sees a clipped headline and figure; the memory/time cell, the page's honesty about speed, is the one
  that breaks.
- **WCAG/Standard**: 1.4.4 Resize Text, 1.4.10 Reflow.
- **Recommendation**: Let the header grow (`min-height` instead of `height`, and let `.nav` wrap or collapse the
  text links below a container width); hide the skip link with the `.vh` pattern or `transform: translateY(-100%)`
  so it never peeks; drop `nowrap` on `.duo .num` (or stack `.duo` to one column when the cell is narrow, with a
  container query); allow `code` to break at `/` (`overflow-wrap: anywhere`) inside running text; replace
  `overflow-x: clip` on `html` with fixes at the source so overflow is visible during development rather than hidden.
- **Suggested command**: `$impeccable adapt`

### P2 Minor

**[P2-4] Copy announces nothing to assistive technology; the fallback hint is wrong on macOS**
- **Location**: script lines 1086-1100; buttons at lines 537, 598, 628, 632, 662, 666, 688, 692, 1054.
- **Category**: Accessibility
- **Measured**: Enter on the hero Copy put exactly the two README lines on the clipboard and changed the visible
  label to "Copied", but the button keeps `aria-label="Copy the install commands"` and there is no `aria-live` or
  `role="status"` anywhere on the page. When the clipboard is unavailable the text reads "Selected: press Ctrl-C",
  which is the wrong key on a Mac (the installer's main platform).
- **Impact**: A screen-reader user gets no confirmation that the one-liner was copied, the action this page most
  wants them to take.
- **WCAG/Standard**: 4.1.3 Status Messages.
- **Recommendation**: Add one visually hidden `<span role="status" aria-live="polite">` and write "Copied" (or the
  fallback text) into it; pick "Cmd-C" or "Ctrl-C" from `navigator.platform`/`userAgentData`.
- **Suggested command**: `$impeccable harden`

**[P2-5] DESIGN.md documents the retired light theme**
- **Location**: `/Users/bcardarella/projects/crane-www/DESIGN.md` (front matter: `paper: "#f7f8f9"`, `ink: "#1a1b1e"`,
  description "drawn as an exploded service-manual view ... on a framed drawing sheet").
- **Category**: Theming / Implementation Integrity
- **Measured**: every palette and type-ramp advisory from `impeccable detect` on this page comes from that mismatch.
  PRODUCT.md (2026-12-04) retires the Exploded View identity and sets a dark ground.
- **Impact**: Agents and the detector treat the light sheet as the source of truth, so correct dark-theme code gets
  flagged as drift and real drift gets lost in the noise. When this mock becomes `index.html`, the system document
  should describe it.
- **Recommendation**: Regenerate DESIGN.md (and `.impeccable/design.json`) from this page's `:root` tokens, type
  scale and components once the design pass settles.
- **Suggested command**: `$impeccable document`

**[P2-6] Root-absolute paths tie the page to a domain root**
- **Location**: lines 9-11, 14-19 (`/favicon.svg`, `/assets/fonts/...`), 504, 515, 544, 570, 1009-1037
  (`/assets/weekly/...`), 1059, 1074 (`/get-started/...`), `href="/"` on the brand.
- **Category**: Implementation Integrity
- **Impact**: PRODUCT.md leaves the deploy target open and names GitHub Pages. A project page there
  (`crane-casa.github.io/crane-www/`) would lose its fonts, covers, favicon and every Get started link. A custom domain
  or an org root works.
- **Recommendation**: Decide the host before the port, or use document-relative URLs (`assets/...`,
  `get-started/`) so either works.
- **Suggested command**: `$impeccable harden`

### P3 Polish

**[P3-7] A few colours bypass the tokens**
- **Location**: `#0e0f11` (`.media`, line 427); `rgba(22,23,26,.88)`, `rgba(232,230,224,.28/.22)` (`.play`, lines
  430-431); `rgba(22,23,26,.25)` (line 440); `#fff` (`.btn.primary:hover`, line 459); `stroke="#16171a"` on the mark's
  middle plate (lines 505, 527, 1071).
- **Category**: Theming
- **Impact**: None today; they will silently disagree with `--paper`/`--ink` if those change. The mark's hard-coded
  stroke is the riskiest, because it fakes a gap in the logo by painting the ground colour.
- **Recommendation**: Express them as `color-mix()` of `--paper`/`--ink`, and give the mark's gap
  `stroke: var(--paper)` via a class.
- **Suggested command**: `$impeccable polish`

**[P3-8] Small load-order gains: an eager cover below the fold, mono font not preloaded**
- **Location**: line 1009 (`ep06.webp`, `loading="eager"`); lines 10-11 (preloads).
- **Category**: Performance
- **Measured**: 551 KB over 12 requests after a full scroll: HTML 100 KB (24 KB gzipped; 40 KB of it CSS, 12 KB the
  exploded SVG), fonts 215 KB (Archivo 90 KB, Source Serif 51 KB, Serif italic 52 KB, Source Code Pro 22 KB; no
  latin-ext file needed), covers 235 KB (six 960×540 WebP, 33-58 KB). Weekly sits about 5,000 px down, yet ep06 loads
  with the first paint. Source Code Pro renders the install one-liner above the fold but is not preloaded, so the
  hero's most important line swaps fonts.
- **Recommendation**: `loading="lazy"` on ep06; preload `source-code-pro-latin.woff2` in place of the italic face if
  one preload must go. Optionally add a 640w `srcset` for the five small covers (shown at 358-384 px).
- **Suggested command**: `$impeccable optimize`

**[P3-9] Many targets are below 44 px (all pass the 24 px AA rule)**
- **Location**: `.pc .refs a` (22 px tall, lines 906-946), footer links (16 px, lines 1074-1076), `.run a` "Read the
  run" (22 px), `.spec-tag a.label` (20 px), figcaption "Crane Weekly" (14 px, line 560).
- **Category**: Responsive
- **Measured**: at 390px, 46 of 69 targets are under 44 px tall; 37 are under 24 px, and every one passes WCAG 2.5.8
  by the spacing exception (no 24 px circle overlaps a neighbour).
- **Impact**: Fiddly on phones, especially the paired refs in each parts cell; not a conformance failure.
- **Recommendation**: Add vertical padding to `.pc .refs a`, `.run a` and footer list links (e.g. `padding-block: 8px`
  with matching negative margins) so they reach about 40 px without changing the layout.
- **Suggested command**: `$impeccable adapt`

**[P3-10] The video placeholder adds a heading for content that does not exist yet**
- **Location**: line 555 (`<h2>Crane, in one video</h2>` inside `.slot`).
- **Category**: Accessibility
- **Impact**: The heading outline runs h1 → "Crane, in one video" → "Four ways to use it", so a screen-reader user
  browsing by heading meets a section that is only a "coming soon" card. Once `data-youtube` is set the script
  removes it, so this lasts only until the video ships.
- **Recommendation**: Make the slot title a `<p>` (styled the same) and label the figure with the iframe's title
  when the video lands.
- **Suggested command**: `$impeccable clarify`

## Patterns & Systemic Issues

- **The dark conversion is incomplete at the edges, not at the core.** The `--eng-*` ramp, DESIGN.md and the
  detector's palette all still carry the light theme. One pass that re-derives every ramp in the dark pattern and
  regenerates DESIGN.md closes all three.
- **Fixed geometry where text lives.** A 60px header height, `nowrap` on figures and inline code, and
  `overflow-x: clip` on `html` all hold at default text size and fail together once text grows. `overflow-x: clip`
  hides the symptom from anyone checking with a horizontal scrollbar.
- **Interaction wired to the drawing rather than through it.** Plate listeners give Chrome keyboard stops the design
  never intended. Keyboard access already exists through the cells, so the fix is to remove, not add.

## Positive Findings

- **Text contrast is strong everywhere else.** Lowest default text pair: 6.25:1 (`--ink-2` on `--blue-wash` in the
  selected tab). Muted text `--ink-2` on paper: 7.72:1; links: 8.78:1; code comments on `--raised`: 7.1:1+; the
  focus ring (`--blue`) reaches 7.1-8.8:1 on every surface.
- **The tablist is textbook**: role/`aria-selected`/`aria-controls` added by script, roving `tabindex`, Arrow keys
  wrap, Home/End work, Tab goes to the panel (`tabindex=0`) and then into it, and `#use-mcp` deep links select the
  tab. Hidden panels stay in the grid with `visibility: hidden` at ≥900 px, so switching tabs never shifts the layout.
- **The no-JS page is complete**: all four recipes render in order with "CLI"/"MCP"/"CDP"/"Zig/C" tags, the tab strip
  and Copy buttons are hidden, and episodes fall back to YouTube links.
- **Episode playback works by keyboard and touch**: Enter or tap swaps the cover for a privacy-enhanced
  `youtube-nocookie` iframe, moves focus into it, and titles it ("Episode 5: Unblocked"); modifier-clicks still
  open YouTube.
- **Reduced motion is honoured with state intact**: the mark's settle animation is gated on `no-preference`, scroll
  goes to `auto`, and the plate lift still happens instantly (no information lost).
- **Landmarks and headings are clean**: banner, labelled nav, main, contentinfo, sections named by their headings,
  one h1, no skipped levels; a skip link; the meter is a labelled `role="img"`; the drawing has a full `<title>`.
- **Lean and dependency-free**: no framework, no third-party request until a video is played, 24 KB of gzipped HTML,
  zero console errors, and no horizontal overflow at 320-1440 px.
- **The content is checked, not decorative**: every figure is dated and linked to a live run page, and every snippet
  matches the README.

## Recommended Actions

1. **[P1] `$impeccable harden`**: remove plate `focusin`/`focusout` listeners (or delegate from the figure) so
   the nine SVG plates leave the Tab order; rebuild `--eng-tint/-mid/-shade` in the dark pattern and re-measure
   all five tints; add a polite status region for Copy with a platform-correct fallback; settle relative vs
   root-absolute URLs for the chosen host.
2. **[P1] `$impeccable adapt`**: let the header grow and wrap at large text, hide the skip link fully, drop `nowrap`
   on `.duo .num` and inline `code`, check the tab strip at 200%, retire `overflow-x: clip` on `html`; pad the
   refs, "Read the run" and footer links toward 40 px.
3. **[P2] `$impeccable document`**: regenerate DESIGN.md and `.impeccable/design.json` from this page so the
   detector and future agents check against the dark system.
4. **[P3] `$impeccable optimize`**: lazy-load ep06, preload the mono face used by the install line, optional 640w
   srcset for the small covers.
5. **[P3] `$impeccable clarify`**: demote the video placeholder's `h2` until the video exists.
6. **[P3] `$impeccable polish`**: fold the remaining literal colours into tokens, including the mark's gap stroke;
   final pass after the fixes above.

You can ask me to run these one at a time, all at once, or in any order you prefer.

Re-run `$impeccable audit` after fixes to see your score improve.
