(function () {
  var cfg = window.IM4US || {};
  function waUrl(msg) {
    var base = cfg.whatsapp ? "https://wa.me/" + cfg.whatsapp : "https://wa.me/";
    return base + "?text=" + encodeURIComponent(msg || cfg.hello || "");
  }
  // WhatsApp links: data-wa holds the pre-typed message
  document.querySelectorAll("[data-wa]").forEach(function (a) {
    a.href = waUrl(a.getAttribute("data-wa"));
    a.target = "_blank";
    a.rel = "noopener";
  });

  // mobile menu
  var mb = document.querySelector(".menu-btn"), mn = document.querySelector(".mnav");
  if (mb && mn) mb.addEventListener("click", function () {
    var open = mn.classList.toggle("open");
    mb.setAttribute("aria-expanded", open);
    mb.textContent = open ? "Close" : "Menu";
    document.body.style.overflow = open ? "hidden" : "";
  });

  // reveal on scroll
  var io = "IntersectionObserver" in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
  }, { rootMargin: "0px 0px -8% 0px" }) : null;
  document.querySelectorAll(".reveal").forEach(function (el) { io ? io.observe(el) : el.classList.add("in"); });

  // muted loops: load only when visible, never on data saver or reduced motion
  var save = (navigator.connection && navigator.connection.saveData) || matchMedia("(prefers-reduced-motion: reduce)").matches;
  var vids = document.querySelectorAll("video[data-src]");
  if (!save && vids.length && "IntersectionObserver" in window) {
    var vo = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting) {
          if (!v.src) { v.src = v.getAttribute("data-src"); v.muted = true; }
          var p = v.play(); if (p && p.catch) p.catch(function () {});
        } else if (v.src) v.pause();
      });
    }, { threshold: 0.25 });
    vids.forEach(function (v) { vo.observe(v); });
  }

  // contact form -> WhatsApp
  var f = document.getElementById("wa-form");
  if (f) {
    var topic = "";
    f.querySelectorAll(".chips button").forEach(function (b) {
      b.addEventListener("click", function () {
        f.querySelectorAll(".chips button").forEach(function (o) { o.setAttribute("aria-pressed", "false"); });
        b.setAttribute("aria-pressed", "true");
        topic = b.getAttribute("data-topic");
      });
    });
    var pre = new URLSearchParams(location.search).get("topic");
    if (pre) { var pb = f.querySelector('.chips button[data-topic="' + pre + '"]'); if (pb) pb.click(); }
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var d = new FormData(f), lines = ["Hello INCLUDE ME 4US,"];
      if (topic) lines.push("I would like to " + topic + ".");
      if (d.get("name")) lines.push("My name: " + d.get("name"));
      if (d.get("who")) lines.push("I am: " + d.get("who"));
      if (d.get("place")) lines.push("Where I am: " + d.get("place"));
      if (d.get("msg")) lines.push("", d.get("msg"));
      window.open(waUrl(lines.join("\n")), "_blank", "noopener");
    });
  }
})();
