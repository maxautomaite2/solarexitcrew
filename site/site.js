/* ---------- Motion and navigation (runs on every page) ---------- */
(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // sticky header shadow
  var head = document.querySelector(".site-head");
  var onScroll = function () { if (head) head.classList.toggle("scrolled", window.scrollY > 8); };
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();

  // mobile menu
  var toggle = document.querySelector(".nav-toggle"), nav = document.getElementById("site-nav");
  if (toggle && nav) {
    var setOpen = function (open) { nav.classList.toggle("open", open); toggle.setAttribute("aria-expanded", open ? "true" : "false"); };
    toggle.addEventListener("click", function () { setOpen(!nav.classList.contains("open")); });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setOpen(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") setOpen(false); });
    document.addEventListener("click", function (e) { if (!e.target.closest(".site-head")) setOpen(false); });
  }

  // scroll reveal: only for elements below the first screen, so the page is complete at rest
  var SEL = [".chapters li", ".band .grid3 > div", ".faq details", ".cards > a", ".related a", ".prose > h2", ".prose > .table-wrap",
    ".prose > .callout", ".prose > .cta-box", ".prose > .letter", ".prose > .answer", ".prose > ol.steps", ".hub", ".band h2", ".chapters h2",
    ".site-foot .cols > div", ".legal .prose > h2"].join(",");
  var els = Array.prototype.slice.call(document.querySelectorAll(SEL));
  if (!reduce && "IntersectionObserver" in window) {
    var vh = window.innerHeight || 800;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    els.forEach(function (el) {
      if (el.getBoundingClientRect().top < vh * 0.92) return;          // already on screen: leave as is
      var sibs = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
      el.style.setProperty("--d", Math.min(sibs, 5) * 80 + "ms");
      el.classList.add("reveal");
      io.observe(el);
    });
  }

  // highlight the current section in "On this page"
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll(".toc a[href^='#']"));
  if (tocLinks.length && "IntersectionObserver" in window) {
    var byId = {};
    tocLinks.forEach(function (a) { byId[a.getAttribute("href").slice(1)] = a; });
    var tio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        tocLinks.forEach(function (a) { a.classList.remove("active"); });
        var a = byId[e.target.id]; if (a) a.classList.add("active");
      });
    }, { rootMargin: "-20% 0px -70% 0px" });
    Object.keys(byId).forEach(function (id) { var h = document.getElementById(id); if (h) tio.observe(h); });
  }
})();

/* ---------- Mini quiz on the eligibility card: 3 taps, a short check, then the partner's form ---------- */
(function () {
  "use strict";
  var track = function (name, data) {
    try { if (window.fbq) window.fbq("trackCustom", name, data || {}); } catch (e) {}
    try { if (window.AhrefsAnalytics && window.AhrefsAnalytics.sendEvent) window.AhrefsAnalytics.sendEvent(name); } catch (e) {}
  };
  var started = false;
  // first-touch source for this visit, kept for the quiz log
  var SK = "sec_src", src = {};
  try { src = JSON.parse(sessionStorage.getItem(SK) || "null") || {}; } catch (e) {}
  if (!src.set) {
    var qs = new URLSearchParams(location.search);
    src = { set: 1, ref: document.referrer && document.referrer.indexOf(location.host) < 0 ? document.referrer : "",
            utm_source: qs.get("utm_source") || "", utm_medium: qs.get("utm_medium") || "", utm_campaign: qs.get("utm_campaign") || "" };
    try { sessionStorage.setItem(SK, JSON.stringify(src)); } catch (e) {}
  }
  var log = function (ans) {
    var body = JSON.stringify({ signed: ans.signed, type: ans.type, misled: ans.misled,
      page: (location.pathname.split("/").pop() || "index").replace(/\.html$/, "") || "index",
      mobile: window.matchMedia("(max-width: 760px)").matches, ref: src.ref,
      utm_source: src.utm_source, utm_medium: src.utm_medium, utm_campaign: src.utm_campaign });
    try {
      if (navigator.sendBeacon && navigator.sendBeacon("/api/quiz-log", new Blob([body], { type: "text/plain" }))) return;
      fetch("/api/quiz-log", { method: "POST", body: body, keepalive: true });
    } catch (e) {}
  };
  Array.prototype.forEach.call(document.querySelectorAll("[data-mq]"), function (card) {
    var mq = card.querySelector(".mq"), fb = card.querySelector(".mq-fallback");
    if (!mq) return;
    mq.hidden = false; if (fb) fb.hidden = true;
    var steps = mq.querySelectorAll(".mq-step"), bar = mq.querySelector(".mq-bar i"), ans = {};
    var show = function (n) {
      Array.prototype.forEach.call(steps, function (s) { s.hidden = s.getAttribute("data-step") !== String(n); });
      if (bar) bar.style.width = Math.min(100, (n - 1) * 34) + "%";
    };
    var finish = function () {
      show(4);
      track("QuizComplete", ans);
      log(ans);
      var items = mq.querySelectorAll(".mq-list li"), i = 0;
      var tick = setInterval(function () {
        if (i < items.length) { items[i].classList.add("ok"); i++; return; }
        clearInterval(tick);
        var link = mq.querySelector(".mq-link"), url = link.getAttribute("href");
        var code = [ans.signed, ans.type, ans.misled].join("_");
        try { var u = new URL(url, location.href); u.searchParams.set("sub2", code);
          var via = src.utm_source || (src.ref ? (function () { try { return new URL(src.ref).hostname.replace(/^www\./, ""); } catch (e) { return "ref"; } })() : "direct");
          u.searchParams.set("sub3", (via + (src.utm_campaign ? "-" + src.utm_campaign : "")).slice(0, 60)); url = u.toString(); link.href = url; } catch (e) {}
        mq.querySelector(".mq-urgent").hidden = ans.signed !== "2w";
        show(5);
        setTimeout(function () { if (url.indexOf("#offer-link-missing") >= 0) return; track("PartnerRedirect", ans); location.href = url; }, ans.signed === "2w" ? 2600 : 1800);
      }, 650);
    };
    mq.addEventListener("click", function (e) {
      var b = e.target.closest(".mq-opt"); if (!b) return;
      if (!started) { started = true; track("QuizStart"); }
      ans[b.getAttribute("data-q")] = b.getAttribute("data-v");
      var q = b.getAttribute("data-q");
      if (q === "misled") finish(); else show(q === "signed" ? 2 : 3);
    });
    mq.querySelector(".mq-link").addEventListener("click", function () { track("PartnerRedirect", ans); });
    show(1);
  });
})();
