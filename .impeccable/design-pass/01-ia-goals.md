# 01 · Information architecture and goals: the home page ("Four paths" mockup)

Target: `.impeccable/mocks/proto2/paths/index.html` (line numbers below refer to this file), live at
`http://127.0.0.1:8765/.impeccable/mocks/proto2/paths/?still`. Analyst pass, 4 Dec 2026. I could not ask the user, so
everything here comes from PRODUCT.md, the Crane README, `docs/roadmap.toml` and the published record. Assumptions
are marked **[assumption]**. Questions only the user can answer are in section 6.

**What I checked against the sources on 4 Dec 2026.** I fetched the published pages
(`crane-casa.github.io/crane/`, `/frameworks/`, `/performance/`, `/mcp/`, and the seven per-suite pages the parts
grid links to; all return 200). I parsed the WPT revision-history table. I read `docs/roadmap.toml` (last commit
d186db350, 1 Dec 2026) and the GitHub milestones, releases and traffic through `gh`. I opened the source permalink
at 9c073b850, the DOM Standard's current section numbering, and the Weekly metadata in
`crane_explainer/videos/*/facts.json`. I also took full-page screenshots at 1440x900 and 390x844.

**Page length today.** 8,469 px at 1440 (the current site is 10,624) and 13,175 px at 390. Section spans at 1440,
measured from the full-page shot (±20 px):

| Section | y from | to | px |
|---|---|---|---|
| Hero (incl. video slot) | 0 | 1,480 | 1,480 |
| Four ways | 1,480 | 2,650 | 1,170 |
| Proof | 2,650 | 3,460 | 810 |
| Spec beside code | 3,460 | 4,380 | 920 |
| Parts | 4,380 | 5,450 | 1,070 |
| Roadmap | 5,450 | 6,375 | 925 |
| Weekly | 6,375 | 7,615 | 1,240 |
| Closing install | 7,615 | 8,220 | 605 |
| Footer | 8,220 | 8,469 | 250 |

On a 390 phone the sections run to about: hero 1,010, four ways 1,430, proof 1,850, spec 1,590, parts 2,290,
roadmap 1,710, Weekly 2,100, closing and footer 1,200.

---

## Findings, ranked by impact

Each finding names the goal it hurts (G1-G5, section 1). The fixes are concrete. Copy wording is only a suggestion:
the copy pass (06) owns final strings.

### P0

**IA-01 · P0 · The roadmap states something false about the gate** (`#roadmap .gate`, line 963)
- **What:** "It has held since 22 November 2026; **0 files** block today." The published revision history says
  otherwise: generation 236 (22 Nov) had 0 blocking files, but generation 238 (26 Nov) had 2, 239 had 1 and 240
  (27 Nov) had 1. It is back to 0 only in 241 and 242.
- **Why it matters:** The site's only credential is "prove, don't claim" (G2). This is the one sentence on the page
  a spec-minded evaluator can disprove from the site's own evidence link. With no adopters or testimonials to lean
  on, one disproved line weighs more than every correct one.
- **Fix:** "0 files block in generation 242 (3 Dec 2026). The worklist first reached 0 on 22 November
  (generation 236)." Link both to the revision-history table. Do not write any "since" claim unless a script
  checks it against that table.

**IA-02 · P0 · Every path on the home page exits to a Get started page that fails at step one** (links at lines 544,
570, 594, 624, 658, 684, 1059 and 1074, all to `/get-started/`)
- **What:** Get started still teaches a manual download and runs `crane`, `crane --mcp` and
  `executablePath: "/path/to/crane"`. After the one-line installer the binary is `crane-nightly`, so `crane` does
  not exist. The page has no installer, no installer options, no Codex/Cursor/VS Code setup, no absolute-path note,
  no macOS quarantine note and no crash log. It also still wears the retired drafting costume ("On this sheet",
  "Sheet 2 of 2", zone rails, "Fig. 2.2").
- **Why it matters:** The mockup tells the visitor each path "ends on Get started" (line 570). All four audiences
  take their next step there and hit "command not found". That breaks principle 4 ("a next step that works today")
  and G3 at the exact moment of conversion.
- **Fix:** Rebuild Get started to the outline in section 4.4, from the README of 3 Dec 2026. Launch it together
  with the home page or before it, never after.

### P1

