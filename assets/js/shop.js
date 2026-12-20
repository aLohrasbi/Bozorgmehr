/* ============================================================
   رندر فروشگاه مانیتور بزرگمهر
   برای افزودن یا ویرایش محصولات، فایل products.js را باز کنید؛
   این فایل را لازم نیست تغییر دهید.
   ============================================================ */
(function () {
  "use strict";

  var d = document;
  var products = window.SHOP_PRODUCTS || [];
  var C = window.SHOP_CONTACT || {};

  /* ---------- ابزارها ---------- */
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function faNum(n) {
    try { return n.toLocaleString("fa-IR"); } catch (e) { return String(n); }
  }
  function norm(s) {
    return String(s || "")
      .replace(/ي/g, "ی")
      .replace(/ك/g, "ک")
      .replace(/\u200c/g, " ")
      .trim()
      .toLowerCase();
  }
  function askAbout(name) {
    return "سلام؛ دربارهٔ «" + name + "» سؤال داشتم.";
  }
  /* آیدی خالی یا مقدار نمونهٔ «YOUR-…» یعنی هنوز تنظیم نشده؛ دکمه‌اش نمایش داده نمی‌شود */
  function accountId(v) {
    v = String(v == null ? "" : v).trim();
    return /^your-/i.test(v) ? "" : v;
  }

  /* ---------- آیکون‌ها (همان خانوادهٔ آیکون‌های سایت) ---------- */
  function svg(inner, extra) {
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"' + (extra || "") + ">" + inner + "</svg>";
  }
  var ICONS = {
    phone: svg('<path d="M6.6 3h3l1.5 4-2 1.5a12 12 0 0 0 6.4 6.4l1.5-2 4 1.5v3A2.6 2.6 0 0 1 18 20 15 15 0 0 1 4 6a2.6 2.6 0 0 1 2.6-3Z"/>'),
    wa: svg('<path d="M3.6 20.2 4.64 15.75A8.5 8.5 0 1 1 8.01 19.01Z"/><path d="M9.4 8.2h1.3l.7 2-.9.8a5.4 5.4 0 0 0 2.5 2.5l.8-.9 2 .7v1.3a1.3 1.3 0 0 1-1.3 1.3A6.8 6.8 0 0 1 8.1 9.5a1.3 1.3 0 0 1 1.3-1.3Z"/>', ' stroke-width="1.8"'),
    tg: svg('<path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/>', ' stroke-width="1.9"'),
    bale: svg('<path d="M12 3.5a8.5 8.5 0 0 1 8.5 8.5c0 4.7-3.8 8.5-8.5 8.5a8.4 8.4 0 0 1-3.8-.9L4 20.5l1.1-4A8.5 8.5 0 0 1 12 3.5Z"/><path d="m8.4 12.2 2.4 2.4 4.9-5.1" stroke-width="2.1"/>', ' stroke-width="1.8"'),
    monitor: svg('<rect x="3" y="4.5" width="18" height="12.5" rx="2.2"/><path d="M12 17v3.2M8.5 20.2h7"/>'),
    laptop: svg('<rect x="5" y="4.5" width="14" height="10" rx="1.8"/><path d="M2.8 18.2h18.4"/>'),
    printer: svg('<path d="M7 8.5V4.2h10v4.3"/><rect x="3.6" y="8.5" width="16.8" height="7.6" rx="1.8"/><path d="M7 13.6h10v6.2H7z"/>'),
    aio: svg('<rect x="2.6" y="4" width="18.8" height="13.2" rx="2.2"/><path d="M2.6 14.4h18.8"/><circle cx="12" cy="6.2" r=".7" fill="currentColor" stroke="none"/><path d="M12 17.2v3M8.2 20.2h7.6"/>'),
    tv: svg('<rect x="3" y="5.5" width="18" height="12.5" rx="2.2"/><path d="M8 21h8"/>'),
    box: svg('<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5M12 22V12"/>'),
    cable: svg('<path d="M2.5 8.5h4.6v7H2.5zM16.9 8.5h4.6v7h-4.6z"/><path d="M7.1 12c1.6-2.7 3.4-2.7 4.9 0s3.4 2.7 4.9 0"/>'),
    battery: svg('<rect x="3" y="7" width="16" height="10" rx="2"/><path d="M21.5 10.5v3"/><rect x="5.6" y="9.6" width="8" height="4.8" rx=".6" fill="currentColor" stroke="none"/>'),
    charger: svg('<rect x="2.5" y="7" width="10.5" height="10" rx="2"/><path d="m8.6 9.4-2.2 3h3.2l-2.2 3"/><path d="M13 12h3.5a2.5 2.5 0 0 0 2.5-2.5V4.5M17.5 6.5h3"/>'),
    paste: svg('<rect x="7.5" y="6" width="7" height="11" rx="1.4"/><path d="M11 6V3.5M8.5 3.5h5M11 17v3.5M11 9.5v4"/>'),
    stand: svg('<rect x="5" y="3" width="14" height="9.5" rx="1.6"/><rect x="8" y="15" width="8" height="6.5" rx="1.2"/><path d="M10.2 17.2h.01M13.8 17.2h.01M10.2 19.4h.01M13.8 19.4h.01"/>'),
    roller: svg('<circle cx="12" cy="12" r="7.5"/><circle cx="12" cy="12" r="2.2"/><path d="M12 4.5v2.3M12 17.2v2.3M4.5 12h2.3M17.2 12h2.3"/>'),
    cartridge: svg('<rect x="3.5" y="7.5" width="17" height="7" rx="1.8"/><path d="M7 14.5V18M17 14.5V18M14.5 10.5H17"/>'),
    keyboard: svg('<rect x="2.5" y="6.5" width="19" height="11" rx="2"/><path d="M6 10h.01M9.5 10h.01M13 10h.01M16.5 10h.01M6 13.8h.01M16.5 13.8h.01M9 13.8h6"/>'),
    mouse: svg('<rect x="7" y="3" width="10" height="18" rx="5"/><path d="M12 3v5.5"/>')
  };
  var TG = accountId(C.telegram);
  var BA = accountId(C.bale);

  /* آیکون هر محصول: اول کلمه‌های نام محصول، بعد دسته‌اش؛ ترتیب لیست مهم است */
  var PRODUCT_ICONS = [
    ["cable", "کابل سیم wire cable"],
    ["battery", "باطری باتری battery"],
    ["charger", "آداپتور شارژر charger adapter"],
    ["paste", "خمیر سیلیکون paste"],
    ["stand", "پایه بازو استند bracket mount"],
    ["roller", "غلتک roller"],
    ["cartridge", "کارتریج تونر toner"],
    ["keyboard", "کیبورد صفحه کلید keyboard"],
    ["mouse", "ماوس mouse"],
    ["monitor", "مانیتور"],
    ["laptop", "لپ"],
    ["printer", "پرینتر چاپگر"],
    ["aio", "آل این وان آل‌این‌وان all-in-one aio"],
    ["tv", "تلویزیون"]
  ];
  function iconFor(p) {
    var s = norm(p.name) + " " + norm(p.category);
    for (var i = 0; i < PRODUCT_ICONS.length; i++) {
      var words = PRODUCT_ICONS[i][1].split(" ");
      for (var j = 0; j < words.length; j++) {
        if (s.indexOf(words[j]) > -1) return ICONS[PRODUCT_ICONS[i][0]];
      }
    }
    return ICONS.box;
  }

  /* ---------- دکمه‌های ارتباطی هر محصول ---------- */
  function contactRow(p) {
    var h = '<div class="product__cta">';
    if (C.phone) {
      h += '<a class="pbtn pbtn--call" href="tel:' + esc(C.phone) + '" aria-label="تماس تلفنی دربارهٔ ' + esc(p.name) + '">' + ICONS.phone + "تماس</a>";
    }
    if (C.whatsapp) {
      h +=
        '<a class="pbtn pbtn--wa" href="https://wa.me/' + esc(C.whatsapp) +
        "?text=" + encodeURIComponent(askAbout(p.name)) +
        '" target="_blank" rel="noopener" aria-label="پیام در واتساپ دربارهٔ ' + esc(p.name) + '">' + ICONS.wa + "واتساپ</a>";
    }
    if (TG) {
      h += '<a class="pbtn pbtn--tg" href="https://t.me/' + encodeURIComponent(TG) + '" target="_blank" rel="noopener" aria-label="پیام در تلگرام">' + ICONS.tg + "تلگرام</a>";
    }
    if (BA) {
      h += '<a class="pbtn pbtn--ba" href="https://ble.ir/' + encodeURIComponent(BA) + '" target="_blank" rel="noopener" aria-label="پیام در بله">' + ICONS.bale + "بله</a>";
    }
    return h + "</div>";
  }

  /* ---------- کارت محصول ---------- */
  function card(p) {
    var media = p.image
      ? '<div class="product__thumb"><img src="' + esc(p.image) + '" alt="' + esc(p.name) + '" loading="lazy"></div>'
      : '<div class="product__ico">' + iconFor(p) + "</div>";
    return (
      '<article class="product">' +
      media +
      '<span class="product__cat">' + esc(p.category || "محصول") + "</span>" +
      "<h3>" + esc(p.name) + "</h3>" +
      "<p>" + esc(p.description || "") + "</p>" +
      contactRow(p) +
      "</article>"
    );
  }

  /* ---------- عناصر صفحه ---------- */
  var grid = d.getElementById("shop-grid");
  var emptyBox = d.getElementById("shop-empty");
  var countEl = d.getElementById("shop-count");
  var chipsBox = d.getElementById("shop-chips");
  var searchInput = d.getElementById("shop-q");
  var channelsBox = d.getElementById("shop-channels");
  if (!grid) return;

  /* ---------- فیلتر دسته‌بندی ---------- */
  var activeCat = "همه";
  var cats = [];
  products.forEach(function (p) {
    if (p.category && cats.indexOf(p.category) === -1) cats.push(p.category);
  });

  function renderChips() {
    if (!chipsBox) return;
    var h = '<button class="shop-chip" type="button" data-cat="همه" aria-pressed="' + (activeCat === "همه" ? "true" : "false") + '">همه</button>';
    cats.forEach(function (c) {
      h += '<button class="shop-chip" type="button" data-cat="' + esc(c) + '" aria-pressed="' + (activeCat === c ? "true" : "false") + '">' + esc(c) + "</button>";
    });
    chipsBox.innerHTML = h;
  }

  chipsBox && chipsBox.addEventListener("click", function (e) {
    var btn = e.target.closest(".shop-chip");
    if (!btn) return;
    activeCat = btn.getAttribute("data-cat") || "همه";
    renderChips();
    apply();
  });

  searchInput && searchInput.addEventListener("input", apply);

  function apply() {
    var q = norm(searchInput ? searchInput.value : "");
    var list = products.filter(function (p) {
      var okCat = activeCat === "همه" || p.category === activeCat;
      var okQ =
        !q ||
        norm(p.name).indexOf(q) > -1 ||
        norm(p.description).indexOf(q) > -1 ||
        norm(p.category).indexOf(q) > -1;
      return okCat && okQ;
    });
    grid.innerHTML = list.map(card).join("");
    if (countEl) {
      countEl.textContent = "نمایش " + faNum(list.length) + " از " + faNum(products.length) + " محصول";
    }
    if (emptyBox) {
      if (products.length === 0) {
        emptyBox.querySelector("b").textContent = "محصولات به‌زودی";
        emptyBox.querySelector("p").textContent = "فروشگاه در حال راه‌اندازی است؛ برای قطعهٔ موردنیازتان مستقیم تماس بگیرید یا پیام بدهید.";
        emptyBox.hidden = false;
      } else {
        emptyBox.hidden = list.length > 0;
      }
    }
  }

  /* ---------- کارت‌های راه‌های ارتباطی ---------- */
  function renderChannels() {
    if (!channelsBox) return;
    var h = "";
    if (C.phone) {
      h +=
        '<a class="channel" href="tel:' + esc(C.phone) + '">' +
        '<span class="channel__ico">' + ICONS.phone + "</span>" +
        '<span class="channel__txt"><b>تماس تلفنی</b><small>' + esc(C.phoneDisplay || C.phone) + "</small></span></a>";
    }
    if (C.whatsapp) {
      h +=
        '<a class="channel" href="https://wa.me/' + esc(C.whatsapp) +
        "?text=" + encodeURIComponent("سلام؛ دربارهٔ محصولات فروشگاه سؤال داشتم.") +
        '" target="_blank" rel="noopener">' +
        '<span class="channel__ico">' + ICONS.wa + "</span>" +
        '<span class="channel__txt"><b>واتساپ</b><small>پیام با متن آماده</small></span></a>';
    }
    if (TG) {
      h +=
        '<a class="channel" href="https://t.me/' + encodeURIComponent(TG) + '" target="_blank" rel="noopener">' +
        '<span class="channel__ico">' + ICONS.tg + "</span>" +
        '<span class="channel__txt"><b>تلگرام</b><small>@' + esc(TG) + "</small></span></a>";
    }
    if (BA) {
      h +=
        '<a class="channel" href="https://ble.ir/' + encodeURIComponent(BA) + '" target="_blank" rel="noopener">' +
        '<span class="channel__ico">' + ICONS.bale + "</span>" +
        '<span class="channel__txt"><b>بله</b><small class="ltr">@' + esc(BA) + "</small></span></a>";
    }
    channelsBox.innerHTML = h;
  }

  /* ---------- JSON-LD فهرست محصولات ---------- */
  function injectItemList() {
    try {
      var ld = d.createElement("script");
      ld.type = "application/ld+json";
      ld.textContent = JSON.stringify({
        "@context": "https://schema.org",
        "@type": "ItemList",
        name: "محصولات فروشگاه مانیتور بزرگمهر",
        itemListElement: products.map(function (p, i) {
          return {
            "@type": "ListItem",
            position: i + 1,
            item: { "@type": "Product", name: p.name, description: p.description, category: p.category || undefined }
          };
        })
      });
      d.head.appendChild(ld);
    } catch (e) {
      /* در صورت خطا، صفحه بدون اسکیما کار می‌کند */
    }
  }

  /* ---------- اجرا ---------- */
  renderChips();
  renderChannels();
  injectItemList();
  apply();
})();
