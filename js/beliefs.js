(function () {
  var root = document.querySelector(".ibf-wwb");
  if (!root) return;

  function pad() {
    if (window.innerWidth >= 960) {
      root.style.removeProperty("--ibf-mobile-pad");
      return;
    }
    root.style.setProperty("--ibf-mobile-pad", "22px");
  }

  pad();
  window.addEventListener("resize", pad);

  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function go(id) {
    var el = document.getElementById(id);
    if (!el) return;
    el.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
    if (history.replaceState) history.replaceState(null, "", "#" + id);
  }

  root.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a || !root.contains(a)) return;
    var id = a.getAttribute("href").slice(1);
    if (id && document.getElementById(id)) {
      e.preventDefault();
      go(id);
    }
  });

  var sel = root.querySelector("#ibf-toc-select");
  if (sel) {
    sel.addEventListener("change", function () {
      if (sel.value) go(sel.value);
    });
  }

  var links = [].slice.call(root.querySelectorAll(".ibf-side a[data-target]"));
  var targets = links
    .map(function (a) {
      var id = a.getAttribute("data-target");
      return id === "believe" ? document.getElementById("believe-h") : document.getElementById(id);
    })
    .filter(Boolean);

  if (!targets.length) return;

  var current = null;

  function update() {
    var line = Math.min(window.innerHeight * 0.35, 260);
    var idx = 0;
    for (var i = 0; i < targets.length; i++) {
      if (targets[i].getBoundingClientRect().top <= line) idx = i;
    }
    if (window.innerHeight + window.pageYOffset >= document.documentElement.scrollHeight - 4) {
      idx = targets.length - 1;
    }
    if (idx === current) return;
    current = idx;
    links.forEach(function (a, i) {
      a.classList.toggle("is-active", i === idx);
      if (i === idx) a.setAttribute("aria-current", "true");
      else a.removeAttribute("aria-current");
    });
    if (sel) {
      var id = links[idx].getAttribute("data-target");
      for (var j = 0; j < sel.options.length; j++) {
        if (sel.options[j].value === id) sel.selectedIndex = j;
      }
    }
  }

  if ("IntersectionObserver" in window) {
    var th = [];
    for (var k = 0; k <= 20; k++) th.push(k / 20);
    var io = new IntersectionObserver(update, { rootMargin: "0px 0px -40% 0px", threshold: th });
    targets.forEach(function (t) {
      io.observe(t);
    });
    window.addEventListener(
      "scroll",
      function () {
        if (window.requestAnimationFrame) requestAnimationFrame(update);
        else update();
      },
      { passive: true }
    );
  }

  update();
})();
