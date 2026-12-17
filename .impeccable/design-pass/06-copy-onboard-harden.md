# 06 · Copy, first run, states and components

Target: `.impeccable/mocks/proto2/paths/index.html` (the "Four paths" mockup). Line numbers refer to that file.
Lenses: clarify (every visible string), onboard (land -> install -> `crane-nightly --version` -> first real use, per
path), harden (no JS, failed embeds, copy failure, unpublished video, long content, dates and numbers), and a
per-component state review.

Checked against: `crane/README.md` (current), `crane/docs/roadmap.toml` (last changed 2026-12-01, d186db350), the
published results pages (fetched 2026-12-04: WPT generation 242, MCP 98/112 with 40/6/8/10/2 tools, frameworks
19,672/19,692 vs Chrome 19,792/19,804, performance round 13: all figures on the page match), the live DOM Standard,
Crane's `src/dom/mutation.zig` at the cited commit, `get-started/index.html`, and the episode post copy in
`~/projects/crane_explainer/videos/crane-weekly-0N-*/posts.md`. Screens: 1440x900 and 390x844, `?still`.

Note on `reference/component-review.md`: that reference is the comp-and-plate approval checkpoint for raster-led
builds and does not apply to a hand-coded page with no plates. Section 5 applies its intent instead: each component
judged on its own, with its states.

Overall: the copy is already close to Crane's voice (named specs, dated figures, "Crane is slower today" said plainly).
The serious problems are not tone but first-run truth: every path hands the visitor to a stale Get started page, two of
the four paths omit the step most likely to fail, and the one section whose job is spec fidelity quotes a section number
and step text the live spec no longer has.

---

## 1. Findings, ranked

### P0

**O1 · Every path ends on a Get started page that contradicts the home page**
- Where: `.nav .cta` (l.515), `.hero-meta a[href="/get-started/"]` (l.544), `.paths .head p` (l.570), every
  `.panel .more` (l.594, 624, 658, 684), `.closing .btn.primary` (l.1062), footer "Use" column (l.1074).
- What: `get-started/index.html` contains no `crane-nightly` and no installer. It still says "Download a nightly",
  "Run crane", and `executablePath: "/path/to/crane"`. A visitor who installs with the hero line, then follows "Switches
  and output", is told to run a binary name they do not have. The hero's "Options, and what next" lands on a page with
  no installer options at all (`--version`, `--list`, `--rollback`, `--uninstall`, `--modify-path`).
- Why: principle 4 ("every evaluator leaves with a next step that works today"). This is the exact moment the visitor
  commits; a contradiction here undoes the credibility the proof strip earned.
- Fix: do not ship the home page before Get started is rewritten around the installer and `crane-nightly` (sections:
  Install and its options, PATH and macOS notes, Run, Connect an agent, Playwright and Puppeteer, Embed, Limits, Build
  from source, Report a bug). If the home page must ship first, point each `.more` at the matching README anchor
  (`#install-a-nightly`, `#the-crane-cli`, `#mcp-for-ai-agents`, `#playwright-and-puppeteer`, `#embedding-crane-lib`)
  and drop "each ends on Get started" from l.570.

### P1

**O2 · The install box's second line is the likeliest first failure, and nothing says what to do**
- Where: hero `.install` (l.533-540), closing `.install` (l.1050-1058), closing `p` (l.1049).
- What: the copy button copies both lines. If `~/.local/bin` is not on PATH (the default on stock macOS and many Linux
  images), line 2 prints `command not found` immediately after a successful install. The installer prints the line to
  add, but the page never says so, nor what success looks like.
- Fix (copy):
  - Under the hero box, replace the meta row's middle link with one sentence:
    "`crane-nightly: command not found`? The installer printed the line that adds `~/.local/bin` to your PATH; or
    rerun it with `bash -s -- --modify-path`."
  - Show success: render line 2 as `crane-nightly --version` followed by a dim comment
    `# prints the nightly's date and commit` (comment not included in `data-copy`). Do not hard-code a date: nightlies
    are deleted after three days (README: "the last three kept").
  - Closing paragraph (l.1049), final copy: "The installer picks the newest nightly for your machine, checks it against
    the nightly's SHA-256 sums, unpacks it into `~/.crane/nightly/` and links `~/.local/bin/crane-nightly`. If that
    directory is not on your PATH, it prints the line to add." (Drops "It never touches a release's `crane`": there is no
    release, so the sentence raises a question it does not answer.)

