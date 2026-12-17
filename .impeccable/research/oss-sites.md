# Comparative research: browser-engine and OSS project sites

Taken 2026-12-04 with `impeccable shot` at 1440x900 (first viewport and full page) and 390x844 (first viewport).
All 18 sites loaded; none were skipped. The 1440 first-viewport shots are in `shots/<site>.webp`.
Crane's current home is in `shots/crane-current.webp` for comparison.

Full-page heights at 1440 give a sense of how long each page is:

| Site | Height (px) | Site | Height (px) |
|---|---|---|---|
| Chromium | 905 (one screen) | Lightpanda | 4,914 |
| Ghostty | 900 (one screen) | Ladybird | 7,471 |
| SQLite | 900 (one screen) | Vite | 8,080 |
| WebKit | 1,965 | Astro | 8,870 |
| Puppeteer | 2,421 | Bun | 9,933 |
| Playwright | 2,848 | **Crane (now)** | **10,624** |
| Tauri | 3,453 | TigerBeetle | 15,101 |
| Rust | 3,490 | Deno | 15,528 |
| Zig | 3,602 | | |
| htmx | 3,719 | | |

Crane is the fourth-longest page here. The parts list alone takes about 1,700 px, nearly two desktop screens, and it
repeats the nine parts that the hero figure already labels.

---

## Part 1. Each site

### Browser engines and headless browsers

#### Ladybird (ladybird.org) - `shots/ladybird.webp`
- **First screen:** left-aligned, light-weight headline ("A truly independent web browser"), two short lines of
  copy, then one large lilac download pill. A browser-window screenshot rises from the bottom edge. Near-black
  page with a faint violet glow.
- **Install:** a "Download for macOS" pill that shows the platform, the OS floor and the version and date inside
  the button ("Apple silicon · macOS 14.4 or later · 2026.49.1"), with "All downloads →" beside it. The build
  one-liner (`git clone … ./Meta/ladybird.py run`) is lower down, under Get involved.
- **Routing:** none by audience. Visitors are routed by action instead: Download, Get involved, Sponsor, FAQ.
- **Proof:** none on the home page. The case rests on principles ("What makes Ladybird different": three columns
  on a violet band) and on a dated news list.
