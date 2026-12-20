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

  /* ---- هدر هوشمند: با اسکرول باریک می‌شود و هنگام اسکرول به پایین کنار می‌رود تا فضای متن را نگیرد ---- */
  var header = d.querySelector(".header");
  var lastScrollY = window.scrollY;
  if (header) {
    var setHeader = function (stuck, compact, hidden) {
      header.classList.toggle("is-stuck", stuck);
      header.classList.toggle("is-compact", compact);
      header.classList.toggle("is-hidden", hidden);
    };

    var updateHeader = function () {
      var y = Math.max(0, window.scrollY);
      var navOpen = !!(mnav && mnav.classList.contains("is-open"));
      if (navOpen) {
        setHeader(y > 8, y > 36, false);
        lastScrollY = y;
        return;
      }
      if (y <= 28) {
        setHeader(y > 8, false, false);
        lastScrollY = y;
        return;
      }
      var dy = y - lastScrollY;
      if (y > 110 && dy > 8) {
        setHeader(true, true, true);
        lastScrollY = y;
      } else if (dy < -8) {
        setHeader(true, true, false);
        lastScrollY = y;
      } else if (y > 36) {
        header.classList.add("is-stuck", "is-compact");
      }
    };
    updateHeader();
    window.addEventListener("scroll", updateHeader, { passive: true });

    window.addEventListener("mousemove", function (e) {
      if (e.clientY <= 24 && header.classList.contains("is-hidden")) {
        header.classList.remove("is-hidden");
      }
    }, { passive: true });
    header.addEventListener("focusin", function () {
      header.classList.remove("is-hidden");
    });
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

  var reduced = matchMedia && matchMedia("(prefers-reduced-motion:reduce)").matches;

  /* ---- پوستهٔ سایت: پیش‌فرض هماهنگ با سیستم + سه‌حالته (سیستم / روشن / تاریک) ---- */
  var root = d.documentElement;
  var themeMeta = d.querySelector('meta[name="theme-color"]');
  var themeBtns = d.querySelectorAll("[data-theme-toggle]");
  var darkMq = matchMedia ? matchMedia("(prefers-color-scheme:dark)") : null;
  var themeTimer = 0;

  var getSavedMode = function () {
    try {
      var v = localStorage.getItem("bm-theme-mode");
      if (v === "light" || v === "dark") return v;
    } catch (e) {}
    return "system";
  };

  var isDarkFor = function (mode) {
    if (mode === "dark") return true;
    if (mode === "light") return false;
    return !!(darkMq && darkMq.matches);
  };

  var syncThemeUI = function (mode) {
    var dark = root.getAttribute("data-theme") === "dark";
    if (themeMeta) themeMeta.setAttribute("content", dark ? "#0A1413" : "#0D3B36");
    var label = mode === "system"
      ? "پوسته: هماهنگ با سیستم (کلیک برای تغییر)"
      : (mode === "dark" ? "پوسته: تاریک (کلیک برای تغییر)" : "پوسته: روشن (کلیک برای تغییر)");
    themeBtns.forEach(function (btn) {
      btn.setAttribute("aria-label", label);
      btn.setAttribute("title", label);
    });
  };

  var applyThemeMode = function (mode, persist, animate) {
    var dark = isDarkFor(mode);
    if (animate && !reduced) {
      root.classList.add("theme-anim");
      clearTimeout(themeTimer);
      themeTimer = setTimeout(function () { root.classList.remove("theme-anim"); }, 420);
    }
    root.setAttribute("data-theme-mode", mode);
    if (dark) root.setAttribute("data-theme", "dark");
    else root.removeAttribute("data-theme");
    if (persist) {
      try {
        if (mode === "system") localStorage.removeItem("bm-theme-mode");
        else localStorage.setItem("bm-theme-mode", mode);
      } catch (e) {}
    }
    syncThemeUI(mode);
  };

  syncThemeUI(getSavedMode());

  themeBtns.forEach(function (btn) {
    btn.addEventListener("click", function () {
      var cur = root.getAttribute("data-theme-mode") || "system";
      var osDark = !!(darkMq && darkMq.matches);
      var next;
      if (cur === "system") {
        next = osDark ? "light" : "dark";
      } else if ((osDark && cur === "light") || (!osDark && cur === "dark")) {
        next = cur === "light" ? "dark" : "light";
      } else {
        next = "system";
      }
      applyThemeMode(next, true, true);
    });
  });

  if (darkMq) {
    var onSystemTheme = function () {
      if (getSavedMode() !== "system") return;
      applyThemeMode("system", false, true);
    };
    if (darkMq.addEventListener) darkMq.addEventListener("change", onSystemTheme);
    else if (darkMq.addListener) darkMq.addListener(onSystemTheme);
  }

  /* ---- انیمیشن و اسلایدر مقایسهٔ نمایشگر (صفحهٔ اصلی) ---- */
  var bench = d.querySelector("[data-aio-bench]");
  var vp = bench && bench.querySelector("[data-aio-vp]");
  if (bench && vp) {
    var pos = 52;
    var rafId = 0;
    var dragging = false;

    var setPos = function (p) {
      pos = Math.max(8, Math.min(92, p));
      bench.style.setProperty("--pos", pos.toFixed(2) + "%");
      vp.setAttribute("aria-valuenow", String(Math.round(pos)));
    };

    var stopIntro = function () {
      if (rafId) { cancelAnimationFrame(rafId); rafId = 0; }
      bench.classList.remove("is-testing");
      bench.classList.add("is-dragged");
    };

    var fromClientX = function (clientX) {
      var rect = vp.getBoundingClientRect();
      if (!rect.width) return;
      setPos(((clientX - rect.left) / rect.width) * 100);
    };

    vp.addEventListener("pointerdown", function (e) {
      stopIntro();
      dragging = true;
      if (vp.setPointerCapture) { try { vp.setPointerCapture(e.pointerId); } catch (err) {} }
      fromClientX(e.clientX);
    });
    vp.addEventListener("pointermove", function (e) {
      if (!dragging) return;
      fromClientX(e.clientX);
    });
    var endDrag = function () { dragging = false; };
    vp.addEventListener("pointerup", endDrag);
    vp.addEventListener("pointercancel", endDrag);
    vp.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft" || e.key === "ArrowRight") {
        e.preventDefault();
        stopIntro();
        setPos(pos + (e.key === "ArrowRight" ? 6 : -6));
      }
    });

    if (!reduced) {
      bench.classList.add("is-testing");
      setPos(10);
      var ease = function (t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
      var startIntro = function () {
        var t0 = 0;
        var step = function (ts) {
          if (!t0) t0 = ts;
          var dt = ts - t0;
          if (dt < 450) {
            setPos(10);
          } else if (dt < 1950) {
            var p1 = ease((dt - 450) / 1500);
            setPos(10 + 78 * p1);
            if (p1 > 0.55) bench.classList.remove("is-testing");
          } else if (dt < 2300) {
            setPos(88);
          } else if (dt < 3100) {
            var p2 = ease((dt - 2300) / 800);
            setPos(88 - 36 * p2);
          } else {
            setPos(52);
            bench.classList.remove("is-testing");
            rafId = 0;
            return;
          }
          rafId = requestAnimationFrame(step);
        };
        rafId = requestAnimationFrame(step);
      };
      if (d.readyState === "complete") startIntro();
      else window.addEventListener("load", startIntro, { once: true });
    }
  }

  /* ---- اسلایدر روان نوار خدمات سریع ([data-rail]) ---- */
  var rail = d.querySelector("[data-rail]");
  if (rail) {
    var rvp = rail.querySelector("[data-rail-vp]");
    var track = rail.querySelector("[data-rail-track]");
    var firstGroup = track && track.querySelector(".fixrail__group");
    if (rvp && track && firstGroup && !reduced) {
      var x = 0;
      var targetBoost = 0;
      var paused = false;
      var lastTs = 0;
      var loopW = 0;

      var measure = function () {
        loopW = firstGroup.getBoundingClientRect().width;
      };
      measure();
      window.addEventListener("resize", measure, { passive: true });
      window.addEventListener("load", measure, { once: true });

      var tickRail = function (ts) {
        if (!lastTs) lastTs = ts;
        var dt = Math.min(50, ts - lastTs) / 1000;
        lastTs = ts;
        if (loopW > 0) {
          var speed = paused ? 0 : 42;
          if (Math.abs(targetBoost) > 0.5) {
            var step = targetBoost * Math.min(1, dt * 8);
            x += step;
            targetBoost -= step;
          } else {
            targetBoost = 0;
            x += speed * dt;
          }
          while (x >= loopW) x -= loopW;
          while (x < 0) x += loopW;
          track.style.transform = "translate3d(" + (-x).toFixed(2) + "px,0,0)";
        }
        requestAnimationFrame(tickRail);
      };
      requestAnimationFrame(tickRail);

      rail.addEventListener("mouseenter", function () { paused = true; });
      rail.addEventListener("mouseleave", function () { paused = false; });
      rail.addEventListener("focusin", function () { paused = true; });
      rail.addEventListener("focusout", function () { paused = false; });

      rail.querySelectorAll("[data-rail-dir]").forEach(function (btn) {
        btn.addEventListener("click", function () {
          var dir = Number(btn.getAttribute("data-rail-dir")) || 1;
          targetBoost += dir * 260;
        });
      });

      var rDrag = false, rStartX = 0, rMoved = false;
      rvp.addEventListener("pointerdown", function (e) {
        rDrag = true; rMoved = false; rStartX = e.clientX; paused = true;
      });
      rvp.addEventListener("pointermove", function (e) {
        if (!rDrag) return;
        var dx = e.clientX - rStartX;
        if (Math.abs(dx) > 5) rMoved = true;
        rStartX = e.clientX;
        x -= dx;
      });
      var rEnd = function () { rDrag = false; paused = false; };
      rvp.addEventListener("pointerup", rEnd);
      rvp.addEventListener("pointercancel", rEnd);
      rvp.addEventListener("click", function (e) {
        if (rMoved) { e.preventDefault(); rMoved = false; }
      }, true);
    }
  }

  /* ---- انیمیشن ورود بخش‌ها هنگام اسکرول ---- */
  var animEls = d.querySelectorAll("[data-anim],[data-stagger]");
  if (animEls.length && !reduced && "IntersectionObserver" in window) {
    d.documentElement.classList.add("fx-io");
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-in");
        io.unobserve(entry.target);
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -36px 0px" });
    animEls.forEach(function (el) { io.observe(el); });
  }

  /* ---- اسکرول بخش‌به‌بخش نرم در صفحهٔ اصلی (دسکتاپ) ---- */
  if (d.body.classList.contains("home")) {
    var snapMain = Array.prototype.slice.call(d.querySelectorAll("[data-snap]"));
    var snapFooter = d.querySelector("footer.footer");
    var stops = snapFooter ? snapMain.concat([snapFooter]) : snapMain.slice();
    if (stops.length > 1) {
      d.documentElement.classList.add("home-snap");

      var dotNav = d.createElement("nav");
      dotNav.className = "snap-dots";
      dotNav.setAttribute("aria-label", "بخش‌های صفحه");
      var dots = snapMain.map(function (sec, idx) {
        var b = d.createElement("button");
        b.type = "button";
        b.className = "snap-dot" + (idx === 0 ? " is-active" : "");
        var lbl = sec.getAttribute("data-snap") || ("بخش " + (idx + 1));
        b.setAttribute("data-label", lbl);
        b.setAttribute("aria-label", lbl);
        b.addEventListener("click", function () { goToStop(idx); });
        dotNav.appendChild(b);
        return b;
      });
      d.body.appendChild(dotNav);

      var stopTop = function (idx) {
        var el = stops[idx];
        if (!el) return 0;
        var maxY = Math.max(0, d.documentElement.scrollHeight - window.innerHeight);
        if (idx === 0) return 0;
        if (el === snapFooter) return maxY;
        var y = el.getBoundingClientRect().top + window.scrollY;
        return Math.max(0, Math.min(maxY, Math.round(y)));
      };
      var currentStop = function () {
        var ref = window.scrollY + window.innerHeight * 0.38;
        var best = 0;
        for (var i = 0; i < stops.length; i++) {
          var top = stops[i].getBoundingClientRect().top + window.scrollY;
          if (top <= ref) best = i;
        }
        return best;
      };
      var syncDots = function () {
        var cur = Math.min(currentStop(), dots.length - 1);
        for (var i = 0; i < dots.length; i++) dots[i].classList.toggle("is-active", i === cur);
      };
      window.addEventListener("scroll", syncDots, { passive: true });
      syncDots();

      var lockedUntil = 0, lastWheelTs = 0, lastDelta = 0, snapRaf = 0;
      var easeInOut = function (t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };

      var goToStop = function (idx) {
        idx = Math.max(0, Math.min(stops.length - 1, idx));
        var targetY = stopTop(idx);
        if (snapRaf) { cancelAnimationFrame(snapRaf); snapRaf = 0; }
        if (reduced) {
          window.scrollTo(0, targetY);
          return;
        }
        var startY = window.scrollY;
        var dist = targetY - startY;
        if (Math.abs(dist) < 2) return;
        var dur = 760;
        var t0 = 0;
        lockedUntil = Date.now() + dur + 110;
        root.classList.add("is-snapping");
        var stepScroll = function (ts) {
          if (!t0) t0 = ts;
          var p = Math.min(1, (ts - t0) / dur);
          window.scrollTo(0, Math.round(startY + dist * easeInOut(p)));
          if (p < 1) {
            snapRaf = requestAnimationFrame(stepScroll);
          } else {
            snapRaf = 0;
            root.classList.remove("is-snapping");
          }
        };
        snapRaf = requestAnimationFrame(stepScroll);
      };
      var snapDesktopOn = function () {
        return !reduced && window.innerWidth >= 960 && window.innerHeight >= 660;
      };

      window.addEventListener("wheel", function (e) {
        if (!snapDesktopOn()) return;
        if (e.ctrlKey || Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;
        if (mnav && mnav.classList.contains("is-open")) return;
        var now = Date.now(), dy = e.deltaY, absDy = Math.abs(dy);
        if (absDy < 10) return;
        if (now < lockedUntil) {
          e.preventDefault(); lastWheelTs = now; lastDelta = absDy; return;
        }
        if (now - lastWheelTs < 140 && absDy <= lastDelta * 1.25) {
          e.preventDefault(); lastWheelTs = now; lastDelta = absDy; return;
        }
        var idx = currentStop(), el = stops[idx], rect = el.getBoundingClientRect();
        if (rect.height > window.innerHeight + 24) {
          if (dy > 0 && rect.bottom > window.innerHeight + 14) { lastWheelTs = now; lastDelta = absDy; return; }
          if (dy < 0 && rect.top < -14) { lastWheelTs = now; lastDelta = absDy; return; }
        }
        var next = dy > 0 ? idx + 1 : idx - 1;
        if (next < 0 || next >= stops.length) return;
        e.preventDefault();
        lastWheelTs = now; lastDelta = absDy;
        goToStop(next);
      }, { passive: false });

      d.addEventListener("keydown", function (e) {
        if (!snapDesktopOn()) return;
        if (e.key !== "PageDown" && e.key !== "PageUp") return;
        var tag = (d.activeElement && d.activeElement.tagName || "").toLowerCase();
        if (tag === "input" || tag === "textarea" || tag === "select") return;
        var idx = currentStop(), next = e.key === "PageDown" ? idx + 1 : idx - 1;
        if (next < 0 || next >= stops.length) return;
        e.preventDefault();
        goToStop(next);
      });
    }
  }
})();
