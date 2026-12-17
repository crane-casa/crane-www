# Tested facts (2026-12-04, crane-nightly 2026-12-04 (11515eab1), macos-arm64)

Installed with the one-line installer into a temporary prefix (CRANE_INSTALL_DIR, --bin-dir); removed afterwards.

## 1. Does the nightly's libcrane.a stand alone?
No. `lib/libcrane.a` (234 MB, ReleaseSafe, unstripped) defines Crane's own code but leaves V8 and the C libraries
undefined: 339 undefined `v8::` symbols (e.g. `v8::Uint8Array::New`, `v8::StackTrace::CurrentStackTrace`) and
`_curl_easy_init` undefined. Cause: `crane-lib-release` in crane's build.zig is `addLibrary(.linkage = .static)` with
`engine.link(...)`; a Zig static library records but does not absorb its link inputs.
Consequence for the site: a C program cannot link the nightly's libcrane.a alone; it also needs the V8 15.7.112.43
static archive and Crane's other C dependencies. The supported embedding path is the Zig package
(`zig fetch --save git+https://github.com/crane-casa/crane#main` with `-Dv8-dir=<unpacked V8 archive>`), which links
everything. (Possible Crane issue: ship a self-contained libcrane.a, or document the link line.)

## 2. Playwright and Puppeteer over CDP without layout
Demo: a data: page with a button, a link and an input; daemon `crane-nightly --remote-debugging-port=9333 --mcp-port=0`.

| Call | Result |
|---|---|
| Playwright `connectOverCDP`, `page.goto`, `page.title` | OK |
| Playwright `page.evaluate(() => 6 * 7)` | OK (42) |
| Playwright `page.click('#b')`, `locator.click()` | FAIL: timeout (waits for visibility) |
| Playwright `locator.click({ force: true })` | FAIL: "Element is not visible" |
| Playwright `page.fill('#i', ...)` | FAIL: timeout |
| Playwright `locator.fill(..., { force: true })` | OK |
| Playwright `locator.pressSequentially(...)` | OK |
| Playwright `locator.dispatchEvent('click')` | OK (handler ran) |
| Playwright `isVisible()` / `boundingBox()` | false / null |
| Puppeteer `connect`, `page.goto`, `page.type` | OK |
| Puppeteer `page.click`, `locator.click` | FAIL ("not clickable" / timeout) |

Consequence for the site: never imply that Playwright/Puppeteer clicks work today. Navigation, evaluation, typing and
DOM-level events work; geometry-based actions (click, hover, actionability waits) need layout, which is the 0.2
approximate-layout item. MCP's own `click`/`fill` tools act on the element without geometry (README) and are the better
path for agents. The CDP use case should show goto + evaluate (and dispatchEvent / force fill), and say plainly why clicks
need 0.2.