- **Roadmap and status:** "Alpha available now" in the lead, plus a dated news list ("This Month in Ladybird -
  November 2026"), one line of summary each. Status is told through dated entries, not a chart.
- **Video:** none inline. YouTube is linked from the footer.
- **Density:** low at the top, medium further down. Sections are separated by plenty of black space.
- **Type and colour:** a thin grotesk display face, near-black ground, one violet accent.
- **Navigation:** Download, News, Get involved, Sponsors, FAQ, Donate, and a theme toggle.
- **What makes it memorable:** the version and date printed inside the download button, and the calm tone.
- **What would not suit Crane:** screenshots of a rendered page (Crane has no pixels) and sponsor tiers.

#### Servo (servo.org) - `shots/servo.webp`
- **First screen:** a large centred wordmark, a three-line mission statement, "Get Involved" and "Donate", and a
  Wikipedia page rendered in the Servo shell that bleeds off the bottom of the screen. White page with a
  teal-to-green gradient wash.
- **Install:** none on the home page. Download sits in the navigation.
- **Routing:** six icon features (Embeddable, Memory-safe, Modular, Parallel, Cross-platform, Independent), each
  in a different colour.
- **Proof:** none on the home page. The WPT dashboard lives elsewhere.
- **Status:** "Latest on the blog" on a green band, with dated monthly posts.
- **Density:** low, with large type throughout.
- **Type and colour:** Space Grotesk. Six icon colours make it busy.
- **What makes it memorable:** the screenshot of the engine rendering its own Wikipedia article.
- **What would not suit Crane:** feature icons in six colours, a hero that is only a mission statement, and the
  rendered-page screenshot.

#### Lightpanda (lightpanda.io) - `shots/lightpanda.webp`
This is Crane's closest competitor: a headless browser written in Zig that speaks CDP and runs JavaScript with no
graphical rendering.
- **First screen:** a release banner ("Lightpanda 1.0 is out · 10K commits, 1.7M passing WPT subtests"), a big
  two-tone headline ("The first browser for machines, not humans"), and two stacked rows. The first, "Install in
  seconds", pairs a `curl … | bash` field with a copy icon, an "Other installation methods" link and a
  "Quickstart Guide" button. The second, "Or try it on any page", pairs a URL input with "Get markdown". Dark
  blue grid background with cyan glow.
- **Install:** a one-liner with a copy button, in the first screen, labelled with a verb.
- **Routing:** split by audience lower down (LLMs and agents, the cloud offer, Puppeteer code).
- **Proof:** "Execution time - 9x faster" and "Memory peak - 16x less" as two small bar charts. Under them a
  caption gives the method ("chromedp requesting 933 real web pages over the network on a AWS EC2 m5.large") and
  links "See benchmark details". WPT subtests appear in the banner. There is also a logo strip and a wall of tweets.
- **Video:** none.
- **Density:** medium.
- **Type and colour:** Fira Sans and Fira Mono, dark navy with cyan glow. This is the dark-plus-neon look Crane's
  owner rejected.
- **Mobile:** the hero renders at low contrast while its entrance animation runs, and the install row falls below
  the first screen.
- **What makes it memorable:** the "try it on any page" input. It is a live demo with no install.
- **What would not suit Crane:** the "Nx faster" claims (Crane is slower), the tweet wall, the neon grid, and a
  commercial cloud upsell.

#### WebKit (webkit.org) - `shots/webkit.webp`
- **First screen:** centred headline over a dark-blue band with faint compass lines. The lead paragraph is dense
  with inline links ("follow development, check feature status, download Safari Technology Preview…").
- **Install:** none. Downloads sits in the navigation.
- **Routing:** inline links inside one paragraph route two audiences, contributors and web developers.
- **Proof and status:** a "Feature Status" menu in the navigation leads to a status database. The home page itself
  is a grid of blog cards.
- **Type and colour:** SF Pro, dark grey, blue links.
- **What makes it memorable:** routing in a single sentence of links.
- **What would not suit Crane:** a home page that is only a blog index, with large placeholder card art.

#### Chromium (chromium.org/Home) - `shots/chromium.webp`
- **First screen:** a Google Sites-style document: a left sidebar of links, a heading, and two columns of bulleted
  links ("Learn how to", "Sections"), with one cartoon.
- **Install, proof, video:** none. It is a documentation portal for contributors.
- **What makes it memorable:** nothing visual. It is completely utilitarian.
- **What would not suit Crane:** all of it. This is the "dry spec-like page" Crane's owner rejected.

#### Puppeteer (pptr.dev) - `shots/pptr.webp`
- **First screen:** a Docusaurus docs page. Version pill, title, CI and npm badges (the CI badge read "failing" when
  captured), a one-line description, then a big green link row: "Get started | API | FAQ | Contributing |
  Troubleshooting". Below that, "Installation" with npm/Yarn/pnpm/Bun tabs and a mascot illustration on the right.
- **Install:** package-manager tabs in the first screen, two commands with comments.
- **Routing:** an "MCP" section pointing to `chrome-devtools-mcp`, then one long example.
- **Proof:** the live CI badge only.
- **Density:** high and plain. A cookie banner covers the bottom of the first screen.
- **What makes it memorable:** almost nothing. It is honest and reads like a README.
- **What would not suit Crane:** a live CI badge that can show "failing" in the hero. If Crane shows live status,
  that status needs context.

#### Playwright (playwright.dev) - `shots/playwright.webp`
This is the strongest model here for routing audiences.
- **First screen:** a big headline that names three audiences ("…for testing, scripting, and AI agents"), one
  line saying which languages are available, "Get started", and a star count. Directly under it is a row of three
  columns, each the same shape: **Playwright Test / Playwright CLI / Playwright MCP**. Each has two lines of
  description, its own one-line install command in a code box, and a link to its own docs.
- **Install:** one command per audience, placed in that audience's column.
- **Routing:** the three columns are the first thing below the headline. Then come "Built for testing" and
  "Built for AI agents" as two-column feature lists with short bold lead-ins.
- **Proof:** a row of browser icons ("Any browser. Any platform.") and a logo row of adopters.
- **Density:** medium. The whole page is under 3,000 px.
- **Type and colour:** system sans, dark grey, one green accent used only on the name and links.
- **What makes it memorable:** three columns that each say who it is for, the command to run and where to read
  more.
- **What would not suit Crane:** the logo row of adopters, because Crane has no adopters to show.

### Respected OSS project sites

#### Zig (ziglang.org) - `shots/ziglang.webp`
- **First screen:** a big wordmark on black, an orange rule, a grey navigation bar, and a one-sentence tagline
  band. Below that are three headed points ("A Simple Language", "Comptime", "Maintain it with Zig"), each with
  three bullets. On the right is a real program (`index.zig`) with its shell output (`$ zig test …  All 1 tests
  passed.`).
- **Install:** "Download & Documentation" in the navigation. There is no one-liner.
- **Proof:** the code and its passing test output.
- **Density:** high and compact. The page is 3,600 px.
- **Type and colour:** black, grey and orange, with lightning-bolt glyphs.
- **What makes it memorable:** real code beside real terminal output in the first screen, and the mascots
  further down.
- **What would not suit Crane:** the 2010s look and the sponsor logo wall. Crane's evaluators also need install in
  the first screen.

#### Bun (bun.sh) - `shots/bun.webp`
This is the strongest model here for a long page.
- **First screen:** a release line ("Bun v1.4.5 Security release… →"), a condensed headline in a heavy weight,
  and two lines on what it is. Then an install box: `$ curl -fsSL https://bun.sh/install | bash` with a copy
  button, a "macOS & Linux | Windows" tab pair under it, and "View install script ↗". Then Quickstart and Read the
  docs. On the right is a tabbed benchmark ("bun install / Express / Postgres / WebSockets"), with bars and a
  small-print method caption ("T3-stack app, 25 direct dependencies… Linux x64, EPYC 9R14… medians of 3") plus
  "replay in real time" and "reproduce" links.
- **Install:** the best-built install box in this set. It has a copy button, platform tabs and a link to read the
  script. The whole box is repeated at the end of the page on a pink band, with "Other ways to install".
- **Routing:** "Six tools, one binary. Adopt one, or all of them." A **sticky side index** (bun run, bun
  install, bun test…) sits beside one coloured card per tool. Each card has what it replaces, three commands, a
  docs link and its own small benchmark.
- **Proof:** every chart has a caption giving the method. A 25-row Bun/Node/Deno comparison table shows about six
  rows, then **"Show all 25 rows"**.
- **Status:** a release block near the end: "Bun v1.4.5, November 2026", a headline, three changelog rows, "All
  releases →" and `$ bun upgrade`.
- **Video:** three **poster buttons** (`<button aria-label="Play video: …">` around a `.webp` poster). The video
  loads only on click. They form a three-column grid on desktop and a snap-scroll row on mobile. Each card has
  the speaker's name, a headline, two lines of text and a link.
- **Density:** high, but it reads as light (see Part 5).
- **Type and colour:** a condensed grotesk at heavy weight, near-black, hot pink, and one colour per tool card.
- **Mobile:** the install box is inside the first screen.
- **What makes it memorable:** the mascot, the confident type, and charts that show their method.
- **What would not suit Crane:** "fast" in the headline, the pink, and the mascot's level of play.

#### Deno (deno.com) - `shots/deno.webp`
- **First screen:** an announcement bar, a version pill ("v2.9 What's new in Deno →"), a headline, two lines of
  copy, one bold claim ("Faster than Node; more stable than Bun."), "Get started" and "GitHub". On the right, an
  animated list cycles through what Deno includes (compiler, package manager, test runner…).
- **Install:** the **first section below the hero**: "Install Deno 2.9.8" with release notes, a
  macOS/Linux | Windows tab pair with the curl one-liner, then **"Or let your agent do it"**. That is a copyable
  prompt ("Read deno.com/agents.md and set up Deno in this project") with tabs for Claude Code, Codex, Gemini
  CLI, OpenCode, Cursor and "your agent".
- **Routing:** alternating feature rows (text plus mock window).
- **Proof:** a 3x3 grid of small benchmark charts with a method caption, and counters (100k+ stars).
- **Video:** one muted, looping, inline `<video>` with controls.
- **Density:** low per section, but the page is 15,500 px. Several mock windows rendered empty until scripts
  loaded, which left long blank stretches.
- **Mobile:** the cycling list sits above the headline, so install falls well below the first screen.
- **What makes it memorable:** install placed right after the hero, and the agent-prompt install.
- **What would not suit Crane:** the length, the comparative jabs, and an animated hero that changes reading order
  on mobile.

#### Ghostty (ghostty.org) - `shots/ghostty.webp`
- **First screen:** the whole page is one screen. A terminal window plays an animated ASCII-art ghost, with one
  sentence and Download and Documentation under it. There is no other navigation on the home page.
- **Install, proof, routing:** none. Everything is on the Download and Docs pages.
- **What makes it memorable:** the product itself is the hero.
- **What would not suit Crane:** it is too sparse for evaluators who need to know what Crane is and whether to
  trust it. The ASCII-art terminal look is also close to the "terminal costume" Crane's owner rejected.

#### TigerBeetle (tigerbeetle.com) - `shots/tigerbeetle.webp`
- **First screen:** a heavy condensed headline ("THE FINANCIAL TRANSACTIONS DATABASE 1000x FASTER", where the
  number counts up and read 995x and 955x on different captures), an illustrated mascot, Install and Cloud
  buttons, and a scrolling logo strip.
- **Install:** a dedicated "Installation" section in the second screen. It has Linux/macOS/Windows tabs, a
  one-liner with a copy button, "Latest Release: 0.17.8 | Jul 9, 2026", the licence, and language-client icons.
- **Proof:** charts, a stat grid (100K-500K TPS, 100ms P100), quotes from the Jepsen report, and a real-time
  versus simulated-time clock pair for deterministic simulation testing. Most usefully, **every claim block ends
  in "Read: <paper> →" and "Watch: <talk> →"**.
- **Video:** linked, not embedded ("Watch the TigerStyle Talk · 70K+ views").
- **Density:** very long at 15,100 px, mostly made of small three-column text blocks on black.
- **Type and colour:** condensed display type, black ground, yellow, green and violet accents.
- **What makes it memorable:** an engineering culture shown through citations.
- **What would not suit Crane:** the "1000x" counter, the length, and small grey text on black.

#### htmx (htmx.org) - `shots/htmx.webp`
- **First screen:** a big logo, a NEWS box (release note), then headed sections like a README: introduction,
  motivation (rhetorical questions), quick start (a `<script>` tag plus a button example).
- **Install:** the quick-start snippet. It is copy-paste, not a command.
- **Density:** high, plain text.
- **What makes it memorable:** the voice (essays, the haiku in the footer). A plain page can be memorable if the
  writing is.
- **What would not suit Crane:** the sponsor wall takes up half the page.

#### SQLite (sqlite.org) - `shots/sqlite.webp`
- **First screen:** a document with one paragraph on what SQLite is, "Latest Release: Version 3.54.1
  (2026-10-16) [Download] [Prior Releases]", sponsors, and a "Common Links" box. The footer says "This page was
  last updated on 2026-10-25 01:08:16Z".
- **What makes it memorable:** the dated release line and the last-updated stamp. This is the same evidential
  habit Crane wants.
- **What would not suit Crane:** the 2005-era look is the "dry spec document" to avoid.

#### Rust (rust-lang.org) - `shots/rust.webp`
- **First screen:** a big slab-serif "Rust", a one-line purpose, a yellow "GET STARTED" button with "Version
  1.100.1" linked under it. Below that, "Why Rust?" (Performance, Reliability, Productivity) on a teal band.
- **Install:** the Install page in the navigation. The version is linked under the CTA.
- **Routing:** **"Build it in Rust": four domains (Command Line, WebAssembly, Networking, Embedded), each with
  an icon, three lines of text and its own button**. This is the closest analogue to Crane's four uses.
- **Density:** low to medium, in full-width colour bands (teal, aubergine, white, crimson).
- **What makes it memorable:** the bands and the four domain doors.
- **What would not suit Crane:** four saturated bands is more colour than Crane's owner wants. One band would do.

#### Astro (astro.build) - `shots/astro.webp`
- **First screen:** a version pill ("Astro 7.4 Available now!"), a centred headline, "Get Started", and
  `npm create astro@latest` in a copy chip under it. A logo wall fills the bottom of the screen.
- **Proof:** a horizontal bar chart ("% of real-world sites with good Core Web Vitals") captioned "View the full
  dataset · Based on HTTP Archive and the Chrome UX Report".
- **Density:** a bento grid of features. Long.
- **Type and colour:** violet gradient everywhere.
- **What would not suit Crane:** the gradient, and the logo wall that takes the second half of the first screen.

#### Tauri (tauri.app) - `shots/tauri.webp`
- **First screen:** logo, tagline, "Get started", then a "Create a Project" card with **nine shell and package
  manager tabs** (Bash, PowerShell, Fish, npm, Yarn, pnpm, deno, bun, Cargo).
- **Routing:** four feature cards.
- **What makes it memorable:** install as a titled card in the first screen.
- **What would not suit Crane:** nine tabs is too many. Crane has one installer and two operating systems.

#### Vite (vite.dev) - `shots/vite.webp`
- **First screen:** split in two. On the left, "The Build Tool for the Web", two buttons, and an
  npm/Yarn/pnpm/Bun/Deno tabbed command near the bottom. On the right, **a glowing purple isometric plate**,
  which turns into a stack of isometric plates as you scroll.
- **Layout:** the whole page sits on a **hairline-ruled grid**. Sections are cells divided by 1px rules, not
  cards with shadows.
- **Proof:** counts (80k+ stars, 80m+ weekly downloads), a CI-run mock, and testimonials.
- **Warning for Crane:** Vite's isometric plate stack is visually close to Crane's mark (three stacked isometric
  plates) and to Crane's exploded figure. Crane should keep its plates as line drawings, in ink, flat-shaded and
  annotated, and never glowing purple 3D tiles. Otherwise it reads as borrowed from Vite.

---

## Part 2. What the best sites share

1. **Install sits within one scroll of the headline, and it is real.** Bun, Lightpanda, Astro, Tauri, Vite and
   Puppeteer put the command in the first screen. Deno and TigerBeetle make it the first section after the hero.
   The good boxes have four things: the command in monospace, a copy button, a platform switch, and a way to read
   the script or other methods (Bun: "View install script ↗"; Lightpanda: "Other installation methods").
2. **A version and date sit beside the install.** Ladybird prints them inside the button. SQLite, TigerBeetle
   ("Latest Release: 0.17.8 | Jul 9, 2026"), Bun, Astro and Deno use a version pill or line. The release becomes
   a small, dated, trustworthy fact.
3. **Audiences are separate doors of the same shape.** Playwright has three columns and Rust has four domains.
   Each door has a name, two lines, one command and one link. None of them is a paragraph.
4. **Proof always carries its method.** Bun, Lightpanda, Deno and Astro all caption their charts with the
   hardware, the workload and a link to the full data or a reproduction. The respected sites never show a number
   without saying where it came from.
5. **Status is a dated stream, not a manifesto.** Ladybird has "This Month in Ladybird", Servo monthly posts, Bun
   a release block, htmx a NEWS box, SQLite a last-updated stamp. A roadmap, where one exists, is short.
6. **One memorable thing.** Bun has the mascot and type, Ghostty the ASCII ghost, Zig code beside test output,
   TigerBeetle the Read/Watch citations, Ladybird the version inside the button. Each site commits to one idea and
   keeps the rest quiet.
7. **The page ends where it began.** Bun repeats the full install box on its one loud band. Astro and Vite end
   with "Start building".

---

## Part 3. Moves for Crane's redesign

1. **Make install a proper object at the top of the hero, not a block lower in the hero column.**
   Lightpanda labels the box "Install in seconds" and puts it straight under the lead. Bun's box has a copy
   button, a platform switch and "View install script". Copy those: label, one-line command, copy, "macOS · Linux
   / arm64 · x86_64" as a quiet caption, "Read the installer ↗". Add a version-and-date line taken from Ladybird
   and TigerBeetle: "nightly-2026-12-03 · pre-0.1 · checked against SHA256SUMS". At 1440 it should sit above
   y=600, and inside the first 844 px on mobile (Bun manages this). Today, at 1440, Crane's "Install the nightly"
   heading sits at about y=680 and the command box at about y=710-775. Its explanation runs to about y=870, the
   foot of the screen, and the command is clipped inside its box ("…/crane-casa/cr").

2. **Put the four uses straight under the hero as four equal doors, each with one command.**
   Model it on Playwright's Test/CLI/MCP row and Rust's "Build it in Rust". Use four columns at desktop and one
   stacked list on mobile: **From the command line** (`crane-nightly https://example.com`), **From an AI agent**
   (`claude mcp add crane -- crane-nightly --mcp`), **From Playwright or Puppeteer** (the `connectOverCDP` line),
   **Embedded in Zig or C** (`zig fetch --save …`). Each door gets two lines, one copyable command and one link.
   Move the longer recipes to /get-started/. Today the "Four ways to use it" section runs as a long vertical list
   of several code blocks per use.

3. **Add Deno's "Or let your agent do it" under install, for the MCP audience.**
   This fits Crane's MCP story and needs no invention. Offer one copyable instruction for an agent, such as the
   `claude mcp add …` line, or "read <README/AGENTS link> and install Crane", with tabs for the agent clients if
   that is wanted. Keep it to one line.

4. **Shrink the parts list into an index plus a hairline grid.**
   - Use the hero's exploded figure as the index. Its nine numbered balloons already name the parts. Bun shows the
     pattern: a sticky side index of its six tools.
   - Replace the 1,700 px list with a 3x3 grid of hairline-ruled cells, the way Vite and TigerBeetle
     ("Powerful OLTP Primitives") lay out their primitives. Each cell holds a part number, its name, one line of
     spec scope, and its WPT and spec links as small chips. No paragraphs.
   - Put the full per-part prose on its own page (/parts/ or the Get started page), as Playwright and Zig do with
     "Full overview".
   - If anything long must stay on the home page, show a few rows and add "Show all", as Bun does with its
     25-row table.

5. **Proof: one strip of four figures, each captioned with its method and run.**
   This takes Crane's existing "Measured in public" section and gives it the form Bun, Lightpanda, Deno and Astro
   use. Four small multiples: WPT subtests, framework tests, MCP parity, and memory beside time. Each has a
   one-line caption with the method and "Read the run ↗". Never show memory without time beside it. Keep the big
   number for WPT only. Lightpanda's banner ("1.7M passing WPT subtests") is the competitor's version of this.
   Crane's should be dated and should state its scope, which Lightpanda's does not.

6. **Put TigerBeetle's "Read:" and "Watch:" line under each section.**
   Each section ends in a small line such as "Read: DOM Standard §4.2.3 → · Watch: Crane Weekly #4, Past 1.9
   million →". This joins the spec links, the evidence and the Weekly episodes in one quiet line. It suits
   Crane's "prove, don't claim" voice better than any other pattern in this set.

7. **Crane Weekly: poster buttons that play in place, a grid on desktop and a scroll row on mobile.**
   Bun builds each video as `<button aria-label="Play video: …">` around a poster image. On click it swaps in the
   player (a `youtube-nocookie` iframe with autoplay=1), so nothing loads until asked. Use a three-column grid at
   desktop and a snap-scroll row on mobile, with the latest episode larger. Each card gets its episode number,
   date range and a one-line summary. The overview-video placeholder should use the same component, with a poster
   card reading "Overview, coming soon" rather than a dashed empty box. Today's dashed box reads as unfinished.

8. **Roadmap: one status line at the top, one compact two-column block further down.**
   Put a version pill above the headline, as Astro, Deno and Bun do: "Pre-0.1 · 0 files block 0.1 · nightly
   2026-12-03 →". Further down, show 0.1 and 0.2 as two columns. Give 0.1 a progress line and done / in progress
   / to do counts, and list only the open items, with "All items in docs/roadmap.toml ↗". Completed items can
   collapse. Ladybird and Servo show that status reads best as dated entries, not as a long checklist.

9. **One loud closing band that repeats install.**
   Bun's final pink band repeats the full install box with "Other ways to install". Crane can use its single
   strongest colour for one band at the end, holding the install box and the four doors in compact form. That
   adds colour without spreading it everywhere, which answers "not monochrome" without "too much colour".

10. **Show output, not pixels.**
    Servo and Ladybird prove themselves with screenshots of rendered pages, which Crane cannot do. Zig proves
    itself with code and passing test output. Crane's version is a real terminal transcript beside the CLI door:
    run `crane-nightly https://example.com` and show its output (title, accessibility tree excerpt, or the
    CDP/MCP endpoints it prints). Lightpanda's "Or try it on any page → Get markdown" is the interactive form of
    the same idea, worth noting for later if Crane ever hosts a demo.

---

## Part 4. Anti-patterns to avoid

- **Speed multipliers and counters.** TigerBeetle's counting "1000x FASTER", Lightpanda's "9x faster", Bun's
  "fast" in the headline. Crane's runs show it is slower than the browsers, so any such framing breaks Crane's
  product principles.
- **Logo walls, tweet walls, testimonials and sponsor tiers.** Astro, Lightpanda, Vite, htmx, Zig and Tauri give
  a third to a half of the page to these. Crane has none and must not invent them. The space should go to dated
  evidence instead.
- **Dark navy plus neon grid** (Lightpanda) and **glowing purple isometric plates** (Vite). The first was
  explicitly rejected. The second would make Crane's mark look borrowed.
- **Animated heroes that change reading order or contrast on mobile.** Deno's cycling list pushes the headline and
  install down. Lightpanda's hero renders at low contrast while its animation runs.
- **Blank stretches from lazy-loaded mock windows.** Deno's full page has long empty areas. Any element whose
  content arrives by script must have a real static fallback, which matches Crane's "content is HTML" rule.
- **Live badges without context in the hero.** Puppeteer's CI badge read "failing" in the first screen.
- **Link-farm documents.** Chromium, SQLite and WebKit's paragraph of links are honest but read as the "dry spec
  document" to avoid.
- **One-screen minimalism.** Ghostty works for a terminal people already know. Crane's evaluators need what it
  is, why to trust it and what to do next.
- **Nine install tabs** (Tauri). Crane needs one command and, at most, a platform note.
- **Too many colour bands and icon colours** (Rust's four bands, Servo's six icon colours). One accent band at
  most, plus Crane's semantic pass/fail/blocking colours.
- **Cookie banners and announcement bars over the first screen** (Puppeteer, Deno). Crane needs neither.

---

## Part 5. How the strongest sites keep a long technical page light

Bun is 9,900 px and Vite 8,100 px, yet both read faster than Crane's 10,600 px. They do it in these ways:

1. **One job per section, and the job is in the heading.** "Six tools, one binary." "The APIs you need, baked
   in." "Already running the apps you use." Each section has one CTA. On Crane, "Four ways to use it" and "Parts
   list" both explain the same engine at length.
2. **Short entries, not paragraphs.** Playwright's "Built for testing" uses a bold lead-in and two lines, in two
   columns. TigerBeetle's primitives use a name and three lines in a 3x3 grid. Vite uses one title and one line
   per cell. None of them writes a multi-sentence paragraph per item on the home page.
3. **Hairline grids instead of stacked blocks.** Vite and TigerBeetle use 1px-ruled cells, which hold a lot of
   content in little height and feel ordered rather than heavy. Crane already has a drawing-sheet grid. The parts
   list could become nine cells of that grid.
4. **Progressive disclosure.** Bun has "Show all 25 rows" and a tabbed benchmark (four datasets in one chart
   area). Ladybird has a FAQ accordion. Bun's sticky index switches cards. Deno and Tauri use platform tabs.
   The visitor sees the summary, and the detail is one click away on the same page.
5. **Depth moves to sub-pages.** Playwright (under 3,000 px) links each audience to its own docs. Zig ends its
   first section with "Full overview" and "More code samples". Crane's per-part prose, long recipes and full
   roadmap belong on /get-started/, a parts page and the evidence site, with the home page linking to them.
6. **Alternating rhythm.** Bun alternates dense card stacks, airy statements and a coloured band. Rust and Servo
   alternate bands. A dense block next to a calm one makes both easier to read.
7. **Horizontal scrolling on mobile for sets.** Bun's video cards snap-scroll sideways on phones instead of
   stacking into 2,000 px of cards. The same works for Crane Weekly and for the four doors if they grow.
8. **Charts replace text.** Bun's per-tool benchmark and Deno's 3x3 chart grid put a comparison in one glance
   where a table or prose would take a screen.

The specific fix for Crane's parts list: the nine parts already appear, numbered and coloured, in the hero
figure. The list below repeats them in about 1,700 px of prose. Make the figure the index, cut the list to a 3x3
grid of one-line cells with spec and WPT chips, and move the prose to its own page. That saves about 1,200 px and
removes the repetition.
