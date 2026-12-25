/* Shared site theme + mobile nav: light default, key yeetngreet-site-theme */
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

  function closeNav(toggle, nav) {
    if (!toggle || !nav) return;
    toggle.setAttribute("aria-expanded", "false");
    nav.classList.remove("is-open");
    document.body.classList.remove("nav-open");
  }

  function openNav(toggle, nav) {
    toggle.setAttribute("aria-expanded", "true");
    nav.classList.add("is-open");
    document.body.classList.add("nav-open");
  }

  function bindNav() {
    var toggle = document.querySelector(".nav-toggle");
    var nav = document.getElementById("site-nav");
    if (!toggle || !nav || toggle.dataset.ygNavBound) return;
    toggle.dataset.ygNavBound = "1";

    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      if (open) closeNav(toggle, nav);
      else openNav(toggle, nav);
    });

    nav.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        closeNav(toggle, nav);
      });
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") closeNav(toggle, nav);
    });

    document.addEventListener("click", function (event) {
      if (!nav.classList.contains("is-open")) return;
      if (nav.contains(event.target) || toggle.contains(event.target)) return;
      closeNav(toggle, nav);
    });

    window.addEventListener("resize", function () {
      if (window.matchMedia("(min-width: 641px)").matches) {
        closeNav(toggle, nav);
      }
    });
  }

  function syncTableScrollHints() {
    document.querySelectorAll(".report-table-wrap").forEach(function (wrap) {
      var scrollable = wrap.scrollWidth > wrap.clientWidth + 1;
      wrap.classList.toggle("is-scrollable", scrollable);
    });
  }

  function bindTableScrollHints() {
    syncTableScrollHints();
    window.addEventListener("resize", syncTableScrollHints);
  }

  function bindPricingLicenseDef() {
    var el = document.querySelector("details.pricing-license-def");
    if (!el) return;
    function sync() {
      if (window.matchMedia("(min-width: 640px)").matches) {
        el.setAttribute("open", "");
      } else {
        el.removeAttribute("open");
      }
    }
    sync();
    window.addEventListener("resize", sync);
  }

  function bindShotLightbox() {
    var links = document.querySelectorAll("a.app-shot-link");
    if (!links.length || document.getElementById("yg-shot-lightbox")) return;

    var dialog = document.createElement("dialog");
    dialog.id = "yg-shot-lightbox";
    dialog.className = "yg-shot-lightbox";
    dialog.setAttribute("aria-label", "Screenshot preview");
    dialog.innerHTML =
      '<div class="yg-shot-lightbox-inner">' +
      '<button type="button" class="yg-shot-lightbox-close" aria-label="Close screenshot">&times;</button>' +
      '<img class="yg-shot-lightbox-img" alt="" />' +
      "</div>";
    document.body.appendChild(dialog);

    var img = dialog.querySelector(".yg-shot-lightbox-img");
    var closeBtn = dialog.querySelector(".yg-shot-lightbox-close");

    function closeLightbox() {
      if (dialog.open) dialog.close();
    }

    closeBtn.addEventListener("click", closeLightbox);
    dialog.addEventListener("click", function (event) {
      if (event.target === dialog) closeLightbox();
    });

    links.forEach(function (link) {
      link.addEventListener("click", function (event) {
        var shot = link.querySelector("img");
        if (!shot) return;
        event.preventDefault();
        img.src = shot.currentSrc || shot.src || link.href;
        img.alt = shot.alt || "YeetnGreet screenshot";
        if (typeof dialog.showModal === "function") dialog.showModal();
        else window.open(link.href, "_blank", "noopener,noreferrer");
      });
    });
  }

  function bind() {
    bindTheme();
    bindNav();
    bindTableScrollHints();
    bindPricingLicenseDef();
    bindShotLightbox();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bind);
  } else {
    bind();
  }
})();