**O3 · The generic MCP config will fail in most desktop clients**
- Where: MCP panel, second `.code` box (l.631-641) and its `data-copy`.
- What: `"command": "crane-nightly"` relies on the client searching the user's shell PATH. The README says plainly:
  "A client that does not search your PATH needs the binary's absolute path", and its own `mcpServers` example uses the
  absolute path. GUI apps on macOS do not inherit `~/.zshrc`.
- Fix: box head "mcpServers JSON · Cursor and most clients"; command
  `"/Users/<you>/.local/bin/crane-nightly"`; one line under the box: "Desktop clients do not read your shell's PATH:
  give the full path. `command -v crane-nightly` prints it." Keep the Claude Code line as is (it runs from your shell).
  Link "Codex, Cursor and VS Code" to the Get started agents section.

**O4 · The Zig/C path hides the two requirements that stop a first build**
- Where: Zig panel (l.673-704).
- What: (a) `build.zig` refuses every Zig except `0.17.1-dev+77c319a0f0` (0.17.0 included); a visitor on a release Zig
  fails at the first `zig build` with no hint from this page. (b) The V8 archive is mentioned but not where to get it.
  (c) The `main.zig` box is an excerpt: `allocator` is undeclared and nothing prints, yet "Output: `ran 42`" sits
  beside it and the section head promises "a full recipe". (d) `build.zig`'s dependency lines are missing.
- Fix (final copy):
  - Panel paragraph: "Crane is a Zig package with a thread-safe C ABI (`libcrane.a` and `crane.h`). It builds with one
    Zig only, `0.17.1-dev+77c319a0f0`, and links V8 15.7.112.43, which is not in the package: unpack a prebuilt archive
    from the `v8-prebuilt-15.7.112.43` release and point `-Dv8-dir` at it."
  - Add a "Needs" row first in the `dl`: "Zig `0.17.1-dev+77c319a0f0` exactly, and an unpacked V8 15.7.112.43 archive."
  - Box label `main.zig` -> `main.zig · excerpt`; Output row: "`ran 42`, printed by the complete program in
    `examples/zig-consumer/`."
  - Open question for the user: does the nightly archive's `lib/libcrane.a` link on its own (V8 included)? If yes, the C
    path is "install, then link `~/.crane/nightly/<tag>/lib/libcrane.a`", far shorter, and should say so. Do not
    claim it until confirmed.

**C1 · The spec section cites a section number and step text the DOM Standard no longer has**
- Where: `.spec-tag` first link (l.777), step 1 (l.785).
- What: the page says "DOM Standard § 4.2.5 · pre-insert" and quotes step 1 as "Ensure pre-insertion validity of
  *node* into *parent* before *child*." The live standard (fetched 2026-12-04) has pre-insert under **§ 4.2.3 Mutation
  algorithms**, and step 1 now reads "Ensure pre-insert validity given *node*, *parent*, *child*, and « »." (Crane's
  source comment carries the older number and wording too.) The link goes to the live spec, so a spec-minded visitor
  who clicks sees both differences at once, on the section built to prove fidelity.
- Fix, either:
  - (a) Quote the live text and number, and say why the code comment differs. Tag: "DOM Standard § 4.2.3 ·
    pre-insert". Step 1: "Ensure pre-insert validity given *node*, *parent*, *child*, and « »." Add to `.spec-foot`:
    "Crane's comment keeps the step's earlier wording, 'pre-insertion validity'; the spec renamed it since." This is the
    evidential choice and costs one sentence.
  - (b) Link the tag to the DOM Standard commit snapshot whose wording matches, labelled with its date.
  - Either way, raise the stale `§4.2.5` comment in Crane's source as a Crane issue; do not fix it from the site.

**C2 · "One binary serves all four ... each one is a full recipe" is not true**
- Where: `.paths .head p` (l.570).
- What: the Zig/C path does not use the binary (it fetches source), and none of the four panels is a full recipe
  (see O4, O6).
- Final copy: "The `crane-nightly` binary serves the first three; the fourth builds Crane into your own program.
  Each panel is enough to start."

### P2

**O5 · Port clashes are not mentioned**
- Where: CLI panel `dl` "Ports" row (l.591); CDP panel paragraph (l.649).
- What: CDP's default 9222 is the port a Playwright or Puppeteer user may already have a debugging Chrome on, and a
  release and a nightly share defaults (README).