**IA-03 · P1 · The roadmap's "in progress" items for 0.1 are out of date, and so is its source** (lines 958, 965,
966)
- **What:**
  - Line 965 lists `list_webmcp_tools` and `execute_webmcp_tool` as coming in 0.1. They moved to 0.2 on 1 Dec
    (roadmap.toml cdp-mcp progress; GitHub issue #55 is in milestone 0.2).
  - Line 966 says MCP's `configure_webauthn` is still to come. The published /mcp/ page lists it as
    "Expected diff", which means it is implemented and compared.
  - The cited source, `docs/roadmap.toml` "as of 1 December", says in its own last commit: "open work now tracked
    in GitHub milestones 0.1/0.2". Milestone 0.1 has 65 issues closed and 11 open (4 Dec 2026). None of the 11 is
    either "in progress" item the mockup shows.
- **Why it matters:** This is wrong status information on the section a returning follower and a company evaluator
  read to judge when 0.1 lands (G2, G5).
- **Fix:** Build the 0.1 column from milestone 0.1: the closed/total count, the gate line from IA-01, and the open
  issues grouped by label (bug, conformance, tooling, docs) with a link to the milestone. Keep roadmap.toml only for
  the "Done" infrastructure lines. Date both, and have a script refresh them (section 5).

**IA-04 · P1 · The MCP parity figure has the wrong date and contradicts the README** (line 620, "run of 3 Dec
2026"; lines 739-742)
- **What:** The README says "The 2026-12-03 run: 106 of 120 cases equal". The published /mcp/ page shows 98/112 and
  gives no run date or commit anywhere. PRODUCT.md already records that the README cites a newer run that has not
  been published.
- **Why it matters:** An agent builder who reads both the README and the site sees two different numbers carrying
  the same date (G2).
- **Fix:** Until the newer run is published, label the figure "as published on /mcp/, read 3 Dec 2026", not
  "run of 3 Dec". Better, publish the run and have the generator print its date and commit (Q3).

**IA-05 · P1 · The frameworks figure has the wrong date** (line 654 "3 Dec 2026", line 735)
- **What:** The /frameworks/ page has no page date. Its Crane runs are pinned to commits 67ec28b39, 7a598a88c4b and
  6495ddc8d50, and its Chrome runs are dated 14-23 Nov 2026. "3 Dec 2026" is the day the figure was copied, not the
  day it was run.
- **Why it matters:** Principle 1 requires every figure to carry the date of the run that produced it (G2).
- **Fix:** Write "runs of 14-23 Nov 2026, as published 3 Dec". Better, have the results generator print one
  "last run" date per page (Q3).

**IA-06 · P1 · Five figures are hand-copied into two places each** (MCP 98/112: lines 620 and 739; 64 of 66 tools:
lines 619 and 965; frameworks: lines 654 and 728-733; "171 WPT files": lines 906 and 984; "0 files block": lines
720 and 963)
- **What:** Each repeat is a second manual copy of a number that changes with every run. Two of them are already
  wrong (IA-01, IA-04).
- **Why it matters:** The chance that a figure goes stale doubles, and the page can end up disagreeing with itself
  (G2).
- **Fix:** Give each figure one canonical home, the proof strip. Elsewhere either point to it ("parity: see the
  proof ↓ #results") or render it from the same fact marker the refresh script writes (section 5). Panels should
  carry the verb and the proof should carry the number.

**IA-07 · P1 · On a phone, the four doors and the nav lose the words that route people** (CSS line 236:
`.seg .d, .seg .p {display:none}` at ≤640px; CSS line 110: `.nav .wide {display:none}` at ≤860px)
- **What:** On a phone the switcher reads only "CLI · MCP · CDP · Zig/C". A Playwright user has to know that
  Playwright means CDP. The header shrinks to "Install · GitHub · Get started", so Results, Roadmap and Weekly
  cannot be reached from the nav.
- **Why it matters:** PRODUCT says evaluators arrive "from a link, a post or a search", often on a phone, and that
  the site must route each audience without privileging one (G1, G3). The evidence audience has no nav door at all
  on a phone.
- **Fix:**
  - Keep a short audience word under each tab label at every width: "CLI / command line", "MCP / AI agents",
    "CDP / Playwright", "Zig/C / embed".
  - Replace the phone header with brand · Menu · Get started. Make Menu a no-JS `<details>` disclosure that lists
    Install, the four paths as deep links (`#use-cli`, `#use-mcp`, `#use-cdp`, `#use-zig`; the existing
    `fromHash` handler already selects the tab), Results, Spec, Inside, Roadmap, Weekly, GitHub, and the results
    site ↗.

**IA-08 · P1 · The first screen states only half the lead claim, and its largest object is a promise** (hero lines
523-563; video slot lines 547-561, y≈770-1,350 at 1440)
- **What:** The positioning is "the spec-faithful engine … measures itself in public". The hero states the spec
  half in the lede and has no "measured in public" signal. The first proof starts at y≈2,650, the third screen.
  Meanwhile about 580 px of the first one and a half screens is an empty "Overview video · coming soon" frame.
- **Why it matters:** For G1 and G2, the visitor should leave the first screen knowing this is measured, not
  asserted. A placeholder on a page whose principle is "prove, don't claim" reads as unfinished, and the research
  round said the same of today's dashed box.
- **Fix:**
  1. Add one dated status line under the install box: "nightly-2026-12-04 · pre-0.1 · Measured in public ↓". The
     tag comes from the refresh script, and `#results` is the target. No figure needs to be repeated (IA-06).
  2. Until the overview video exists, either shrink the slot to a single caption line ("Overview video in
     production · watch the latest Crane Weekly ↓") or put the latest Weekly episode in the slot. This is a
     decision for the user (Q6).

**IA-09 · P1 · The Zig/C path hides its hard prerequisites** (line 676; panel lines 673-704)
- **What:** The panel mentions V8 but not the pinned Zig (`0.17.1-dev+77c319a0f0`), and `build.zig` refuses any
  other Zig by name, so an embedder on a stock Zig fails at the first build. C users are not told that
  `lib/libcrane.a` and `include/crane.h` ship in every nightly archive the installer has just unpacked.
- **Why it matters:** The embedder's first attempt fails, and nothing on the home page explains why (G3).
- **Fix:** Add a "What you need" row before "What you get back": "Zig 0.17.1-dev+77c319a0f0 (pinned; toolchain
  pre-release ↗) · V8 15.7.112.43 prebuilt ↗ · or, for C, `lib/libcrane.a` and `include/crane.h` from the
  nightly". Whether that libcrane.a needs V8 linked separately is Q7.

### P2

**IA-10 · P2 · The agent-builder path covers one client, and its JSON may not start** (lines 615, 632-640)
- **What:** The panel shows Claude Code plus an `mcpServers` JSON with a bare `"command": "crane-nightly"`. The
  README warns that clients which do not search PATH need the absolute path, and it documents Codex, Cursor and
  VS Code.
- **Fix:** Under the JSON add one line: "Codex, Cursor, VS Code, and clients that need an absolute path
  (`~/.local/bin/crane-nightly`) → Get started #mcp". Keep the home page to one client.

**IA-11 · P2 · The product's name is not in the H1, the lede or the first code line** (lines 530-531)
- **What:** "Crane" appears only in the wordmark (aria-label "Crane, home") and in `<title>`. Someone arriving from
  a post reads "The browser, minus the pixels. A headless web platform engine…" with nothing naming what they are
  looking at.
- **Fix:** Keep the H1, which the user approved. Start the lede with the name: "Crane is a headless web platform
  engine written in Zig…".

**IA-12 · P2 · The spec label has the wrong section number** (line 777, "DOM Standard § 4.2.5 · pre-insert")
- **What:** The DOM Standard today numbers "Mutation algorithms", which contains pre-insert, as 4.2.3. The "4.2.5"
  is copied from Crane's source comment (`src/dom/mutation.zig` line 785 at 9c073b850).
- **Why it matters:** On the section that proves spec fidelity, a wrong spec reference is the worst possible slip
  (G2).
- **Fix:** Use "DOM Standard · pre-insert" with the anchor link. Section numbers drift, anchors do not. Tell the
  user that the source comment is out of date upstream.

**IA-13 · P2 · The page never says which nightly it means** (install box line 536)
- **What:** The box shows "Pre-0.1 · checked against SHA256SUMS" but no tag or date. The research round found that
  the trusted sites print a version and date beside install (Ladybird, TigerBeetle). The old site already fetched
  the tag (`assets/site.js` 159-176).
- **Fix:** Print a static `nightly-YYYY-MM-DD` written by the refresh script, with the existing GitHub-API
  enhancement on top. Use the same value in the hero status line (IA-08).

**IA-14 · P2 · Crane Weekly grows without limit** (lines 1007-1041; about 2,100 px on a phone with 6 episodes)
- **What:** A new episode arrives every week, so the section will be around 50 cards a year from now.
- **Fix:** Show the latest episode large plus the three before it. Link "All episodes ↗" to the playlist. On a
  phone, use a snap-scroll row for the three older ones. The target is about 900 px at 1440 and about 1,100 at 390.

**IA-15 · P2 · Company evaluators get no status facts** (PRODUCT: "engineers, companies and embedders")
- **What:** The licence appears only in the footer (line 1072). Nothing names who maintains Crane, how releases
  are cut, that macOS nightlies are not notarized, how the MCP endpoint is protected (bearer token, loopback), or
  where to raise a security concern.
- **Fix:** Add one quiet facts row above the closing install band, every item verifiable: "MIT · pre-0.1, nightly
  builds of main · macOS 13+ and Linux glibc 2.31+ · built in public (AGENTS.md) · issues ↗". What else may be said
  (maintainer, contact, security) is Q8 and Q10.

**IA-16 · P2 · The closing band has one exit for four audiences** (lines 1058-1062)
- **What:** Its three buttons are Get started, Read the results and GitHub. The research move was "the install box
  and the four doors in compact form".
- **Fix:** Under the install box add one line of four links: "Command line · AI agents · Playwright and Puppeteer
  · Zig and C", each to its Get started anchor.

**IA-17 · P2 · Navigation differs between pages and does not cover the page** (home nav lines 508-516; Get started
nav lines 26-32; footer line 1074)
- **What:** The home nav has no Spec or Inside entry. Get started has a different set (with an external
  "Evidence"). The footer's "Run crane" names a binary the installer does not install.
- **Fix:** Use the one model in section 4.2 on both pages, and rename the footer link to "Run it".

**IA-18 · P2 · A placeholder is an H2 in the document outline** (line 555, `<h2>Crane, in one video</h2>`)
- **What:** When the video loads, the script removes the slot (line 1176) and the H2 goes with it, so the outline
  changes under assistive technology.
- **Fix:** Make the slot's text a `<p>` and its caption a figcaption. Keep one H2 per section.

**IA-19 · P2 · The 0.2 column is a curated list that looks complete** (lines 986-993)
- **What:** It shows 5 items plus approx-layout. Milestone 0.2 has 38 open issues, including WebMCP (#55), UA
  shadow trees, Canvas 2D pixel output and Web Audio.
- **Fix:** Head the list "Selected from 38 open issues in milestone 0.2 ↗" (the count comes from the script).
  Link "The pixels, approximately" to issue #53.

**IA-20 · P2 · "Done · 6 items" is a made-up count** (line 969)
- **What:** The six lines merge nine roadmap.toml items.
- **Fix:** Drop the count, or replace it with the milestone figure "65 of 76 issues closed (4 Dec 2026)".

**IA-21 · P2 · The parts grid sends the visitor off-site for something that is on the page** (line 906,
"Roadmap: 0.2" → roadmap.toml on GitHub)
- **Fix:** Link it to `#roadmap`, or to issue #53 for the specific item. "171 WPT files wait" should keep its
  external link.

**IA-22 · P2 · The CLI door describes output instead of showing it** (lines 586-593)
- **What:** The research found that "show output, not pixels" is Crane's answer to Servo's and Ladybird's
  screenshots.
- **Fix:** Replace the "What you get back" list with a real, dated transcript of
  `crane-nightly https://example.com` (the banner lines with the CDP and MCP endpoints, then a console line). It
  must come from a real run and be labelled with its nightly tag. Do not invent it (Q13).

### P3

**IA-23 · P3** Line 723 says "Testharness tests only". The worklist is 14,513 testharness files plus 613
crashtests. Fix: "Testharness tests and crashtests; reftests and layout tests are out of scope".

**IA-24 · P3** Line 619 ("64 of its 66 are built in") sits next to line 741 ("8 need a renderer, 10 Chrome-only"),
and read together they look contradictory. Fix: keep the classification in the proof cell only, and give the panel
"chrome-devtools-mcp's tools, in-process: parity ↓".

**IA-25 · P3** Line 649 says "launch `crane` itself as the browser executable". It should be `crane-nightly`, with
the absolute path `~/.local/bin/crane-nightly`, as in the README.

**IA-26 · P3** The footer (lines 1074-1076) has no Releases (nightlies), no Roadmap (milestones), no README or
CONTRIBUTING, and no licence link. Section 4.2 gives the list.

**IA-27 · P3** Weekly titles on the site differ from the titles on YouTube: Ep 4 "Past 1.9 million" vs "1.9 Million
Web Platform Tests", and Ep 6 "Audit week" vs "Audits Week". Pick the canonical set (Q9).

**IA-28 · P3** Episodes 1-3 have no one-line summary and episodes 4-6 do (lines 1026-1039), so the cards are
uneven. Fix: give all of them one line (the copy pass), or none for the older cards.

**IA-29 · P3** There is no agent-readable entry point for the MCP audience: no `llms.txt`, and no plain-text
"install and connect" page an agent could follow. Research move 3 suggests this, and it costs little. It is a user
decision (Q11).

---

## 1. Crane's goals right now (pre-0.1), ranked

Crane has no release, no adopters and no testimonials. The site therefore runs on three things: comprehension,
evidence that holds up when checked, and a next step that works. These are ranked by how much a failure costs.

| Rank | Goal | What the site must achieve | Measurable success signals | Baseline (4 Dec 2026) |
|---|---|---|---|---|
| G1 | **Understand it in a minute** | A first-time visitor can say what Crane is (a headless engine, no pixels), why it is credible (spec algorithms, measured in public) and what it is not yet (slower than browsers, no layout). | **Comprehension test** (method proposal): 5 people across the four audiences get 60 s on the page, then answer three questions (what is it / why believe it / what would you do next). Pass: 4 of 5 answer all three. **Structural check:** the first viewport (1440 and 390) contains the name, the claim, the install command and a link to the evidence. | First viewport has the claim and install but neither the name nor an evidence link (IA-08, IA-11). |
| G2 | **Every claim survives checking** | No figure, date or status on the site disagrees with its source on the day it is published. | **Hard gate on every deploy:** the refresh script finds 0 mismatches; 0 figures lack a date and a link; 0 hand-copied figures. Count of "since" or "first" claims not checked against the revision history: 0. | 3 wrong (IA-01, IA-03, IA-12), 2 misdated (IA-04, IA-05), 5 duplicated (IA-06). |
| G3 | **Leave with a working next step on one of four paths** | Install, then the first success on the visitor's path (a daemon running, an agent connected, Playwright connected, `ran 42`). | **Installs:** `download_count` of each nightly's `SHA256SUMS.txt` through the GitHub API, which approximates installer runs. Only three nightlies are kept, so record it daily. **Site → repo click-through:** GitHub traffic referrers for the site's domain (14-day window, so record weekly). **Friction:** new issues mentioning install / PATH / command not found, trending to 0. **Path use:** visits to Get started anchors, which needs analytics (Q2). | `SHA256SUMS.txt`: 6 downloads (nightly-2026-12-03), 3 (12-04, morning). Referrer `crane-casa.github.io`, which is today the results site (crane-www is not deployed): 2 visits from 2 people in 14 days. Every exit link is currently stale (IA-02). |
| G4 | **Get feedback before 0.1** | Nightly users report bugs and crashes, with the crash banner, before 0.1 is tagged. | New issues per week from accounts other than the maintainer and bots. Share of crash issues that carry the banner or crash-log entry. Time to first response. | Milestone 0.1: 65 closed, 11 open. Outside-reporter count not yet tracked. |
| G5 | **Follow along to 0.1** | Returning visitors see what changed: Weekly, the nightly tag, the roadmap. | YouTube Analytics plays with traffic source "embedded", filtered to the site's domain. Playlist subscribers. GitHub stars and watchers trend (17 stars on 3-4 Dec). Return visits, which need analytics (Q2). | 6 episodes, weekly cadence. |

G2 is a guardrail, not a growth goal: no release passes if it fails. Without analytics (Q2), the G3 and G5
signals above are measurable today from the GitHub and YouTube APIs alone, provided they are recorded on a
schedule. Targets for G3 to G5 should be set after four weeks of baseline, not now **[assumption: there is no prior
data]**.

---

## 2. Audiences and their journeys

The audiences come from PRODUCT.md (Users). Positions are at 1440. A "click" means a tab switch.

| Audience | Arrives with | Arrival question | Section that answers it | Action | Leaves to | State of that exit |
|---|---|---|---|---|---|---|
| **Browser-automation user** (Playwright / Puppeteer) | A post or link, an existing CDP suite | "Will my scripts run against it, and what breaks?" | Four ways → CDP tab (y≈1,480, 1 click). Panel: connect line, frameworks figure, "Not in 0.1". Then the proof (frameworks, memory/time) at y≈2,650. | Copy install (hero, y≈530) → `crane-nightly` → `connectOverCDP` | `/get-started/#automate`; `/frameworks/` | **Broken:** Get started uses `crane` and `/path/to/crane` (IA-02). `/frameworks/` works. |
| **AI-agent builder** (MCP) | A post about MCP, comparing with chrome-devtools-mcp | "Can my agent drive this instead of chrome-devtools-mcp plus Chrome, and how do I add it to my client?" | Four ways → MCP tab (1 click); parity cell in the proof | `claude mcp add crane -- crane-nightly --mcp`, or the JSON | `/get-started/#agents`; `/mcp/` | **Broken:** Get started has `crane --mcp`, Claude Code only (IA-02). `/mcp/` disagrees with the README (IA-04). |
| **Zig / C embedder** (crane-lib) | Zig community, a search | "Can I link this, what does the API look like, and what does building cost?" | Four ways → Zig/C tab (1 click) | `zig fetch --save …`, `main.zig` | `/get-started/#embed`; `examples/zig-consumer` | **Partly works:** Get started #embed is mostly current but in drafting costume. The home panel omits the pinned Zig (IA-09). |
| **Spec-minded engineer** (evidence) | WHATWG/WPT circles, a post with a figure | "Is 'spec-faithful' real, and what scope is behind the numbers?" | Hero lede (claim); proof y≈2,650; spec beside code y≈3,460; parts and WPT directory links y≈4,380 | Read the run, the source permalink, the spec | The results site, GitHub source | **Works technically, fails when checked:** the "held since" claim (IA-01), two misdated figures (IA-04, IA-05), the wrong § number (IA-12). On a phone there is no nav route (IA-07). |
| **Company / decision-maker** (cross-cutting, from "engineers, companies and embedders") | Forwarded by an engineer | "Is this mature, licensed, maintained, safe to try?" | Nothing dedicated. MIT is in the footer, "Pre-0.1" in the install box, plus the roadmap. | Usually forwards it, or watches the repo | GitHub | **Gap** (IA-15) |
| **Returning follower** (derived from the Weekly and the roadmap) | Weekly on YouTube, a repeat visit | "What changed since last time?" | Weekly y≈6,375 (nav link); proof dates | Plays an episode | YouTube playlist (episodes play inline) | **Gap:** no nightly tag or date near the top (IA-13); roadmap status out of date (IA-03). |

**Dead ends and gaps across the journeys**

1. **The shared exit is broken.** All four task audiences exit through Get started (IA-02). It is the single
   biggest IA defect on the page.
2. **Install and use sit in different places.** The command sits in the hero and each recipe in a panel 950 px
   lower. No panel says "install first ↑". Add a "Needs: the nightly (install ↑)" line to the CDP and MCP panels
   (with IA-09 for Zig).
3. **"What breaks" is answered in fragments.** For the CDP user, the limits (clientX/Y 0, no scroll-into-view,
   overlays, hit testing, screenshots) live on Get started #limits. The home panel has one line, and the missing
   CDP domains (part 2) are only in the roadmap. Add a cross-link CDP panel → `#roadmap` (part 2) and → Get
   started #limits.
4. **The default tab favours one path.** It is CLI, a substrate rather than a PRODUCT audience. That is acceptable
   because the user ordered CLI first, but every tab must be deep-linkable and named for its audience (IA-07).
5. **The evidence audience reaches proof only by scrolling.** The hero has no "Measured in public ↓" (IA-08) and
   the phone nav has no Results (IA-07).
6. **No exit to contribute.** AGENTS.md appears twice, but CONTRIBUTING.md and "good first issue" do not. This is
   acceptable pre-0.1 if G4 relies on bug reports. Add CONTRIBUTING to the footer (IA-26).

---

## 3. Section-by-section audit

The order is the user's binding order and is kept: hero (install, then video) → four ways → proof → spec beside
code → parts → roadmap → Weekly → closing install. The only tension is that PRODUCT calls the proof "under" the
spec claim, while the proof comes before the spec demonstration. The hero lede states the claim first, so the
reading order still runs claim → use → proof → demonstration. No reorder is recommended.

### 3.1 Header (lines 502-518)
- **Purpose / one job:** orient the visitor and keep "Get started" one click away while scrolling.
- **Primary content:** the wordmark and Get started. **Secondary:** the section anchors and GitHub.
- **Redundant:** "Install" when the hero box is on screen. It is useful once scrolled, so keep it.
- **Missing:** a Spec entry, and phone access to everything (IA-07, IA-17).
- **Density / position:** right.

### 3.2 Hero (lines 523-563; y 0-1,480; phone about 1,010)
- **One job:** say what Crane is and put the install in reach, in one calm screen.
- **Primary:** the H1, the lede and the install box. **Secondary:** the platform line, Read the installer, the
  options link, the video.
- **Redundant:** the video slot's own H2 and sub-copy while it is a placeholder (IA-08, IA-18). The "Weekly
  progress: Crane Weekly" caption duplicates the nav.
- **Missing:**
  - the name in the lede (IA-11);
  - a dated status line with the nightly tag and "Measured in public ↓" (IA-08, IA-13);
  - Get started is reached only through "Options, and what next", which should say "Installer options and the
    four paths → Get started".
- **Ideal length:** install inside 900 px at 1440 (now y≈526-664, good) and inside 844 at 390 (now about 405-575,
  good). With the real video, about 1,350 px. Until it exists, about 800 px if the slot collapses.
- **Position:** first, correct.

### 3.3 Four ways to use it (lines 566-707; y 1,480-2,650; phone about 1,430)
- **One job:** route each audience to the recipe for its path in one click.
- **Primary:** the four doors and each panel's single command. **Secondary:** "What you get back", the ports
  drawing, the second code box.
- **Redundant:** the numbers in the panels (IA-06). The CLI panel's port list repeats the drawing beside it.
- **Missing:**
  - a "What you need" row in each panel (IA-09; for the others, "the nightly ↑");
  - one real output transcript (IA-22);
  - other MCP clients and the absolute path (IA-10);
  - the audience words on a phone (IA-07).
- **Ideal shape:** every panel the same: H3 → one line → What you need → one command (a second only for MCP and
  CDP) → What you get back (3 rows at most) → one CTA to the Get started anchor. The panels share one grid area at
  ≥900 px (line 213), so the height stays stable. About 1,100 px is right.
- **Position:** second, correct (user order).

### 3.4 Measured in public, every run (lines 710-766; y 2,650-3,460; phone about 1,850)
- **One job:** let the visitor check the claim: four dated figures, each with its scope and its run.
- **Primary:** the four figures, the scope line, Read the run. **Secondary:** the per-browser table, the tool
  classification.
- **Redundant:** nothing inside the section. It should become the only home of these numbers (IA-06).
- **Missing:**
  - correct dates (IA-04, IA-05);
  - crashtests in the scope line (IA-23);
  - browser versions behind "pinned browsers", which are on the run page (Chrome 158.0.8127.107, Firefox 161.0.1,
    Safari 27.2, Lightpanda 1.1.0-nightly, Ladybird 2026.49.0). Optional: a "versions ↗" link is enough.
- **Density:** good. Keep it at about 800 px. On a phone, 1,850 px for four cells is long. The per-browser table
  could collapse to a `<details>` at ≤560px **[layout pass to decide]**.
- **Position:** third, correct.

### 3.5 Written from the spec, step by step (lines 769-815; y 3,460-4,380; phone about 1,590)
- **One job:** show, not assert, that the algorithms are the spec's algorithms.
- **Primary:** the five step pairs and the two permalinks. **Secondary:** the two foot paragraphs (webref bindings,
  AGENTS.md).
- **Redundant:** none.
- **Missing:**
  - the correct spec reference (IA-12);
  - a route to "more like this", for example "Browse `src/dom/` ↗" or a second, contrasting example such as the
    HTML parser. One example is enough for the home page.
  - The pinned permalink (9c073b850, 3 Dec) is the right choice and never breaks. Say "at commit 9c073b850" so
    nobody expects it to match main.
- **Density:** right. **Position:** fourth, correct.

### 3.6 What is inside (lines 818-951; y 4,380-5,450; phone about 2,290)
- **One job:** show the scope: what is in, and the one thing deliberately out (Pixels).
- **Primary:** the nine cells with spec and WPT links, and Pixels marked "Not in 0.1". **Secondary:** the exploded
  drawing (the user's choice: beside the grid, not the centrepiece), the colour key.
- **Redundant:** cell 2 (CDP and MCP) repeats the four doors. Cell 8's "step by step" link points back up. That is
  a useful cross-link and should stay.
- **Missing:**
  - the "one binary, every library compiled in" fact. It moved to Get started with the bill of materials, but one
    clause in cell 9 or the section intro would serve company evaluators ("one binary; loads only the system C
    library").
  - The in-page roadmap link (IA-21).
- **Density:** good at 1440. At 390 the drawing's hover-linking does nothing (touch) and the nine stacked cells
  reach about 2,290 px. Target about 1,500: a smaller drawing on phones and two-line cells **[layout pass]**.
- **Position:** fifth, correct.

### 3.7 Roadmap: 0.1, then 0.2 (lines 954-998; y 5,450-6,375; phone about 1,710)
- **One job:** say how far 0.1 is, and what comes next, truthfully and with dates.
- **Primary:** the 0.1 progress (gate plus milestone) and the 0.2 headline (approximate pixels). **Secondary:** the
  done list, the other 0.2 items, "Later".
- **Redundant:** "0 files block" (repeats the proof) and "171 WPT files" (repeats the parts grid) (IA-06).
- **Wrong:** IA-01, IA-03, IA-20. **Missing:** the live source (the milestones), the size of 0.2 (IA-19), any 0.1
  target, which is Q5 and must not be invented.
- **Ideal shape:** 0.1: the gate line, then "65 of 76 issues closed" with a thin meter, then the open issues as 3-4
  grouped lines, then "Done infrastructure" collapsed behind `<details>`. 0.2: the approximate-pixels box, four
  selected items, then the milestone link. About 750 px.
- **Position:** sixth, correct.

### 3.8 Crane Weekly (lines 1001-1043; y 6,375-7,615; phone about 2,100)
- **One job:** show that the project is alive and explained by its builder, playable in place.
- **Primary:** the latest episode. **Secondary:** the older episodes and the playlist link.
- **Redundant:** nothing now. It will be, at 50 cards (IA-14).
- **Missing:**
  - cross-links from episodes to the sections they are about: Ep 4 → `#results`, Ep 3 → the memory cell, Ep 5 →
    the roadmap gate;
  - summaries for episodes 1-3 (IA-28).
- **Ideal length:** about 900 px at 1440 with 4 episodes. **Position:** seventh, correct (user order).

### 3.9 Closing install (lines 1046-1064; y 7,615-8,220)
- **One job:** give anyone who scrolled to the end the same first action.
- **Primary:** the install box. **Secondary:** Get started, the results, GitHub.
- **Missing:** per-path exits (IA-16) and the status facts row (IA-15), which should sit just above it.
- **Density:** right. **Position:** last, correct.

### 3.10 Footer (lines 1068-1078)
- **One job:** a complete index of the site and the project.
- **Missing and stale items:** IA-17, IA-26.

---

## 4. Recommended hierarchy, navigation, cross-links and Get started

### 4.1 Content hierarchy

Wording is indicative; the copy pass owns the final strings.

```
H1  The browser, minus the pixels.                         (keep: user-approved)
    lede: "Crane is a headless web platform engine written in Zig: the WHATWG and W3C
           specifications, implemented algorithm by algorithm on V8."
    [Install the nightly]  box label · Copy                 PRIMARY CTA (copy)
    status line: nightly-YYYY-MM-DD · pre-0.1 · macOS 13+ and Linux (glibc 2.31+), arm64 and x86_64
    links: Read the installer ↗ · Installer options and the four paths → (/get-started/) · Measured in public ↓ (#results)
    figure: overview video (no heading; figcaption)

H2  Four ways to use it                                    #use
    tabs (label / audience word, both visible at every width):
      CLI / command line · MCP / AI agents · CDP / Playwright and Puppeteer · Zig/C / embed
    H3 per panel, same shape: one line → What you need → command → What you get back → CTA
      CTAs: Switches and output → /get-started/#run
            Every client, HTTP and tokens → /get-started/#mcp
            Playwright and Puppeteer, and the limits → /get-started/#cdp
            build.zig and the C ABI → /get-started/#zig

H2  Measured in public, every run                          #results
    H3 Web Platform Tests · H3 Frameworks' own tests · H3 MCP parity · H3 Memory and time
    each: figure · scope line · "<run id> · <run date>" · Read the run ↗

H2  Written from the spec, step by step                    #spec
    tag row: DOM Standard · pre-insert ↗ | src/dom/mutation.zig at 9c073b850, lines 785-813 ↗

H2  What is inside                                         #inside   (rename id from #parts; keep #parts as an alias)
    H3 × 9 cells (1 Pixels … 9 V8 15.7)

H2  Roadmap: 0.1, then 0.2                                 #roadmap
    H3 0.1 · in progress      gate line · milestone meter · open issues by theme · Done (details)
    H3 0.2 · next             The pixels, approximately · selected items · milestone ↗

H2  Crane Weekly                                           #weekly
    H3 per episode (latest + 3) · All episodes ↗

    [status facts row: MIT · pre-0.1 nightlies · platforms · built in public (AGENTS.md) · issues ↗]
H2  Install it in one line.                                #get
    install box · four path links · [Get started] [Read the results] [crane-casa/crane]
```

There is exactly one primary CTA, the install copy. It appears twice, in the hero and the closing band. The header
"Get started" is the persistent secondary. Every external link carries ↗. Each in-page jump says where it goes
(↓ or a section name).

### 4.2 Navigation model

**Desktop (≥960 px), shared by both pages.** On Get started, anchors are prefixed with `/` and "Get started"
carries `aria-current="page"`:

`[mark] CRANE` ··· Install · Use · Results · Spec · Roadmap · Weekly ··· `GitHub` `[Get started]`

- From 860 to 959 px, drop Spec and Weekly (priority order: Get started > Install > Use > Results > Roadmap >
  Weekly > Spec).
- Optional scroll-spy highlight as a progressive enhancement **[P3]**.

**Phone (<860 px):** `[mark] CRANE` ··· `Menu` `[Get started]`. Menu is a `<details>` that works without script:

```
Install
Use: Command line · AI agents (MCP) · Playwright and Puppeteer (CDP) · Zig and C   → #use-cli … #use-zig
Results · Spec · Inside · Roadmap · Weekly
GitHub ↗ · Results site ↗
```

**Footer** (both pages):
- **Use:** Get started, Installer options, Run it, AI agents, Playwright and Puppeteer, Zig and C, Build from
  source.
- **Evidence:** WPT results, Frameworks, Performance, MCP parity.
- **Project:** GitHub, Nightly releases, Roadmap (milestones), Issues, README, AGENTS.md, CONTRIBUTING, Crane
  Weekly, MIT licence.

### 4.3 Cross-links

| From | To | Kind |
|---|---|---|
| Hero status line | `#results` | in-page |
| Hero "Installer options" | `/get-started/#install` | page |
| Each panel CTA | `/get-started/#run`, `#mcp`, `#cdp`, `#zig` | page |
| CDP panel "Not in 0.1" | `/get-started/#limits`; `#roadmap` (CDP part 2, approximate pixels) | page, in-page |
| MCP and CDP panels (instead of numbers) | `#results` parity / frameworks cells | in-page |
| Zig panel "What you need" | toolchain pre-release ↗; V8 prebuilt ↗; `examples/zig-consumer` ↗ | GitHub |
| Proof cells | `/crane/`, `/frameworks/`, `/mcp/`, `/performance/` ↗ | evidence |
| Proof WPT scope | `/crane/#exempt-needs-renderer` (171) ↗ | evidence |
| Spec tag row | DOM Standard anchor ↗; source permalink ↗; AGENTS.md ↗ | spec, GitHub |
| Parts cells | spec ↗, WPT directory page ↗; Pixels → `#roadmap` and issue #53 ↗ | mixed |
| Parts drawing ring "A" | `#spec` (exists) | in-page |
| Roadmap gate | WPT revision history ↗ | evidence |
| Roadmap 0.1 / 0.2 | milestone 0.1 ↗ / milestone 0.2 ↗ | GitHub |
| Weekly episodes | Ep 3 → memory cell, Ep 4 → `#results`, Ep 5 → `#roadmap`; playlist ↗ | in-page, YouTube |
| Closing band | four Get started anchors; Get started; results ↗; GitHub ↗ | mixed |
| Get started (every path) | back to the home proof cell for that path (`/#results`) | page |

### 4.4 Get started: its role and outline

**Role.** The home page is the map; Get started is the route. It is the single page where every path goes from
install to first success, then to its limits and what to do when something fails. It also holds what the user
moved off the home page: the bill of materials and the list of recent nightlies ("revision table"). Its source is
the Crane README of 3 Dec 2026, reorganised by path rather than copied. Drop the drafting costume ("On this
sheet", "Sheet 2 of 2", zone rails, "Fig. 2.x"), per the user's 4 Dec direction.

```
H1  Get started
    status strip: pre-0.1 · latest nightly-YYYY-MM-DD (static + API enhancement) · macOS 13+ / Linux glibc 2.31+, arm64 and x86_64
    on-page index (sticky at desktop, a <details> on phone): the H2s below

H2  Install                                    #install
    one-liner + crane-nightly --version · what the installer does (README §Install a nightly)
    options: --version <tag> · --bin-dir · --modify-path · --list · --rollback · --uninstall · CRANE_INSTALL_DIR
    "command not found": put ~/.local/bin on PATH
    macOS: browser downloads are quarantined; xattr -dr com.apple.quarantine …
    H3 By hand (tag, target, SHA256SUMS check, link)
    H3 Recent nightlies                        #nightlies   (the "revision table": last three tags, dates, links)
    H3 What is in the archive                  #archive     (bill of materials + "every library compiled in")

H2  Run it                                     #run         (also #cli)
    crane-nightly [url] · a real startup transcript · ports 9222 / 9223 · Ctrl-C
    running a nightly and a release side by side: --remote-debugging-port=0 --mcp-port=0

H2  AI agents over MCP                         #mcp         (alias #agents)
    stdio: Claude Code · Codex · Cursor · VS Code · any mcpServers client; absolute paths
    watching what the agent does (shared CDP port, stderr log)
    over HTTP: bearer token, --mcp-token-file / CRANE_MCP_TOKEN, TLS and host flags
    element input without geometry → /mcp/ expected differences

H2  Playwright and Puppeteer over CDP          #cdp         (alias #automate)
    connectOverCDP / connect · launch with executablePath ~/.local/bin/crane-nightly

H2  Embed in Zig or C                          #zig         (alias #embed)
    needs: pinned Zig, V8 15.7.112.43 prebuilt · zig fetch · build.zig · main.zig · C ABI · examples/zig-consumer

H2  Know the limits                            #limits
    no layout list (README §Element input) · slower than browsers, smaller in memory → /#results

H2  When something goes wrong                  #troubleshoot
    crash banner and crash-log paths (macOS / Linux, release / nightly) · --smoke-crash
H2  Report a bug                               #bugs
H2  Update, roll back, uninstall               #update
H2  Build from source                          #source      (pinned Zig, V8 options A/B/C, never a bare zig build)
```

Keep the old ids (`#agents`, `#automate`, `#embed`) as aliases. The site is not deployed yet
**[assumption: no external links exist]**, so a single vocabulary is cheap now: home `#use-mcp` ↔ Get started
`#mcp`.

---

## 5. Content inventory

"Manual" means hand-copied into the HTML. "Script" means the proposed `tools/facts.py` below. "API+" means a
static value written by the script, enhanced in the browser from the GitHub API, following the old site.js pattern.

| # | Fact as shown | Where | Source | As of | Kept current today | Recommended | Goes stale when |
|---|---|---|---|---|---|---|---|
| 1 | `<title>`, meta description | 6-7 | README tagline | static | manual | manual | Positioning changes |
| 2 | H1 "The browser, minus the pixels." | 530 | README, PRODUCT | static | manual | manual | never |
| 3 | Lede: Zig, WHATWG and W3C, algorithm by algorithm, on V8 | 531 | README | static | manual | manual | Engine adapter changes (JSC) |
| 4 | Install one-liner + `crane-nightly --version` | 537-539, 1054-1056 | README §Install a nightly | 3 Dec 2026 | manual, ×2 | manual, one shared snippet | **0.1 tag** (release channel `crane`) |
| 5 | "Pre-0.1 · checked against SHA256SUMS" | 536 | README | 3 Dec | manual | script (switches once the releases API lists a non-prerelease) | 0.1 tag |
| 6 | "macOS and Linux · arm64 and x86_64" | 542, 1053 | README asset table | 3 Dec | manual ×2 | manual; add macOS 13+ / glibc 2.31+ | Target added or dropped |
| 7 | Latest nightly tag | absent | GitHub releases | nightly-2026-12-04 (4 Dec) | none | **API+** | **Daily** |
| 8 | Overview video id / "coming soon" | 547-560 | PRODUCT Media | 4 Dec | manual (`data-youtube`) | manual | **Video published** |
| 9 | CLI: daemon, `about:blank`, Ctrl-C, startup output, ports 9222 / 9223/mcp | 585-591, 604 | README §CLI | 3 Dec | manual | manual | Default ports or banner change |
| 10 | "a release will be `crane`" | 585 | README | 3 Dec | manual | manual | 0.1 tag |
| 11 | MCP: "64 of its 66 are built in" | 619, 965 | README; /mcp/ | 3 Dec | manual ×2 | script, one place | **Each MCP run**; chrome-devtools-mcp bump |
| 12 | MCP parity 98/112, 14 expected, 0 unexpected | 620, 739-740 | /mcp/ (undated); README says 106/120 for 3 Dec | **conflicting** | manual ×2 | script, one place, run date from the generator | **Each MCP run** (now) |
| 13 | chrome-devtools-mcp 1.13.0; tools 40 / 6 / 8 / 10 / 2 | 741 | /mcp/ | page undated | manual | script | Upstream version bump |
| 14 | `claude mcp add …`; mcpServers JSON | 628-640 | README §MCP | 3 Dec | manual | manual | Binary name at 0.1 |
| 15 | Playwright / Puppeteer connect lines | 662-667 | README | 3 Dec | manual | manual | rarely |
| 16 | Frameworks 19,672/19,692; Chrome 19,792/19,804; six names | 654, 728-734 | /frameworks/ (runs 14-23 Nov; Crane 67ec28b39, 7a598a88c4b) | **misdated "3 Dec"** | manual ×2 | script, one place | Each frameworks run |
| 17 | "Not in 0.1: layout … clientX/Y 0" | 655, 905, 984 | README; roadmap approx-layout | 3 Dec | manual ×3 | manual (scope, by design) | **0.2** |
| 18 | C ABI thread-safe; V8 15.7.112.43; `-Dv8-dir` | 676, 681 | README §Embedding | 3 Dec | manual | manual | **V8 bump** |
| 19 | `zig fetch … #main`; main.zig; "ran 42" | 680, 689-701 | README | 3 Dec | manual | manual (Q12: pin to a tag?) | API change; 0.1 tag |
| 20 | Pinned Zig 0.17.1-dev+77c319a0f0 | absent (IA-09) | README | 3 Dec | n/a | manual | Zig pin change |
| 21 | WPT 1,908,500 / 1,916,620; 15,126 files; 72 suites; 8,120 not; 99.576% | 719-722 | /crane/ gen 242 | 3 Dec 2026 | manual | **script** | **Each generation** (242 since 19 Sep) |
| 22 | "0 files block" | 720, 963 | /crane/ gen 242 | 3 Dec | manual ×2 | script, one place | Each generation |
| 23 | `encoding/` 60% of subtests; scope "testharness only" | 723 | /crane/ | 3 Dec | manual | script (share); manual (scope, fix IA-23) | Worklist change |
| 24 | "Generation 242 · 3 Dec 2026" | 724 | /crane/ | 3 Dec | manual | script | Each generation |
| 25 | Memory 5-28%, time 196-350%; per-browser table | 747-759 | /performance/ round 13 | 3 Dec 2026 | manual | script | **Each perf round** (rounds 0-13 since 6 Nov) |
| 26 | 58-63 workloads; Apple M4 Pro; ReleaseSafe | 761 | /performance/ | 3 Dec | manual | script | Method change |
| 27 | Proof head "Copied … on 3 December 2026" | 714 | the refresh | 3 Dec | manual | script (refresh date) | Every refresh |
| 28 | DOM pre-insert steps 1-5 | 785-806 | DOM Standard | living | manual | manual | Spec edit (rare) |
| 29 | "§ 4.2.5" | 777 | Crane source comment | **wrong: 4.2.3 today** | manual | drop the number | Spec renumbering |
| 30 | Source permalink 9c073b850 L785-813 | 778 | crane repo | 3 Dec (pinned) | manual | manual (pinned) | never breaks; drifts from main |
| 31 | webref-generated bindings; impls boundary lint; AGENTS.md | 810-811 | README §Architecture | 3 Dec | manual | manual | rarely |
| 32 | Nine parts and one-line scopes; "Eight ship in 0.1" | 822, 903-947 | README, PRODUCT | 3 Dec | manual | manual | Scope change; 0.2 |
| 33 | "171 WPT files wait" | 906, 984 | /crane/ #exempt-needs-renderer | gen 242 | manual ×2 | script, one place | Each generation |
| 34 | Per-suite WPT links (accname/, html/, fetch/, service-workers/, css/, dom/, webidl/) | 916-946 | results site | 200 on 4 Dec | manual | manual + link check in script | Results site restructure |
| 35 | "V8 15.7 … Chrome 157's" | 944-945 | README | 3 Dec | manual | manual | **V8 bump** |
| 36 | Roadmap "as of 1 December 2026" | 958 | roadmap.toml d186db350 | 1 Dec | manual | script (milestones + toml commit date) | Every roadmap edit |
| 37 | Gate "held since 22 November" | 963 | **false** per revision history | — | manual | script-checked or removed | — |
| 38 | 0.1 in-progress items (MCP 64/66 webmcp; WebAuthn) | 965-966 | roadmap.toml (stale since 28 Nov / 1 Dec) | **wrong** | manual | script from milestone 0.1 | Daily |
| 39 | "Done · 6 items" + six lines | 969-976 | roadmap.toml | 1 Dec | manual | manual lines, script count (milestone) | 0.1 tag |
| 40 | 0.2 items (5) + "Later: Wasm ESM" | 986-993 | roadmap.toml | 1 Dec | manual | manual selection + script count (milestone 0.2: 38 open) | Re-planning |
| 41 | Weekly: 6 ids, titles, date ranges, summaries (Ep 4-6), covers | 1008-1040 | PRODUCT Media; `crane_explainer/videos/*/facts.json` (`range.label`) | 4 Dec | manual | script reads facts.json + YouTube oEmbed; covers manual | **Weekly** |
| 42 | Playlist link | 1005, 1076 | PRODUCT | 4 Dec | manual | manual | never |
| 43 | Closing installer description | 1049 | README | 3 Dec | manual | manual | Installer behaviour change |
| 44 | Footer "Pre-0.1: nightly builds of main", "MIT licence, © 2025 Brian Cardarella", "Run crane" | 1072-1074 | LICENSE, README | 3 Dec | manual | manual ("Pre-0.1" via script) | 0.1 tag; IA-17 label |
| 45 | Milestone 0.1 65/76 closed; 0.2 38 open | absent | GitHub API | 4 Dec | n/a | script | Daily |

**What goes stale, by trigger**
- **Every run or day:** rows 7, 11-13, 16, 21-27, 33, 36, 38, 45.
- **Every week:** row 41.
- **When the video is published:** row 8.
- **At the 0.1 tag:** rows 4, 5, 10, 14, 19, 39, 44. "Pre-0.1" appears in about 6 places; the roadmap columns
  shift to 0.2 → 0.3; the release channel `crane` arrives beside `crane-nightly`.
- **At a V8 or Zig bump:** rows 18, 20, 35.
- **At 0.2 (approximate layout):** row 17 everywhere.
- **Already stale or wrong on 4 Dec:** rows 12, 16, 29, 37, 38.

**Recommended mechanism (no build step, no Node; it follows `tools/drawings.py`)**
- `tools/facts.py` rewrites marked regions in place, `<!--fact:wpt:start--> … <!--fact:wpt:end-->`, so the pages
  stay plain HTML. It reads three sources:
  1. The results site. The ideal is a `summary.json` written by `crane/tools/wpt_site` next to the pages, with
     figure, run id, run date and URL for each of the four proofs (Q3). Until then, parse the HTML.
  2. The GitHub API: the latest nightly tag and date, and milestone counts and open issues.
  3. The Weekly `facts.json` files, or a small `data/weekly.json` the user edits when crane_explainer is not
     beside the site.
- **It fails loudly** when a source carries no date, when a "since"/"first" claim does not match the revision
  history, or when a linked per-suite page does not return 200. That is the G2 gate.
- **Cadence:** run it before every deploy. A scheduled GitHub Action that commits the refreshed facts is optional
  (Q12).
- **Client side:** only the nightly tag is enhanced, with the static value as the fallback.

---

## 6. Open questions only the user can answer

1. **Domain and home.** Where will crane-www live, relative to `crane-casa.github.io/crane/` (the results site)?
   This decides the nav labels ("Results" vs "Evidence ↗") and whether GitHub referrer counts can tell the two
   sites apart (G3 signal).
2. **Analytics.** None, or a cookie-free counter (for example GoatCounter or Plausible)? Without one, the G1, G3
   and G5 signals are limited to the GitHub and YouTube APIs.
3. **MCP and frameworks dates.** Will the newer MCP run (README: 106/120 on 3 Dec) be published so the site and
   the README agree? May the results generator print a run date and commit on `/mcp/` and `/frameworks/`, and
   write a small `summary.json` for the site to read?
4. **Roadmap source.** Should the home roadmap come from the GitHub milestones (live, scriptable, already the
   tracker by roadmap.toml's own note) and keep `roadmap.toml` only for the done infrastructure?
5. **0.1 timing.** Is there a date, or a stated condition (for example "when milestone 0.1 is closed and the gate
   holds"), that the site may publish? It must not be invented.
6. **The video slot until the overview exists.** Keep the large placeholder, collapse it to a caption, or play the
   latest Crane Weekly in the hero slot?
7. **C embedding from the nightly.** Is the archive's `lib/libcrane.a` self-contained (V8 inside), so a C program
   can link it without building V8? That decides what the Zig/C door says.
8. **Agent-driven development.** Should "developed in public by people and agents (AGENTS.md)" be stated
   prominently? It is distinctive, and it is a question companies will ask.
9. **Weekly titles.** Which titles are canonical, the site's ("Audit week", "Past 1.9 million") or YouTube's ("Audits
   Week", "1.9 Million Web Platform Tests")?
10. **Company facts.** Who is named as maintainer or contact? Is there a security contact (the repo has no
    SECURITY.md) to cite next to the MCP token and loopback notes?
11. **Agent-readable entry.** Add `/llms.txt`, or a plain-text "install and connect" page, for the MCP audience?
12. **Refresh and pinning.** Run `tools/facts.py` by hand before deploys, or on a scheduled Action that commits?
    Should the Zig snippet keep `#main` or pin to the latest nightly tag?
13. **CLI transcript.** May a real `crane-nightly https://example.com` run be captured, labelled with its nightly
    tag, for the CLI door (IA-22)?
