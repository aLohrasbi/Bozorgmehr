/* مانیتور بزرگمهر، رفتارهای سبک صفحه */
(function () {
  "use strict";

  var d = document;

  /* ---- منوی موبایل ---- */
  var burger = d.querySelector(".burger");
  var mnav = d.getElementById("mobile-nav");
  if (burger && mnav) {
    var setOpen = function (open) {
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      mnav.classList.toggle("is-open", open);
      d.documentElement.style.overflow = open ? "hidden" : "";
    };
    burger.addEventListener("click", function () {
      setOpen(burger.getAttribute("aria-expanded") !== "true");
    });
    mnav.addEventListener("click", function (e) {
      if (e.target.closest("a")) setOpen(false);
    });
    d.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && burger.getAttribute("aria-expanded") === "true") {
        setOpen(false);
        burger.focus();
      }
    });
    window.addEventListener("resize", function () {
      if (window.innerWidth > 900) setOpen(false);
    });
  }

  /* ---- سایه هدر پس از اسکرول ---- */
  var header = d.querySelector(".header");
  if (header) {
    var onScroll = function () {
      header.classList.toggle("is-stuck", window.scrollY > 8);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---- سال جلالی در فوتر ---- */
  d.querySelectorAll("[data-year]").forEach(function (el) {
    var now = new Date();
    var gy = now.getFullYear();
    var beforeNowruz = new Date(gy, 2, 20); /* حدود ۱ فروردین */
    var jy = now < beforeNowruz ? gy - 622 : gy - 621;
    el.textContent = String(jy).replace(/[0-9]/g, function (c) {
      return "۰۱۲۳۴۵۶۷۸۹"[+c];
    });
  });

  /* ---- آکاردئون: فقط یکی باز بماند (اختیاری) ---- */
  var faqLists = d.querySelectorAll("[data-faq-single]");
  faqLists.forEach(function (list) {
    var items = list.querySelectorAll("details");
    items.forEach(function (item) {
      item.addEventListener("toggle", function () {
        if (!item.open) return;
        items.forEach(function (other) { if (other !== item) other.open = false; });
      });
    });
  });
})();
