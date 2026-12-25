/* Crane: the site's one script. Everything here enhances pages that are complete without it. */
(function () {
  "use strict";
  var doc = document;
  var REPO = "https://api.github.com/repos/crane-casa/crane";

  // One polite status region for every announcement (Copy, mostly).
  var status = doc.createElement("p");
  status.className = "vh";
  status.setAttribute("role", "status");
  status.setAttribute("aria-live", "polite");
  doc.body.appendChild(status);
  function announce(text) {
    status.textContent = "";
    setTimeout(function () { status.textContent = text; }, 50);
  }
  var isMac = /Mac|iPhone|iPad/.test((navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || "");
  var copyKey = isMac ? "⌘C" : "Ctrl+C";

  // Copy: write to the clipboard, or select the text and say which key copies it.
  doc.querySelectorAll("button.copy").forEach(function (b) {
    var lbl = b.querySelector(".lbl"), what = b.getAttribute("data-what") || "the command", t;
    b.addEventListener("click", function () {
      var text = b.getAttribute("data-copy");
      function reset() { clearTimeout(t); t = setTimeout(function () { b.classList.remove("done"); lbl.textContent = "Copy"; }, 2000); }
      function ok() { b.classList.add("done"); lbl.textContent = "Copied"; announce("Copied " + what + "."); reset(); }
      function fail() {
        var pre = b.closest(".install, .code").querySelector("pre:not([hidden])");
        var r = doc.createRange(); r.selectNodeContents(pre);
        var s = getSelection(); s.removeAllRanges(); s.addRange(r);
        lbl.textContent = "Press " + copyKey;
        announce("Could not copy. The text is selected: press " + copyKey + ".");
        reset();
      }
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(ok, fail); else fail();
    });
  });

  // The phone menu closes once a link in it is followed.
  doc.querySelectorAll("details.menu").forEach(function (m) {
    m.addEventListener("click", function (e) { if (e.target.closest("a")) m.open = false; });
    doc.addEventListener("keydown", function (e) { if (e.key === "Escape" && m.open) { m.open = false; m.querySelector("summary").focus(); } });
    doc.addEventListener("click", function (e) { if (m.open && !m.contains(e.target)) m.open = false; });
  });

  // Get started's index: open beside the text on wide screens, a closed disclosure on narrow ones.
  var toc = doc.querySelector("details.toc");
  if (toc) {
    var wide = matchMedia("(min-width: 960px)");
    var fit = function () { toc.open = wide.matches; };
    fit();
    wide.addEventListener("change", fit);
    toc.addEventListener("click", function (e) { if (!wide.matches && e.target.closest("a")) toc.open = false; });
  }

  // Tablists: ARIA tabs with arrow keys, Home and End. The path switcher (data-tabs) is also selected from the
  // URL's hash; without script every path panel shows, in order. An install box's Release and Nightly tabs
  // (data-tabs="channel") also show the label and Copy button marked data-for the selected panel.
  doc.querySelectorAll("[data-tabs]").forEach(function (seg) {
    var tabs = [].slice.call(seg.querySelectorAll("button"));
    var box = seg.closest(".install");
    seg.setAttribute("role", "tablist");
    tabs.forEach(function (tab) {
      var panel = doc.getElementById(tab.dataset.panel);
      tab.setAttribute("role", "tab");
      tab.setAttribute("aria-controls", panel.id);
      panel.setAttribute("role", "tabpanel");
      panel.setAttribute("aria-labelledby", tab.id);
      panel.tabIndex = 0;
    });
    var select = function (tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute("aria-selected", String(on));
        t.tabIndex = on ? 0 : -1;
        doc.getElementById(t.dataset.panel).hidden = !on;
      });
      if (box) box.querySelectorAll("[data-for]").forEach(function (el) { el.hidden = el.dataset.for !== tab.dataset.panel; });
      if (focus) tab.focus();
    };
    tabs.forEach(function (tab, i) {
      tab.addEventListener("click", function () { select(tab, false); });
      tab.addEventListener("keydown", function (e) {
        var step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
        if (step) { e.preventDefault(); select(tabs[(i + step + tabs.length) % tabs.length], true); }
        else if (e.key === "Home") { e.preventDefault(); select(tabs[0], true); }
        else if (e.key === "End") { e.preventDefault(); select(tabs[tabs.length - 1], true); }
      });
    });
    if (seg.dataset.tabs) { select(tabs[0], false); return; }
    var fromHash = function () {
      var t = tabs.filter(function (x) { return "#" + x.dataset.panel === location.hash; })[0];
      if (t) { select(t, false); seg.scrollIntoView({ block: "start" }); }
      return t;
    };
    if (!fromHash()) select(tabs[0], false);
    addEventListener("hashchange", fromHash);
  });

  // The drawing and the parts grid: a cell and its plate lift together. The cells carry focus and the links;
  // the plates answer the pointer only, so the drawing adds no tab stops.
  var plates = {}, cells = {}, pinned = null;
  doc.querySelectorAll(".exploded .plate").forEach(function (p) { plates[p.dataset.part] = p; });
  doc.querySelectorAll(".pc[data-part]").forEach(function (c) { cells[c.dataset.part] = c; });
  var paint = function (id) {
    id = id || pinned;
    Object.keys(plates).forEach(function (k) { plates[k].classList.toggle("is-active", k === id); });
    Object.keys(cells).forEach(function (k) { cells[k].classList.toggle("is-active", k === id); });
  };
  Object.keys(cells).forEach(function (id) {
    var c = cells[id];
    c.addEventListener("pointerenter", function () { paint(id); });
    c.addEventListener("pointerleave", function () { paint(null); });
    c.addEventListener("focusin", function () { paint(id); });
    c.addEventListener("focusout", function () { paint(null); });
  });
  var drawing = doc.querySelector(".exploded");
  if (drawing) {
    var partAt = function (e) { var g = e.target.closest && e.target.closest(".plate"); return g ? g.dataset.part : null; };
    drawing.addEventListener("pointerover", function (e) { if (e.pointerType === "mouse") paint(partAt(e)); });
    drawing.addEventListener("pointerleave", function (e) { if (e.pointerType === "mouse") paint(null); });
    drawing.addEventListener("click", function (e) { var id = partAt(e); pinned = id === pinned ? null : id; paint(id); });
  }

  // Video facades: nothing loads from YouTube until someone presses play; a link stays for blocked embeds.
  function player(id, title, autoplay) {
    var f = doc.createElement("iframe");
    f.src = "https://www.youtube-nocookie.com/embed/" + id + "?rel=0" + (autoplay ? "&autoplay=1" : "");
    f.title = title;
    f.allow = "accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; fullscreen";
    f.allowFullscreen = true;
    return f;
  }
  function fallback(href) {
    var p = doc.createElement("p"); p.className = "fallback";
    var a = doc.createElement("a"); a.href = href; a.className = "ext"; a.textContent = "Not playing? Watch on YouTube";
    p.appendChild(a); return p;
  }
  function playInPlace(a) {
    a.addEventListener("click", function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
      e.preventDefault();
      var box = doc.createElement("div"); box.className = "media";
      var f = player(a.dataset.play, a.getAttribute("aria-label").replace(/^Play /, ""), true);
      box.appendChild(f);
      a.replaceWith(box);
      box.insertAdjacentElement("afterend", fallback(a.href));
      f.focus();
    });
  }
  doc.querySelectorAll("a[data-play]").forEach(playInPlace);


  // Live GitHub facts: the newest nightly tag and the star count. The static values stay on any failure.
  function cached(key, url, ttl, done) {
    var hit = null;
    try { hit = JSON.parse(sessionStorage.getItem(key) || "null"); } catch (e) { hit = null; }
    if (hit && Date.now() - hit.at < ttl) { done(hit.v); return; }
    fetch(url, { headers: { Accept: "application/vnd.github+json" } })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (v) {
        try { sessionStorage.setItem(key, JSON.stringify({ at: Date.now(), v: v })); } catch (e) { /* private mode */ }
        done(v);
      })
      .catch(function () { /* keep what the page says */ });
  }
  var starEls = doc.querySelectorAll("[data-stars]");
  if (starEls.length) {
    cached("crane-repo", REPO, 30 * 60 * 1000, function (repo) {
      var n = repo && typeof repo.stargazers_count === "number" ? repo.stargazers_count : null;
      if (n === null) return;
      var text = n.toLocaleString("en");
      starEls.forEach(function (el) {
        el.textContent = text;
        el.hidden = false;
        var a = el.closest("a");
        if (a) a.setAttribute("aria-label", "Star Crane on GitHub (" + text + (n === 1 ? " star)" : " stars)"));
      });
    });
  }
})();