- Final copy, "Ports" row: "CDP on `127.0.0.1:9222`, MCP on `127.0.0.1:9223/mcp`. Taken?
  `--remote-debugging-port=0 --mcp-port=0` picks free ones and prints them."

**O6 · The CDP snippets are not runnable as copied, and the launch alternative names the wrong binary**
- Where: CDP panel (l.649, 662-667).
- What: each box copies one line with no `import`; pasted into a file it throws `chromium is not defined`. The README
  shows the import. "Or launch `crane` itself as the browser executable" names the release binary the visitor does
  not have.
- Fix: two-line snippets matching the README (`import { chromium } from "playwright-core";` then the connect line;
  likewise `puppeteer-core`). Paragraph, final copy: "Start `crane-nightly` in one terminal, then connect to
  `127.0.0.1:9222` the way you would connect to Chrome. Or pass the binary as `executablePath`
  (`/Users/<you>/.local/bin/crane-nightly`, a full path)."
- Verify before shipping: roadmap `approx-layout` says "Puppeteer/Playwright actionability waits ... need boxes".
  If `page.click(selector)` waits on a box Crane cannot give, the CDP panel's first natural call fails. Confirm with
  Crane what Playwright's `click` does today and, if it differs, name it in the "Not in 0.1" row ("Playwright's
  actionability waits need boxes: ..."). Do not write this row until it is confirmed.

**C3 · Five date formats, and "today" inside a dated snapshot**
- Where: "3 Dec 2026" (proof, panels), "3 December 2026" / "1 December 2026" / "22 November 2026" (prose),
  "Nov 26 – Dec 3, 2026" (episodes, l.1010-1038), "Sep 19". "today" at l.619 ("built in today"), l.963 ("0 files
  block today"), l.750 ("slower today").
- Why: the site's credibility rule is "every figure dated"; a relative "today" on a static page is wrong the next day.
- Fix: day-month-year everywhere, short in metadata ("3 Dec 2026"), long in prose ("3 December 2026"); episode ranges
  "26 Nov – 3 Dec 2026". Wrap every date in `<time datetime="2026-12-03">`. Replace "today" with the date where a
  figure is meant (l.963: "0 files blocked on 3 December 2026"; l.619: "64 of its 66 as of 3 Dec 2026"). "Crane is
  slower today" may stay: it is a standing statement, dated by its cell's run line.

**C4 · Four identical "Read the run" links**
- Where: `.run a` (l.724, 735, 742, 762).
- Why: identical link text fails out of context (screen-reader link lists, the clarify rule "link text must make
  sense out of context").
- Final copy: "WPT results", "Frameworks results", "MCP parity results", "Performance, round 13".

**C5 · Proof-cell labels that read two ways**
- Where: memory cell (l.747-761), WPT meter key (l.722).
- Final copy:
  - `5–28%` label "of the memory each browser uses"; `196–350%` label "of the time each browser takes".
  - "Crane is slower today." -> "Crane is slower: about 2 to 3.5 times each browser's time."
  - Table head "Beside" -> "Browser".
  - Meter key "8,120 not" -> "8,120 not passing".

**C6 · The frameworks numbers raise a question they do not answer, and "their" is ambiguous in the CDP panel**
- Where: frameworks cell `.note` (l.729); CDP panel "Frameworks" row (l.654).
- What: Crane's total (19,692) is 112 smaller than Chrome's (19,804). The published page explains it: tests that need
  a renderer are not run in Crane (e.g. jQuery: 76 not run, need a renderer). In the CDP panel, "of their own tests"
  reads as Playwright's and Puppeteer's tests.
- Final copy: cell note "of the frameworks' own tests pass in Crane. Chrome runs 112 more: tests that need a renderer
  are not run in Crane." CDP row: "Angular, htmx, jQuery, React, Svelte and Vue run their own tests in Crane: 19,672 of
  19,692 pass; in Chrome, 19,792 of 19,804 (3 Dec 2026)."

**C7 · The 0.2 geometry item is written in the present tense**
- Where: `.approx p` (l.984).
- What: "An emulated layout renderer answers geometry" describes a `todo` item (roadmap: both items `todo`,
  `progress = []`) as if it exists.
- Final copy: "**Approximate geometry.** An emulated layout will answer where elements are and how large; until then
  `clientX` and `clientY` are 0. 171 WPT files wait on it."

**C8 · `crane` and `crane-nightly` are used interchangeably**
- Where: CDP paragraph (l.649), closing `p` (l.1049), footer "Run crane" (l.1074), drawing SVG text `crane` (l.604).
- Rule: the visitor's binary is `crane-nightly` everywhere a command or path appears; "Crane" (capitalised) is the
  project; `crane` appears only in "(a release will be `crane`)" on the CLI panel. Footer: "Run it", "Connect an
  agent" (`#agents`), "Playwright and Puppeteer" (`#automate`), "Embed it". The drawing label may stay `crane` (it
  names the program, not a command).

**H1 · A blocked or failed YouTube embed leaves no way to watch**
- Where: Weekly click handler (l.1182-1191); overview embed (l.1166-1178).
- What: the click replaces the link with an iframe. If `youtube-nocookie.com` is blocked (corporate proxy, privacy
  extension, some regions), the visitor sees an empty black box and the original link is gone.
- Fix: after the swap, keep a text link under the player: "Not playing? Watch on YouTube" (to the episode URL). Same
  for the overview once it has an id. The no-JS state already falls back to the YouTube link; that is acceptable and
  needs no copy.

**H2 · Copy feedback is silent to screen readers and wrong on a Mac**
- Where: copy script (l.1086-1101).
- What: every copy button has an `aria-label`, which overrides the inner "Copied" text, so the state change is never
  announced. The fallback says "Selected: press Ctrl-C" on macOS too.
- Fix: one visually hidden `aria-live="polite"` region; on success "Copied." plus the thing copied ("Copied the install
  commands."); on failure "Could not copy. The text is selected: press ⌘C." (on Mac, detected from
  `navigator.platform`/`userAgentData`) or "... press Ctrl+C." Keep the visible label short: "Copied" / "Press ⌘C".

**H3 · The unpublished video is the largest thing on the page and says the same thing three times**
- Where: `.video` (l.547-561).
- What: a full 16:9 frame (about 585 px tall at 1440) holds "Crane, in one video", a sentence, "Overview video ·
  coming soon", then the caption repeats "Overview · in production". "Coming soon" promises without a date (not the
  voice). On phones the sentence is hidden, leaving a heading and a badge in a large empty box above "Four ways".
