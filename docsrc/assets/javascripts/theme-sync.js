/* Sync marketing data-theme with Material color scheme (shared localStorage key). */
(function () {
  var STORAGE = "yeetngreet-site-theme";
  var root = document.documentElement;

  var MOON_ICON =
    '<svg class="theme-icon" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 14.3A8.5 8.5 0 1 1 9.7 3 7 7 0 0 0 21 14.3z"/></svg>';
  var SUN_ICON =
    '<svg class="theme-icon" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M3 12h2M19 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4"/></svg>';

  function apply(theme) {
    var light = theme !== "dark";
    root.setAttribute("data-theme", light ? "light" : "dark");
    if (document.body) {
      document.body.setAttribute("data-md-color-scheme", light ? "default" : "slate");
    }
    document.querySelectorAll(".theme-toggle").forEach(function (btn) {
      btn.innerHTML =
        (light ? MOON_ICON : SUN_ICON) +
        '<span class="theme-toggle-label">' +
        (light ? "Dark" : "Light") +
        "</span>";
    });
  }

  var saved = localStorage.getItem(STORAGE);
  apply(saved === "dark" || saved === "light" ? saved : "light");

  function bindTheme() {
    document.querySelectorAll(".theme-toggle").forEach(function (btn) {
      if (btn.dataset.ygBound) return;
      btn.dataset.ygBound = "1";
      btn.addEventListener("click", function () {
        var next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
        localStorage.setItem(STORAGE, next);
        apply(next);
      });
    });
  }

  function bindImageZoom() {
    if (window.matchMedia("(max-width: 640px)").matches === false) return;
    document.querySelectorAll(".md-typeset img").forEach(function (img) {
      if (img.dataset.ygZoomBound) return;
      if (img.closest("a")) return;
      img.dataset.ygZoomBound = "1";
      img.style.cursor = "zoom-in";
      img.addEventListener("click", function () {
        window.open(img.currentSrc || img.src, "_blank", "noopener,noreferrer");
      });
    });
  }


  function closeDocsDrawer() {
    var drawer = document.getElementById("__drawer");
    if (drawer && drawer.checked) {
      drawer.checked = false;
      drawer.dispatchEvent(new Event("change", { bubbles: true }));
    }
  }

  function bindDrawerEscape() {
    if (document.documentElement.dataset.ygDrawerEsc) return;
    document.documentElement.dataset.ygDrawerEsc = "1";
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") closeDocsDrawer();
    });
  }

  function bind() {
    bindTheme();
    bindImageZoom();
    bindDrawerEscape();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bind);
  } else {
    bind();
  }

  if (typeof document$ !== "undefined" && document$.subscribe) {
    document$.subscribe(function () {
      apply(localStorage.getItem(STORAGE) || "light");
      bind();
    });
  }
})();