- Final copy: slot heading "An overview of Crane"; sentence "What Crane is, what it is for and where it is going, from
  the person building it."; badge "In production"; caption left "Overview video", caption right "Until then: <a>Crane
  Weekly</a>, every week". Script line 1177 then sets caption left to "Overview".
- Decision for the user: while `data-youtube` is empty, the frame could drop to a short band (heading + badge, no 16:9
  box) so "Four ways to use it" rises into the second screen. The placeholder stays, as PRODUCT.md requires; only its
  height changes.

**C9 · Episodes 1-3 have no summary**
- Where: l.1027-1039.
- Final copy (each from that episode's own post copy in `posts.md`, no new claims):
  - Ep 3: "A kept `<div>` went from 2,259 bytes to 368 in four days, and files blocking 0.1 fell from 617 to 325."
  - Ep 2: "Every Browser in Crane's tests got its own virtual clock and a seeded `Math.random`, and 4,497 more Web
    Platform Tests passed."
  - Ep 1: "Since the restart on 19 September, test files passing in full went from 144 to 11,263, and crashing files
    from 284 to 0."
  - (Ep 2's post also claims Crane finished faster than Chrome on one run; leave that out, it contradicts the dated
    performance figure on this page.)

**C10 · The platform line omits the floors that decide whether the installer works**
- Where: `.hero-meta span` (l.542), closing `.plat` (l.1053).
- Final copy: "macOS 13+ or Linux with glibc 2.31+ · arm64 or x86_64 · no Windows build yet". The installer
  "says what it found" on anything else, but a visitor on Alpine or Windows should learn it before pasting.

### P3

- **C11 · Undefined project words for a first-time visitor.** "0.1 worklist", "the 0.1 gate", "blocks", "Generation
  242". Define the gate once, where it first appears (WPT cell, l.720): "**0 files** block 0.1 (a file blocks when it
  crashes, errors, times out or passes no subtest)." Roadmap gate (l.963), final copy: "0.1's test gate: no file on its
  WPT worklist blocks. It has held since 22 November 2026; 0 files blocked on 3 December 2026." Keep "Generation 242":
  it is the results site's own term, and the two sites must match.
- **C12 · Hero meta link "Options, and what next"** (l.544) is vague. Final copy: "Installer options" (to the Get
  started install section). "What next" is the four paths directly below; it needs no link.
- **C13 · The two install boxes differ.** Hero head says "Pre-0.1 · checked against SHA256SUMS", closing says
  "macOS and Linux · arm64 and x86_64". Make both "Nightly of `main` · pre-0.1"; the platform line lives under each box
  (C10), the checksum in the closing sentence.
- **C14 · Parts copy can name the spec instead of "the way browsers do".** Accessibility tree (l.~913): "Roles, names
  and states computed as ARIA, HTML-AAM and accname specify." Event loop: "Task sources, microtasks and timers, run in
  the order HTML's event loop specifies." Pixels refs: "On the 0.2 roadmap", "171 WPT files wait on it". Head
  (l.822): "Point at a part" -> "Hover over or focus a part to find it in the drawing."
- **C15 · Figure caption keeps a drafting word.** l.895 "Crane, exploded: ..." -> "Crane's parts, pulled apart: V8 at
  the base, the protocols on top, and Pixels drawn empty because 0.1 has no layout. The ring marks the code shown
  above." (User history: precision, not drafting costume.)
- **C16 · MCP panel rows.** "Tools: chrome-devtools-mcp's: 64 of its 66 are built in today." -> "64 of
  chrome-devtools-mcp's 66; `list_webmcp_tools` and `execute_webmcp_tool` are still to come." Paragraph "has
  chrome-devtools-mcp's tools" -> "matches chrome-devtools-mcp's tools" (the README's verb). Add the aha step under the
  Claude Code box: "Then restart the client and ask it to open a page."
- **C17 · CDP panel `dt` "A browser"** -> "Your API": "Playwright's and Puppeteer's own API over the Chrome DevTools
  Protocol, with the live DOM in full."
- **C18 · Path tabs lose their meaning on phones.** At <=640px `.d` and `.p` are hidden, leaving "CLI MCP CDP Zig/C".
  An evaluator who does not know "CDP" learns it only after tapping. Keep `.d` at a smaller size, or add the short
  words under the acronyms: "Shell", "AI agent", "Playwright", "Embed".
- **C19 · The curl line breaks inside `crane-casa` on phones** (390 px: "zig-" / "whatwg"). Someone retyping reads a
  hyphenated wrap. Wrap each URL segment in a `nowrap` span (keep the existing `<wbr>` between them); do not use a
  non-breaking hyphen, which would break select-and-copy.
- **C20 · The CLI box shows three lines and copies one.** The button copies `crane-nightly https://example.com` while
  `crane-nightly` and `--help` are shown too. Put the copied line first, or label the button "Copy line 2". Low cost
  either way.
- **H4 · Never show or link a specific nightly tag.** The page fetches nothing today, which is right. If a "latest
  nightly" label is added, bake it at deploy time and link to the Releases page, not to a tag: tags are deleted after
  three nightlies, and the unauthenticated GitHub API allows 60 requests an hour per address, so a live fetch would
  fail for visitors behind shared NAT. Fallback text if ever fetched: "the newest nightly" (no date).
- **H5 · Numbers and locale.** Figures are hard-coded with en-GB/en-US separators under `lang="en"`; fine for an
  English-only site. If figures are ever generated, format with `Intl.NumberFormat("en")` and `Intl.DateTimeFormat("en-GB",
  {day:"numeric",month:"short",year:"numeric"})` so the format stays the one chosen in C3.
- **H6 · Long content holds.** Long headings balance, tab labels fit at 390, the proof numbers fit their cells at
  every width checked; MCP at "106 / 120" (the README's newer run) or a seven-digit WPT total will still fit. Episode
  titles are short; a 60-character title wraps cleanly under `text-wrap: balance`. No action.

---

## 2. First run, per path

Aha moment for an evaluator: "it ran on my machine and did the thing I came for". Steps from landing, with the step
most likely to fail:

| Path | Steps today | Weakest step | Fixed by |
|---|---|---|---|
| Install | paste 1 line -> `crane-nightly --version` | PATH not set: "command not found" | O2 |
| CLI | + `crane-nightly https://example.com` | port 9222 taken | O5 |
| MCP | + `claude mcp add ...` or a JSON config -> restart client -> ask it to open a page | bare command name in a desktop client; no "now ask it to..." | O3, C16 |
| CDP | + daemon in one terminal -> `npm i playwright-core` -> script -> first call | snippet lacks import; first `click` may need a box | O6 |
| Zig/C | pinned Zig -> V8 archive -> `zig fetch` -> `build.zig` -> program | wrong Zig is refused; V8 location not given | O4 |

macOS quarantine: not a risk on the curl path (README: files `curl` fetches are not quarantined). It belongs on Get
started under a manual-download heading, with the README's `xattr -dr com.apple.quarantine ...` line, and not on the
home page.

---

## 3. States

| State | Today | Verdict |
|---|---|---|
| No JS | `.no-js`: tabs hidden, all four panels stacked with their tags, copy buttons hidden, Weekly links open YouTube | Good. Nothing to add. |
| Nightly tag API failure | Not applicable: nothing is fetched | Keep it that way (H4) |
| Overview video not published | 16:9 placeholder, repeated copy | H3 |
| YouTube blocked / embed fails | Empty iframe, link removed | H1 |
| Missing cover | `alt=""` inside a labelled link; `.media` background `#0e0f11` with the play button still drawn | Acceptable: the label and play control survive. All six covers present today. |
| Copy success / failure | Visual only; "Ctrl-C" on Mac | H2 |
| Long content | Holds | H6 |
| Dates and numbers | Mixed formats, relative "today" | C3, H5 |
| Hash deep link to a tab (`#use-mcp`) | Selects the tab and scrolls to the section | Good |

---

## 4. Terminology glossary (use one word per concept)

- **Crane**: the project. **`crane-nightly`**: the binary a visitor installs. **`crane`**: a future release's binary,
  named only to explain the difference.
- **nightly**: a pre-release build of `main` (not "nightly build", "nightly release" and "pre-release" in turn).
- **results**: the published pages; a **run** produces them; WPT runs are **generations**, performance runs are
  **rounds** (the results site's own words).
- **Web Platform Tests** spelled out once per section, then **WPT**.
- **blocks / blocking file**: defined once (C11).
- **MCP endpoint**, **bearer token**, **daemon**: as the README uses them.

---

## 5. Components

- **Install box** (`.install`): head, two prompt lines, Copy. States: default, copied, copy failed, no JS (button
  hidden, text selectable; `$` prompts are `::before` so they never enter a selection). Gaps: no success example,
  no PATH recovery (O2), two boxes disagree (C13), phone wrap (C19), silent copy (H2).
- **Path switcher** (`.seg` + `.panels`): proper tablist, arrow/Home/End, hash selection, no-JS fallback. Gaps:
  inaccurate intro (C2), phone labels (C18), each panel's missing step (O3-O6).
- **Proof cell** (`.cell`): title, number, note, scope line, method, dated run link. The strongest component on the
  page. Gaps: link text (C4), label ambiguity (C5), unexplained denominator (C6).
- **Spec row** (`.step`): spec step beside the code, hover links both. Gap: stale section number and step text (C1).
  On phones the code column header is hidden and each code block follows its step with a dashed rule: works.
- **Part cell + drawing** (`.pc`, `.plate`): hover and focus lift both; a plate click focuses the cell's first link.
  Absent part reads as absent in shape, colour and a "Not in 0.1" tag (not colour alone). Gaps: C14, C15. On touch, a
  tap lifts but nothing explains it; the head copy fix (C14) covers that.
- **Roadmap item** (`.items li`): status dot + "In progress:" text, so the state is not carried by the dot alone;
  legend present. Gaps: C7, C11, C3 ("today").
- **Episode card** (`.ep`): cover, play control, number, dates, title, summary. Gaps: C9 (three cards without
  summary), H1 (blocked embed), C3 (date format).
- **Video slot** (`.video`): placeholder and future embed. Gaps: H3, H1.
- **Closing band** (`.closing`): heading, sentence, install box, three buttons. Gaps: O2 (sentence), C13; buttons are
  clear ("Get started", "Read the results", "crane-casa/crane") once O1 is fixed.
- **Nav** (`.top`): Install, Use, Results, Roadmap, Weekly, GitHub, Get started; phones keep Install, GitHub icon and
  Get started. "Use" is the one vague label: "Use it" (matches "Four ways to use it"). Footer columns: C8.

---

## 6. Every string to change (final copy)

| Where | Now | Final |
|---|---|---|
| l.536 `.plat` (hero) | Pre-0.1 · checked against SHA256SUMS | Nightly of `main` · pre-0.1 |
| l.539 line 2 | `crane-nightly --version` | `crane-nightly --version` + dim `# prints the nightly's date and commit` |
| l.542 | macOS and Linux · arm64 and x86_64 | macOS 13+ or Linux with glibc 2.31+ · arm64 or x86_64 · no Windows build yet |
| l.544 | Options, and what next | Installer options |
| new, under hero box | - | `crane-nightly: command not found`? The installer printed the line that adds `~/.local/bin` to your PATH; or rerun it with `bash -s -- --modify-path`. |
| l.555 | Crane, in one video | An overview of Crane |
| l.556 | What Crane is and where it is going, from the person building it. | What Crane is, what it is for and where it is going, from the person building it. |
| l.557 | Overview video · coming soon | In production |
| l.560 | Overview · in production / Weekly progress: Crane Weekly | Overview video / Until then: Crane Weekly, every week |
| l.510 nav | Use | Use it |
| l.570 | One binary serves all four. Pick yours: each one is a full recipe, and each ends on Get started. | The `crane-nightly` binary serves the first three; the fourth builds Crane into your own program. Each panel is enough to start. |
| l.591 | CDP on ..., MCP on .... | CDP on `127.0.0.1:9222`, MCP on `127.0.0.1:9223/mcp`. Taken? `--remote-debugging-port=0 --mcp-port=0` picks free ones and prints them. |
| l.615 | Crane's MCP server has chrome-devtools-mcp's tools, ... | Crane's MCP server matches chrome-devtools-mcp's tools, in the browser's own process: no Node, no separate Chrome. Add it to Claude Code, or to any client that reads an `mcpServers` config. |
| l.619 | chrome-devtools-mcp's: 64 of its 66 are built in today. | 64 of chrome-devtools-mcp's 66; `list_webmcp_tools` and `execute_webmcp_tool` are still to come (3 Dec 2026). |
| new, after l.629 | - | Then restart the client and ask it to open a page. |
| l.632 box head | any MCP client · mcpServers | mcpServers JSON · Cursor and most clients |
| l.636 + data-copy | `"command": "crane-nightly"` | `"command": "/Users/<you>/.local/bin/crane-nightly"` |
| new, after l.641 | - | Desktop clients do not read your shell's PATH: give the full path. `command -v crane-nightly` prints it. |
| l.649 | Start `crane-nightly`, then connect ... Or launch `crane` itself as the browser executable. | Start `crane-nightly` in one terminal, then connect to `127.0.0.1:9222` the way you would connect to Chrome. Or pass the binary as `executablePath` (`/Users/<you>/.local/bin/crane-nightly`, a full path). |
| l.653 | dt "A browser" | dt "Your API": Playwright's and Puppeteer's own API over the Chrome DevTools Protocol, with the live DOM in full. |
| l.654 | 19,672 of 19,692 of their own tests pass; Chrome passes ... | Angular, htmx, jQuery, React, Svelte and Vue run their own tests in Crane: 19,672 of 19,692 pass; in Chrome, 19,792 of 19,804 (3 Dec 2026). |
| l.663, 667 | one-line snippets | add the `import` line from the README to each (code and `data-copy`) |
| l.676 | Crane is a Zig package ... point `-Dv8-dir` at an unpacked V8 15.7.112.43 archive. | Crane is a Zig package with a thread-safe C ABI (`libcrane.a` and `crane.h`). It builds with one Zig only, `0.17.1-dev+77c319a0f0`, and links V8 15.7.112.43, which is not in the package: unpack a prebuilt archive from the `v8-prebuilt-15.7.112.43` release and point `-Dv8-dir` at it. |
| new, first dl row | - | Needs: Zig `0.17.1-dev+77c319a0f0` exactly, and an unpacked V8 15.7.112.43 archive. |
| l.680 | `ran 42`: the complete consumer in examples/zig-consumer/ prints it. | `ran 42`, printed by the complete program in `examples/zig-consumer/`. |
| l.692 box label | main.zig | main.zig · excerpt |
| l.720 | ... **0 files** block the 0.1 gate. | ... **0 files** block 0.1 (a file blocks when it crashes, errors, times out or passes no subtest). |
| l.722 | 8,120 not | 8,120 not passing |
| l.724/735/742/762 | Read the run (x4) | WPT results / Frameworks results / MCP parity results / Performance, round 13 |
| l.729 | passing in Crane, beside Chrome on the same suites. | of the frameworks' own tests pass in Crane. Chrome runs 112 more: tests that need a renderer are not run in Crane. |
| l.747 | of each browser's memory | of the memory each browser uses |
| l.748 | of each browser's time | of the time each browser takes |
| l.750 | Crane is slower today. | Crane is slower: about 2 to 3.5 times each browser's time. |
| l.752 | Beside | Browser |
| l.777 | DOM Standard § 4.2.5 · pre-insert | DOM Standard § 4.2.3 · pre-insert |
| l.785 | Ensure pre-insertion validity of *node* into *parent* before *child*. | Ensure pre-insert validity given *node*, *parent*, *child*, and « ». |
| `.spec-foot`, new | - | Crane's comment keeps the step's earlier wording, "pre-insertion validity"; the spec renamed it since. |
| l.822 | Point at a part to find it in the drawing. | Hover over or focus a part to find it in the drawing. |
| l.895 | Crane, exploded: V8 at the base, the protocols on top, and Pixels drawn empty. | Crane's parts, pulled apart: V8 at the base, the protocols on top, and Pixels drawn empty because 0.1 has no layout. |
| l.906 refs | Roadmap: 0.2 / 171 WPT files wait | On the 0.2 roadmap / 171 WPT files wait on it |
| Accessibility tree `p` | Roles, names and states computed the way browsers compute them. | Roles, names and states computed as ARIA, HTML-AAM and accname specify. |
| Event loop `p` | ... run in the order a browser runs them. | ... run in the order HTML's event loop specifies. |
| l.963 | The gate: no WPT file on the 0.1 worklist blocks. It has held since 22 November 2026; **0 files** block today. | 0.1's test gate: no file on its WPT worklist blocks. It has held since 22 November 2026; **0 files** blocked on 3 December 2026. |
| l.984 | **The pixels, approximately.** An emulated layout renderer answers geometry; today `clientX` and `clientY` are 0. 171 WPT files wait on it. | **Approximate geometry.** An emulated layout will answer where elements are and how large; until then `clientX` and `clientY` are 0. 171 WPT files wait on it. |
| l.1010-1038 | Nov 26 – Dec 3, 2026 (etc.) | 26 Nov – 3 Dec 2026; 19 – 26 Nov 2026; 12 – 19 Nov 2026; 5 – 12 Nov 2026; 29 Oct – 5 Nov 2026; 19 Sep – 29 Oct 2026 |
| Ep 3, 2, 1 summaries | none | see C9 |
| after an episode plays | - | Not playing? Watch on YouTube |
| l.1049 | The installer picks the newest nightly ... It never touches a release's `crane`. | The installer picks the newest nightly for your machine, checks it against the nightly's SHA-256 sums, unpacks it into `~/.crane/nightly/` and links `~/.local/bin/crane-nightly`. If that directory is not on your PATH, it prints the line to add. |
| l.1053 `.plat` (closing) | macOS and Linux · arm64 and x86_64 | Nightly of `main` · pre-0.1 |
| l.1074 footer | Get started / Run crane / Embed it | Get started / Run it / Connect an agent / Playwright and Puppeteer / Embed it |
| l.1096 copy fallback | Selected: press Ctrl-C | Press ⌘C (Mac) / Press Ctrl+C; live region: "Could not copy. The text is selected: press ⌘C." |
| copy success (live region) | - | Copied the install commands. (or the button's object) |

Unchanged and good as written: the title and meta description, the h1 and lede, "Four ways to use it", tab titles
and their short lines, "What you get back", "Measured in public, every run" and its paragraph, every proof-cell scope
and method line, "Written from the spec, step by step" and its paragraph, both spec-foot paragraphs, "What is
inside", the roadmap headings and items, "Crane Weekly" and its paragraph, "Install it in one line.", the closing
buttons, the footer paragraph.

## 7. Open questions for the user

1. Does the nightly's `lib/libcrane.a` link without a separate V8 (O4)? If yes, the C path shortens to install + link.
2. What does Playwright's `page.click(selector)` do in Crane today (O6)?
3. C1: quote the live DOM Standard and note the wording change (recommended), or pin a dated spec snapshot?
4. H3: may the empty overview frame shrink to a short band until the video exists?
