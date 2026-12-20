# -*- coding: utf-8 -*-
"""
مانیتور بزرگمهر — کتابخانهٔ مشترک ابزارها (bmsite)
Icons, cutaway diagrams, the bench readout and the page chrome (head, header,
footer, call bar). tools/polish.py uses this to transform existing pages and
to build the new ones. Not needed at deploy time: the output is plain HTML.
"""
import json

DOMAIN = "https://bozorgmehrmonitor.ir"          # ← real domain before launch
TEL = "+982188831542"
TEL_MOBILE = "+989127180471"
TEL_FA = "۰۲۱۸۸۸۳۱۵۴۲"
MOBILE_FA = "۰۹۱۲۷۱۸۰۴۷۱"
ADDRESS = "تهران، خیابان ایرانشهر شمالی، کوچهٔ دهقانی‌نیا (خسرو سابق)، ساختمان خسرو، طبقهٔ دوم، واحد ۶"
ADDRESS_SHORT = "خیابان ایرانشهر شمالی، کوچهٔ دهقانی‌نیا (خسرو سابق)، ساختمان خسرو، طبقهٔ دوم، واحد ۶"
HOURS = "شنبه تا چهارشنبه ۹:۳۰ تا ۱۹:۰۰، پنجشنبه ۹:۳۰ تا ۱۵:۳۰"
HOURS_HTML = "شنبه تا چهارشنبه ۹:۳۰ تا ۱۹:۰۰<br>پنجشنبه ۹:۳۰ تا ۱۵:۳۰"
ADDR_HOURS_HTML = ADDRESS + "<br>" + HOURS
WA_URL = "https://wa.me/989127180471"
BALE_ID = "esii00"
BALE_URL = "https://ble.ir/esii00"
NESHAN = "https://neshan.org/maps/places/c97fe078cb1e107a9df9c5d19be5f18d"
GOOGLE_MAP = ("https://www.google.com/maps/place/Bozorgmehr+Monitor/@35.7267379,51.400878,14z/data=!4m6!3m5"
              "!1s0x3f8e010c1f3682c1:0x3836e4f81ba90940!8m2!3d35.7124787!4d51.4187549!16s%2Fg%2F11rgpsgg6b"
              "?authuser=0&hl=en&entry=ttu&g_ep=EgoyMDI2MTAxOS4wIKXMDSoASAFQAw%3D%3D")
BALAD = ("https://balad.ir/p/%D9%85%D8%A7%D9%86%DB%8C%D8%AA%D9%88%D8%B1-%D8%A8%D8%B2%D8%B1%DA%AF%D9%85%D9%87%D8%B1"
         "-tehran-nei-iran-shahr_clothing-store-5lXJ8BwY86x3GL")

FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa(n):
    return str(n).translate(FA_DIGITS)


# ----------------------------------------------------------------------------
# Icons: 24px grid, 1.75 stroke, round caps. "Symptom" icons = device outline
# + a small status badge whose glyph says what is wrong.
# ----------------------------------------------------------------------------
def _svg(inner, extra=""):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"%s>%s</svg>' % (extra, inner))


MONITOR = '<rect x="3" y="4.5" width="18" height="12.5" rx="2.2"/><path d="M12 17v3.2M8.5 20.2h7"/>'
LAPTOP = '<rect x="5" y="4.5" width="14" height="10" rx="1.8"/><path d="M2.8 18.2h18.4"/>'
PRINTER = '<path d="M7 8.5V4.2h10v4.3"/><rect x="3.6" y="8.5" width="16.8" height="7.6" rx="1.8"/><path d="M7 13.6h10v6.2H7z"/>'
AIO = '<rect x="2.6" y="4" width="18.8" height="13.2" rx="2.2"/><path d="M2.6 14.4h18.8"/><circle cx="12" cy="6.2" r=".7" fill="currentColor" stroke="none"/><path d="M12 17.2v3M8.2 20.2h7.6"/>'
TV = '<rect x="3" y="5.5" width="18" height="12.5" rx="2.2"/><path d="M8 21h8"/>'

# badge glyphs (drawn inside the badge circle at 17.6,17.6)
G = {
    "power": '<path d="M17.6 15.1v2.3"/><path d="M16.1 16a2.2 2.2 0 1 0 3 0"/>',
    "clock": '<path d="M17.6 16.1v1.6l1 .7"/>',
    "vline": '<path d="M17.6 15.2v4.8"/>',
    "spot": '<circle cx="17.6" cy="17.6" r="1.6" fill="currentColor" stroke="none"/>',
    "bright": ('<path d="M17.6 14.9v.01M17.6 20.3v.01M14.9 17.6h.01M20.3 17.6h.01M15.7 15.7l.01.01'
               'M19.5 19.5l.01.01M19.5 15.7l.01.01M15.7 19.5l.01.01"/>'
               '<circle cx="17.6" cy="17.6" r="1" fill="currentColor" stroke="none"/>'),
    "sound": '<path d="M16 16.7v1.8"/><path d="M18.1 15.9a2.4 2.4 0 0 1 0 3.4"/>',
    "x": '<path d="M16.3 16.3l2.6 2.6M18.9 16.3l-2.6 2.6"/>',
    "heat": '<path d="M16.3 15c-.7.9.7 1.6 0 2.5s.7 1.6 0 2.5M19 15c-.7.9.7 1.6 0 2.5s.7 1.6 0 2.5"/>',
    "paper": '<path d="M16.1 15h2.1l1 1v4.2h-3.1z"/><path d="M16.9 17.1h1.4M16.9 18.4h1.4"/>',
    "lines": '<path d="M15.4 16.1h4.4M15.4 17.6h4.4M15.4 19.1h2.8"/>',
    "zap": '<path d="M18.1 14.8l-1.8 2.9h1.7l-1.8 2.9"/>',
}


def _sym(device, glyph):
    return device + ('<circle cx="17.6" cy="17.6" r="5.1" fill="var(--icon-bg,#EEF0EB)"/>'
                     '<circle cx="17.6" cy="17.6" r="5.1"/>' + G[glyph])


ICONS = {
    "monitor": _svg(MONITOR),
    "laptop": _svg(LAPTOP),
    "printer": _svg(PRINTER),
    "aio": _svg(AIO),
    "tv": _svg(TV),
    "pc": _svg('<rect x="6.5" y="3" width="11" height="18" rx="1.9"/><path d="M9.5 6.6h5M9.5 9.6h5"/>'
               '<path d="M13.7 17.4h.01"/>'),
    "mon_off": _svg(_sym(MONITOR, "power")),
    "mon_timer": _svg(_sym(MONITOR, "clock")),
    "mon_line": _svg(_sym(MONITOR, "vline")),
    "mon_spot": _svg(_sym(MONITOR, "spot")),
    "mon_flick": _svg(_sym(MONITOR, "bright")),
    "mon_buzz": _svg(_sym(MONITOR, "sound")),
    "lap_off": _svg(_sym(LAPTOP, "power")),
    "lap_nochg": _svg(_sym(LAPTOP, "x")),
    "lap_heat": _svg(_sym(LAPTOP, "heat")),
    "pr_jam": _svg(_sym(PRINTER, "paper")),
    "pr_lines": _svg(_sym(PRINTER, "lines")),
    "tv_sound": _svg(_sym(TV, "sound")),
    "aio_off": _svg(_sym(AIO, "power")),
    "aio_heat": _svg(_sym(AIO, "heat")),
    "tv_power": _svg(_sym(TV, "zap")),
    "phone": _svg('<path d="M6.6 3h3l1.5 4-2 1.5a12 12 0 0 0 6.4 6.4l1.5-2 4 1.5v3A2.6 2.6 0 0 1 18 20 15 15 0 0 1 4 6a2.6 2.6 0 0 1 2.6-3Z"/>'),
    "pin": _svg('<path d="M12 21s7-5.6 7-11a7 7 0 1 0-14 0c0 5.4 7 11 7 11Z"/><circle cx="12" cy="10" r="2.6"/>'),
    "check": _svg('<path d="m5 12.5 4.5 4.5L19 7"/>', ' stroke-width="2.1"'),
    "clock": _svg('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v4.8l3.2 1.9"/>'),
    "search": _svg('<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/>'),
    "route": _svg('<circle cx="6" cy="19" r="2.2"/><circle cx="18" cy="5" r="2.2"/>'
                  '<path d="M8.2 19h6.3a3 3 0 0 0 0-6H9.5a3 3 0 0 1 0-6h6.3"/>'),
    "chip": _svg('<rect x="7" y="7" width="10" height="10" rx="2"/>'
                 '<path d="M10 3.5V7M14 3.5V7M10 17v3.5M14 17v3.5M3.5 10H7M3.5 14H7M17 10h3.5M17 14h3.5"/>'),
    "shield": _svg('<path d="M12 3.2 19 6v6c0 4.4-3 7.6-7 9-4-1.4-7-4.6-7-9V6l7-2.8Z"/><path d="m9.2 12.2 2 2 3.8-4"/>'),
    "wrench": _svg('<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94'
                   'l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>'),
    "battery": _svg('<rect x="3" y="7" width="16" height="10" rx="2"/><path d="M21.5 10.5v3"/>'
                    '<rect x="5.6" y="9.6" width="8" height="4.8" rx=".6" fill="currentColor" stroke="none"/>'),
    "panel": _svg('<rect x="3.5" y="4" width="17" height="13" rx="2.2"/><path d="M3.5 10.5h17M12 4v13"/>'),
    "bolt": _svg('<path d="M13 3 5.5 13.5H11L10 21l7.5-10.5H12L13 3Z"/>'),
    "sun": _svg('<circle cx="12" cy="12" r="3.6"/>'
                '<path d="M12 3.5v2M12 18.5v2M3.5 12h2M18.5 12h2M6 6l1.4 1.4M16.6 16.6 18 18M18 6l-1.4 1.4M7.4 16.6 6 18"/>'),
    "ssd": _svg('<rect x="3" y="7.5" width="18" height="9" rx="2"/><path d="M7 11h.01M10 11h.01M7 13.5h.01M15 11h2M15 13.5h2"/>'),
    "ram": _svg('<rect x="3" y="7" width="18" height="9" rx="1.6"/><path d="M7 16v2.3M12 16v2.3M17 16v2.3"/>'
                '<rect x="6" y="9.6" width="3.2" height="3.8" rx=".5"/><rect x="10.4" y="9.6" width="3.2" height="3.8" rx=".5"/>'
                '<rect x="14.8" y="9.6" width="3.2" height="3.8" rx=".5"/>'),
    "receipt": _svg('<path d="M6 3.5h12v17l-2-1.4-2 1.4-2-1.4-2 1.4-2-1.4-2 1.4z"/><path d="M9 8h6M9 11.5h6M9 15h3.5"/>'),
    "store": _svg('<path d="M4.5 10.5V20h15v-9.5"/>'
                  '<path d="M3.5 6.5 5 3.5h14l1.5 3a2.4 2.4 0 0 1-4.6 1 2.4 2.4 0 0 1-4.8 0 2.4 2.4 0 0 1-4.8 0 2.4 2.4 0 0 1-4.8-1z"/>'
                  '<path d="M9.5 20v-5h5v5"/>'),
    "book": _svg('<path d="M5 4.5h5.5a2 2 0 0 1 2 2V20a2 2 0 0 0-2-2H5zM19 4.5h-5.5a2 2 0 0 0-2 2V20a2 2 0 0 1 2-2H19z"/>'),
    "box": _svg('<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/>'
                '<path d="m3.3 7 8.7 5 8.7-5M12 22V12"/>'),
    "tag": _svg('<path d="M3.6 12.4 12 20.8l8.4-8.4V4h-8.4z"/><circle cx="16.2" cy="7.8" r="1.4"/>'),
    "info": _svg('<circle cx="12" cy="12" r="8.5"/><path d="M12 8v.01M12 11.5V16"/>'),
    "alert": _svg('<path d="M12 4 2.8 19.5h18.4L12 4Z"/><path d="M12 10v4.5M12 17.3v.01"/>'),
    "wa": _svg('<path d="M3.6 20.2 4.64 15.75A8.5 8.5 0 1 1 8.01 19.01Z"/><path d="M9.4 8.2h1.3l.7 2-.9.8a5.4 5.4 0 0 0 2.5 2.5l.8-.9 2 .7v1.3a1.3 1.3 0 0 1-1.3 1.3A6.8 6.8 0 0 1 8.1 9.5a1.3 1.3 0 0 1 1.3-1.3Z"/>'),
    "tg": _svg('<path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/>', ' stroke-width="1.9"'),
    "bale": _svg('<path d="M12 3.5a8.5 8.5 0 0 1 8.5 8.5c0 4.7-3.8 8.5-8.5 8.5a8.4 8.4 0 0 1-3.8-.9L4 20.5l1.1-4A8.5 8.5 0 0 1 12 3.5Z"/><path d="m8.4 12.2 2.4 2.4 4.9-5.1" stroke-width="2.1"/>'),
}


def icon(name):
    return ICONS[name]


# ----------------------------------------------------------------------------
# Bench readout (homepage hero). Final state is in the markup; main.css + the
# inline `fx` class only sequence it once on load.
# ----------------------------------------------------------------------------
def bench(base):
    return f'''
      <div class="hero__art">
        <div class="aio-bench" data-aio-bench style="--pos:52%">
          <div class="aio-unit">
            <div class="aio-cam" aria-hidden="true"><i></i></div>
            <div class="aio-screen">
              <div class="aio-bar">
                <span class="bench__led" aria-hidden="true"></span>
                <span class="bench__name">آزمون تصویر مانیتور و آل‌این‌وان</span>
                <span class="bench__state"><span class="bench__state--a">در حال تست</span><span class="bench__state--b">تست کامل</span></span>
              </div>
              <div class="aio-viewport" data-aio-vp role="slider" tabindex="0" aria-label="مقایسهٔ تصویر نمایشگر قبل و پس از تعمیر — برای مقایسه بکشید" aria-valuemin="8" aria-valuemax="92" aria-valuenow="52">
                <div class="aio-layer aio-layer--before" aria-hidden="true">
                  <svg viewBox="0 0 460 220" preserveAspectRatio="xMidYMid slice">
                    <defs>
                      <linearGradient id="bgFault" x1="0" y1="0" x2="1" y2="1">
                        <stop offset="0" stop-color="#071916"/>
                        <stop offset=".6" stop-color="#040E0D"/>
                        <stop offset="1" stop-color="#020605"/>
                      </linearGradient>
                      <pattern id="gridDim" width="22" height="22" patternUnits="userSpaceOnUse">
                        <path d="M22 0H0v22" fill="none" stroke="#ffffff" stroke-opacity=".035" stroke-width="1"/>
                      </pattern>
                      <radialGradient id="dimShadow" cx="78%" cy="22%" r="72%">
                        <stop offset="0" stop-color="#000000" stop-opacity=".78"/>
                        <stop offset="1" stop-color="#000000" stop-opacity="0"/>
                      </radialGradient>
                      <linearGradient id="faultGlow" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0" stop-color="#E8892B" stop-opacity=".2"/>
                        <stop offset=".5" stop-color="#F6B36B" stop-opacity=".95"/>
                        <stop offset="1" stop-color="#E8892B" stop-opacity=".25"/>
                      </linearGradient>
                    </defs>
                    <rect width="460" height="220" fill="url(#bgFault)"/>
                    <rect width="460" height="220" fill="url(#gridDim)"/>
                    <rect x="64" y="42" width="332" height="122" rx="10" fill="#0B1F1C" fill-opacity=".5" stroke="#ffffff" stroke-opacity=".08"/>
                    <rect x="84" y="58" width="128" height="8" rx="4" fill="#ffffff" fill-opacity=".12"/>
                    <rect x="84" y="76" width="246" height="6" rx="3" fill="#ffffff" fill-opacity=".07"/>
                    <rect x="84" y="90" width="208" height="6" rx="3" fill="#ffffff" fill-opacity=".07"/>
                    <rect x="84" y="108" width="292" height="38" rx="6" fill="#061210" stroke="#ffffff" stroke-opacity=".06"/>
                    <rect width="460" height="220" fill="url(#dimShadow)"/>
                    <g class="aio-flicker">
                      <rect x="312" y="0" width="2.5" height="220" fill="url(#faultGlow)"/>
                      <rect x="318" y="0" width="1.1" height="220" fill="#F6B36B" fill-opacity=".5"/>
                      <rect x="307" y="0" width="16" height="220" fill="#E8892B" fill-opacity=".09"/>
                      <rect x="148" y="0" width="1.4" height="220" fill="#E8892B" fill-opacity=".45"/>
                      <rect x="0" y="114" width="460" height="4" fill="#E8892B" fill-opacity=".14"/>
                    </g>
                    <rect class="aio-glitch" x="0" y="-18" width="460" height="14" fill="#E8892B" fill-opacity=".10"/>
                  </svg>
                </div>

                <div class="aio-layer aio-layer--after" aria-hidden="true">
                  <svg viewBox="0 0 460 220" preserveAspectRatio="xMidYMid slice">
                    <defs>
                      <linearGradient id="bgClean" x1="0" y1="0" x2="1" y2="1">
                        <stop offset="0" stop-color="#11463E"/>
                        <stop offset=".55" stop-color="#0B302B"/>
                        <stop offset="1" stop-color="#07211D"/>
                      </linearGradient>
                      <pattern id="gridOk" width="22" height="22" patternUnits="userSpaceOnUse">
                        <path d="M22 0H0v22" fill="none" stroke="#7FDCC0" stroke-opacity=".09" stroke-width="1"/>
                      </pattern>
                    </defs>
                    <rect width="460" height="220" fill="url(#bgClean)"/>
                    <rect width="460" height="220" fill="url(#gridOk)"/>
                    <rect x="64" y="42" width="332" height="122" rx="10" fill="#0A2A25" fill-opacity=".72" stroke="#7FDCC0" stroke-opacity=".35"/>
                    <circle cx="132" cy="98" r="34" fill="none" stroke="#7FDCC0" stroke-opacity=".28" stroke-width="1.2"/>
                    <circle cx="132" cy="98" r="23" fill="#0D3B36" stroke="#7FDCC0" stroke-opacity=".75" stroke-width="1.6"/>
                    <path class="aio-check" d="M122.5 98.5l6.5 6.5 13.5-14" pathLength="1" fill="none" stroke="#7FDCC0" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
                    <rect x="192" y="64" width="132" height="8" rx="4" fill="#EAF2EF" fill-opacity=".9"/>
                    <rect x="192" y="82" width="176" height="6" rx="3" fill="#7FDCC0" fill-opacity=".6"/>
                    <rect x="192" y="96" width="150" height="6" rx="3" fill="#7FDCC0" fill-opacity=".42"/>
                    <rect x="192" y="114" width="180" height="32" rx="6" fill="#061D1A" stroke="#7FDCC0" stroke-opacity=".25"/>
                    <path class="aio-sine" d="M210 130 C226 114, 242 114, 258 130 S290 146, 306 130 S338 114, 354 130" pathLength="1" fill="none" stroke="#E8892B" stroke-width="2.4" stroke-linecap="round"/>
                    <g>
                      <rect x="64" y="180" width="48" height="10" rx="3" fill="#EAF2EF"/>
                      <rect x="120" y="180" width="48" height="10" rx="3" fill="#7FDCC0"/>
                      <rect x="176" y="180" width="48" height="10" rx="3" fill="#2A9D8F"/>
                      <rect x="232" y="180" width="48" height="10" rx="3" fill="#E8892B"/>
                      <rect x="288" y="180" width="48" height="10" rx="3" fill="#5D8C84"/>
                      <rect x="344" y="180" width="52" height="10" rx="3" fill="#1D4A43"/>
                    </g>
                  </svg>
                </div>

                <div class="aio-divider" aria-hidden="true">
                  <span class="aio-knob">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="m9 8-4 4 4 4M15 8l4 4-4 4"/></svg>
                  </span>
                </div>

                <span class="bench__tag bench__tag--before">قبل از تعمیر</span>
                <span class="bench__tag bench__tag--after">پس از تعمیر</span>
              </div>
            </div>
            <div class="aio-chin" aria-hidden="true">
              <span class="aio-chin__mark"></span>
              <span class="aio-chin__led"></span>
            </div>
          </div>
          <svg class="aio-stand" viewBox="0 0 360 44" aria-hidden="true">
            <defs>
              <linearGradient id="standMetal" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0" stop-color="#8FA19C"/>
                <stop offset="1" stop-color="#C8D2CE"/>
              </linearGradient>
              <linearGradient id="baseMetal" x1="0" y1="0" x2="1" y2="0">
                <stop offset="0" stop-color="#9EB0AA"/>
                <stop offset=".5" stop-color="#D7DFDC"/>
                <stop offset="1" stop-color="#9EB0AA"/>
              </linearGradient>
            </defs>
            <ellipse cx="180" cy="40" rx="112" ry="3.5" fill="#0D3B36" fill-opacity=".14"/>
            <path d="M156 0h48l8 33h-64z" fill="url(#standMetal)"/>
            <rect x="104" y="32" width="152" height="7" rx="3.5" fill="url(#baseMetal)"/>
            <line x1="112" y1="33.5" x2="248" y2="33.5" stroke="#ffffff" stroke-opacity=".55" stroke-width="1"/>
          </svg>
          <div class="bench__dock">
            <ul class="bench__metrics">
              <li class="bench__metric"><b>ورودی تصویر</b><span class="bench__val bench__val--ok"><i class="bench__dot"></i>سالم</span></li>
              <li class="bench__metric"><b>برد تغذیه</b><span class="bench__val bench__val--ok"><i class="bench__dot"></i>تعمیر شد</span></li>
              <li class="bench__metric"><b>بک‌لایت و پنل</b><span class="bench__val bench__val--ok"><i class="bench__dot"></i>تست کامل</span></li>
            </ul>
            <p class="bench__res"><b>اول عیب‌یابی دقیق، بعد اعلام هزینه.</b> تحویل دستگاه پس از تست کامل زیر بار.</p>
          </div>
        </div>
      </div>'''


# ----------------------------------------------------------------------------
# Cutaway diagrams — service-manual style x-ray of each device.
# Parts carry the legend number; the part the page is about is highlighted.
# ----------------------------------------------------------------------------
def _m(n, x, y, on):
    return (f'<g class="m{" m--on" if on else ""}"><circle cx="{x}" cy="{y}" r="12.5"/>'
            f'<text x="{x}" y="{y + 1}">{fa(n)}</text></g>')


def cut_monitor(on=()):
    o = lambda n: " p--on" if n in on else ""
    return f'''
<svg viewBox="0 0 480 320" role="img" aria-label="نمای فنی مانیتور: برد تغذیه، بک‌لایت، برد اصلی و پنل">
  <rect class="p{o(0)}" x="64" y="22" width="352" height="226" rx="14"/>
  <rect class="p p--thin{o(4)}" x="80" y="38" width="320" height="168" rx="4"/>
  <g class="p p--thin{o(2)}" fill="none">
    <rect x="92" y="44" width="296" height="8" rx="2"/><rect x="92" y="192" width="296" height="8" rx="2"/>
    <path d="M100 48h272M100 196h272" stroke-dasharray="3 7" stroke-width="3"/>
  </g>
  <g class="p{o(1)}">
    <rect x="80" y="212" width="140" height="28" rx="3"/>
    <rect class="p--thin" x="88" y="218" width="22" height="16" rx="2" fill="none"/>
    <circle class="p--thin" cx="126" cy="226" r="7" fill="none"/>
    <rect class="p--thin" x="142" y="218" width="30" height="7" rx="2" fill="none"/>
    <rect class="p--thin" x="142" y="228" width="52" height="7" rx="2" fill="none"/>
    <rect class="p--thin" x="196" y="218" width="16" height="16" rx="2" fill="none"/>
  </g>
  <g class="p{o(3)}">
    <rect x="232" y="212" width="168" height="28" rx="3"/>
    <rect class="p--thin" x="244" y="218" width="26" height="16" rx="2" fill="none"/>
    <rect class="p--thin" x="280" y="218" width="16" height="16" rx="2" fill="none"/>
    <path class="p--thin" d="M306 220h80M306 226h80M306 232h52" fill="none"/>
    <rect class="p--thin" x="372" y="216" width="20" height="20" rx="2" fill="none"/>
  </g>
  <rect class="p p--thin" x="228" y="248" width="24" height="26" rx="3" fill="none"/>
  <rect class="p" x="160" y="274" width="160" height="12" rx="6"/>
  {_m(1, 104, 226, 1 in on)}{_m(2, 86, 52, 2 in on)}{_m(3, 392, 226, 3 in on)}{_m(4, 396, 52, 4 in on)}
</svg>'''


def cut_laptop(on=()):
    o = lambda n: " p--on" if n in on else ""
    return f'''
<svg viewBox="0 0 480 320" role="img" aria-label="نمای فنی لپ‌تاپ: مادربرد، صفحه و کابل، سرویس دوره‌ای و فن، باطری و داک شارژ">
  <rect class="p{o(2)}" x="116" y="18" width="248" height="134" rx="8"/>
  <rect class="p p--thin{o(2)}" x="126" y="28" width="228" height="110" rx="3"/>
  <path class="p p--thin{o(2)}" d="M352 146v34" fill="none" stroke-dasharray="4 5"/>
  <rect class="p" x="60" y="152" width="360" height="128" rx="10"/>
  <g class="p{o(1)}">
    <rect x="206" y="164" width="200" height="74" rx="4"/>
    <rect class="p--thin" x="232" y="176" width="30" height="24" rx="3" fill="none"/>
    <rect class="p--thin" x="276" y="176" width="30" height="24" rx="3" fill="none"/>
    <path class="p--thin" d="M330 178h66M330 188h66M330 198h66M330 208h66" fill="none"/>
    <rect class="p--thin" x="228" y="210" width="60" height="18" rx="2" fill="none"/>
  </g>
  <g class="p{o(3)}">
    <circle cx="124" cy="200" r="30"/>
    <circle class="p--thin" cx="124" cy="200" r="6" fill="none"/>
    <path class="p--thin" d="M128 194l16-14M131 203l19 3M120 206l-3 19M117 196l-17-9" fill="none"/>
    <path class="p--thin" d="M158 182h48M158 190h48M158 198h48M158 206h48M158 214h48" fill="none"/>
  </g>
  <rect class="p{o(5)}" x="50" y="178" width="18" height="16" rx="3"/>
  <rect class="p{o(4)}" x="76" y="246" width="330" height="24" rx="4"/>
  <path class="p--thin" d="M88 246v24M394 246v24" fill="none"/>
  {_m(1, 392, 178, 1 in on)}{_m(2, 346, 40, 2 in on)}{_m(3, 106, 174, 3 in on)}{_m(4, 396, 258, 4 in on)}{_m(5, 61, 166, 5 in on)}
</svg>'''


def cut_printer(on=()):
    o = lambda n: " p--on" if n in on else ""
    return f'''
<svg viewBox="0 0 480 320" role="img" aria-label="نمای فنی پرینتر لیزری: کارتریج و درام، غلتک‌های کشنده، فیوزر و مسیر کاغذ">
  <rect class="p p--thin{o(4)}" x="160" y="26" width="160" height="94" rx="3"/>
  <path class="p--thin" d="M176 46h128M176 62h128M176 78h96" fill="none" stroke-dasharray="6 6"/>
  <rect class="p" x="44" y="112" width="392" height="156" rx="12"/>
  <path class="p p--thin{o(4)}" d="M240 116v34a14 14 0 0 1-14 14H120a14 14 0 0 0-14 14v20a14 14 0 0 0 14 14h236a14 14 0 0 0 14-14v-20a14 14 0 0 0-14-14h-8"
        fill="none" stroke-dasharray="6 6"/>
  <g class="p{o(2)}">
    <circle cx="240" cy="104" r="9"/><circle cx="240" cy="130" r="7"/>
    <circle cx="106" cy="188" r="7"/><circle cx="356" cy="174" r="7"/>
  </g>
  <g class="p{o(1)}">
    <rect x="146" y="222" width="122" height="36" rx="5"/>
    <circle class="p--thin" cx="206" cy="240" r="13" fill="none"/>
    <path class="p--thin" d="M156 232h30M156 248h30" fill="none"/>
  </g>
  <g class="p{o(3)}">
    <rect x="288" y="222" width="118" height="36" rx="5"/>
    <circle class="p--thin" cx="308" cy="240" r="9" fill="none"/>
    <path class="p--thin" d="M330 246c-.7-1.4.7-2.3 0-3.8s.7-2.4 0-3.8M338 246c-.7-1.4.7-2.3 0-3.8s.7-2.4 0-3.8M346 246c-.7-1.4.7-2.3 0-3.8s.7-2.4 0-3.8M380 232h16M380 248h16" fill="none"/>
  </g>
  {_m(1, 262, 230, 1 in on)}{_m(2, 240, 90, 2 in on)}{_m(3, 398, 230, 3 in on)}{_m(4, 106, 166, 4 in on)}
</svg>'''


def cut_tv(on=()):
    o = lambda n: " p--on" if n in on else ""
    bars = "".join(f'<rect x="64" y="{y}" width="352" height="7" rx="2"/>'
                   f'<path d="M72 {y + 3.5}h336" stroke-dasharray="3 9" stroke-width="3"/>' for y in (62, 108, 154))
    return f'''
<svg viewBox="0 0 480 320" role="img" aria-label="نمای فنی تلویزیون: نوارهای LED، برد تغذیه و درایور، مادربرد، T-CON و پنل">
  <rect class="p{o(4)}" x="40" y="30" width="400" height="236" rx="10"/>
  <rect class="p p--thin{o(4)}" x="52" y="42" width="376" height="200" rx="3"/>
  <g class="p p--thin{o(1)}" fill="none">{bars}</g>
  <g class="p{o(2)}">
    <rect x="64" y="196" width="122" height="36" rx="4"/>
    <rect class="p--thin" x="72" y="204" width="20" height="20" rx="2" fill="none"/>
    <path class="p--thin" d="M100 208h78M100 216h78M100 224h50" fill="none"/>
  </g>
  <g class="p{o(3)}">
    <rect x="206" y="196" width="150" height="36" rx="4"/>
    <rect class="p--thin" x="216" y="204" width="26" height="20" rx="2" fill="none"/>
    <rect class="p--thin" x="250" y="204" width="26" height="20" rx="2" fill="none"/>
    <path class="p--thin" d="M286 208h62M286 216h62M286 224h62" fill="none"/>
  </g>
  <g class="p{o(4)}">
    <rect x="372" y="196" width="48" height="36" rx="4"/>
    <path class="p--thin" d="M380 206h32M380 214h32M380 222h32" fill="none"/>
  </g>
  <rect class="p p--thin" x="226" y="266" width="28" height="12" rx="2" fill="none"/>
  <rect class="p" x="170" y="278" width="140" height="10" rx="5"/>
  {_m(1, 84, 84, 1 in on)}{_m(2, 176, 214, 2 in on)}{_m(3, 344, 214, 3 in on)}{_m(4, 396, 178, 4 in on)}
</svg>'''


def cut_pc(on=()):
    o = lambda n: " p--on" if n in on else ""
    return f'''
<svg viewBox="0 0 480 320" role="img" aria-label="نمای فنی کامپیوتر رومیزی: منبع تغذیه، مادربرد، رم، کارت گرافیک، ذخیره‌سازی و خنک‌کاری">
  <rect class="p" x="150" y="12" width="180" height="296" rx="10"/>
  <path class="p--thin" d="M158 34h164" fill="none" stroke-dasharray="5 5"/>
  <g class="p{o(3)}">
    <rect x="170" y="46" width="122" height="70" rx="4"/>
    <rect class="p--thin" x="180" y="56" width="30" height="30" rx="3" fill="none"/>
    <path class="p--thin" d="M222 56h60M222 66h60M222 76h60M222 86h60" fill="none"/>
    <rect class="p--thin" x="178" y="98" width="106" height="10" rx="2" fill="none"/>
  </g>
  <g class="p{o(5)}">
    <rect x="170" y="126" width="122" height="30" rx="4"/>
    <circle class="p--thin" cx="188" cy="141" r="10" fill="none"/>
    <circle class="p--thin" cx="214" cy="141" r="10" fill="none"/>
    <circle class="p--thin" cx="240" cy="141" r="10" fill="none"/>
    <path class="p--thin" d="M258 134h26M258 141h26M258 148h26" fill="none"/>
  </g>
  <g class="p{o(2)}">
    <rect x="170" y="166" width="122" height="36" rx="4"/>
    <circle class="p--thin" cx="188" cy="184" r="11" fill="none"/>
    <circle class="p--thin" cx="214" cy="184" r="11" fill="none"/>
    <path class="p--thin" d="M232 176h52M232 184h52M232 192h52" fill="none"/>
  </g>
  <g class="p{o(6)}">
    <rect x="170" y="212" width="122" height="30" rx="4"/>
    <path class="p--thin" d="M178 222h106M178 232h70" fill="none"/>
  </g>
  <g class="p{o(1)}">
    <rect x="170" y="252" width="122" height="44" rx="4"/>
    <circle class="p--thin" cx="196" cy="274" r="14" fill="none"/>
    <path class="p--thin" d="M222 264h60M222 272h60M222 280h60M222 288h60" fill="none"/>
  </g>
  {_m(1, 286, 262, 1 in on)}{_m(2, 286, 176, 2 in on)}{_m(3, 286, 56, 3 in on)}{_m(5, 286, 136, 5 in on)}{_m(6, 286, 222, 6 in on)}
</svg>'''




def cut_aio(on=()):
    o = lambda n: " p--on" if n in on else ""
    return f'''
<svg viewBox="0 0 480 320" role="img" aria-label="نمای فنی آل‌این‌وان: برد تغذیه، مادربرد، سرویس دوره‌ای و SSD/رم، بک‌لایت و پنل">
  <rect class="p{o(4)}" x="56" y="18" width="368" height="236" rx="14"/>
  <circle class="p p--thin" cx="240" cy="28" r="3" fill="none"/>
  <rect class="p p--thin{o(4)}" x="72" y="38" width="336" height="174" rx="4"/>
  <g class="p p--thin{o(4)}" fill="none">
    <rect x="84" y="44" width="312" height="7" rx="2"/>
    <path d="M92 47.5h296" stroke-dasharray="3 7" stroke-width="3"/>
  </g>
  <g class="p{o(3)}">
    <rect x="84" y="64" width="136" height="74" rx="5"/>
    <circle class="p--thin" cx="118" cy="101" r="22" fill="none"/>
    <circle class="p--thin" cx="118" cy="101" r="5" fill="none"/>
    <path class="p--thin" d="M121 96l12-10M123 104l14 2M115 106l-2 14M113 98l-12-7" fill="none"/>
    <rect class="p--thin" x="150" y="74" width="58" height="14" rx="2" fill="none"/>
    <rect class="p--thin" x="150" y="96" width="58" height="32" rx="2" fill="none"/>
  </g>
  <g class="p{o(2)}">
    <rect x="234" y="64" width="162" height="82" rx="5"/>
    <rect class="p--thin" x="250" y="76" width="34" height="28" rx="3" fill="none"/>
    <rect class="p--thin" x="294" y="76" width="24" height="28" rx="3" fill="none"/>
    <path class="p--thin" d="M328 80h56M328 90h56M328 100h56M250 116h134M250 128h96" fill="none"/>
  </g>
  <g class="p{o(1)}">
    <rect x="84" y="152" width="150" height="48" rx="5"/>
    <rect class="p--thin" x="96" y="164" width="24" height="24" rx="2" fill="none"/>
    <circle class="p--thin" cx="138" cy="176" r="9" fill="none"/>
    <path class="p--thin" d="M158 168h64M158 178h64M158 188h42" fill="none"/>
  </g>
  <g class="p p--thin">
    <rect x="248" y="160" width="148" height="40" rx="4" fill="none"/>
    <path d="M262 174h120M262 186h88" fill="none"/>
  </g>
  <line class="p--thin" x1="60" y1="224" x2="420" y2="224"/>
  <path class="p" d="M224 254h32l6 24h-44z"/>
  <rect class="p" x="156" y="278" width="168" height="12" rx="6"/>
  {_m(1, 98, 166, 1 in on)}{_m(2, 382, 78, 2 in on)}{_m(3, 98, 78, 3 in on)}{_m(4, 388, 48, 4 in on)}
</svg>'''

CUTS = {"monitor": cut_monitor, "laptop": cut_laptop, "aio": cut_aio, "tv": cut_tv, "printer": cut_printer, "pc": cut_pc}

LEGEND = {
    "monitor": [("برد تغذیه و درایور", "/monitor-repair/power-board/"),
                ("بک‌لایت (نوارهای LED)", "/monitor-repair/backlight/"),
                ("برد اصلی و T-CON", "/monitor-repair/"),
                ("پنل", "/monitor-repair/panel-replacement/")],
    "laptop": [("مادربرد و مدار شارژ", "/laptop-repair/motherboard/"),
               ("صفحه و کابل آن", "/laptop-repair/screen-replacement/"),
               ("سرویس دوره‌ای و فن", "/laptop-repair/"),
               ("باطری", "/laptop-repair/battery-replacement/"),
               ("داک شارژ", "/laptop-repair/motherboard/")],
    "printer": [("کارتریج و درام", "/printer-repair/laser/"),
                ("غلتک‌های کشندهٔ کاغذ", "/printer-repair/laser/"),
                ("فیوزر (واحد حرارتی)", "/printer-repair/laser/"),
                ("مسیر کاغذ و سنسورها", "/printer-repair/")],
    "aio": [("برد تغذیه و آداپتور", "/all-in-one-repair/"),
            ("مادربرد و پردازنده", "/all-in-one-repair/"),
            ("سرویس دوره‌ای و ارتقا (SSD و رم)", "/all-in-one-repair/"),
            ("بک‌لایت و پنل", "/all-in-one-repair/")],
    "tv": [("نوارهای LED (بک‌لایت)", "/tv-repair/backlight/"),
           ("برد تغذیه و درایور", "/tv-repair/board/"),
           ("مادربرد", "/tv-repair/board/"),
           ("T-CON و پنل", "/tv-repair/")],
    "pc": [("منبع تغذیه", "/computer-repair/"),
           ("کارت گرافیک", "/computer-repair/"),
           ("مادربرد و پردازنده", "/computer-repair/"),
           ("ذخیره‌سازی (هارد/SSD)", "/computer-repair/"),
           ("رم", "/computer-repair/")],
}


def cut(base, device, on=(), caption=""):
    items = []
    for n, (name, href) in enumerate(LEGEND[device], start=1):
        items.append(f'<li class="{"is-on" if n in on else ""}"><b>{fa(n)}</b>'
                     f'<a href="{base.lstrip("/")}{href.lstrip("/")}index.html">{name}</a></li>')
    return f'''
        <figure class="cut">
          {CUTS[device](on)}
          <figcaption class="cut__cap">{caption}</figcaption>
          <ol class="cut__legend">{''.join(items)}</ol>
        </figure>'''


# ----------------------------------------------------------------------------
# Article thumbnails: bench-dark panel, device line art, the fault in orange.
# ----------------------------------------------------------------------------
def thumb(kind):
    grid = ('<pattern id="g{0}" width="20" height="20" patternUnits="userSpaceOnUse">'
            '<path d="M20 0H0v20" fill="none" stroke="#fff" stroke-opacity=".05"/></pattern>').format(kind[:3])
    w = 'stroke="#EAF2EF" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    a = 'stroke="#E8892B" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "mon_dark":      # monitor on, picture missing
        body = (f'<rect x="92" y="44" width="136" height="86" rx="7" {w}/>'
                f'<rect x="101" y="53" width="118" height="68" rx="3" fill="#0A2A26"/>'
                f'<path d="M100 120l30-34 22 22 18-30 30 42" {a} stroke-opacity=".5" stroke-width="2"/>'
                f'<path d="M160 130v14M136 146h48" {w}/><circle cx="214" cy="40" r="3.5" fill="#6FD3B4"/>')
    elif kind == "mon_line":    # vertical line on panel
        body = (f'<rect x="92" y="44" width="136" height="86" rx="7" {w}/>'
                f'<rect x="101" y="53" width="118" height="68" rx="3" fill="#0A2A26"/>'
                f'<path d="M150 54v66M178 54v66" {a}/>'
                f'<path d="M160 130v14M136 146h48" {w}/>')
    elif kind == "mon_timer":   # few seconds then off
        body = (f'<rect x="92" y="44" width="136" height="86" rx="7" {w}/>'
                f'<rect x="101" y="53" width="118" height="68" rx="3" fill="#0A2A26"/>'
                f'<circle cx="160" cy="87" r="17" {a}/><path d="M160 78v9l6 4" {a}/>'
                f'<path d="M160 130v14M136 146h48" {w}/>')
    elif kind == "lap_heat":
        body = (f'<rect x="104" y="52" width="112" height="70" rx="5" {w}/>'
                f'<rect x="112" y="60" width="96" height="54" rx="2" fill="#0A2A26"/>'
                f'<path d="M138 40c-4-6 4-9 0-16M160 40c-4-6 4-9 0-16M182 40c-4-6 4-9 0-16" {a}/>'
                f'<path d="M88 130h144l-10-10H98z" {w}/>')
    elif kind == "lap_charger":
        body = (f'<rect x="100" y="50" width="120" height="72" rx="5" {w}/>'
                f'<rect x="108" y="58" width="104" height="56" rx="2" fill="#0A2A26"/>'
                f'<rect x="132" y="78" width="40" height="18" rx="3" {a}/><path d="M174 83v8" {a}/>'
                f'<path d="M84 130h152l-10-10H94z" {w}/>')
    elif kind == "pr_jam":
        body = (f'<path d="M116 62V40h88v22" {w}/><rect x="92" y="62" width="136" height="52" rx="6" {w}/>'
                f'<path d="M118 102h84v34h-84z" {w}/>'
                f'<path d="M128 96h64l-8 10 8 10-8 10H128" {a}/>')
    elif kind == "pr_head":
        body = (f'<path d="M116 62V40h88v22" {w}/><rect x="92" y="62" width="136" height="52" rx="6" {w}/>'
                f'<path d="M118 102h84v34h-84z" {w}/>'
                f'<path d="M132 112h56M132 120h40M132 128h48" {a}/>')
    elif kind == "tv_dark":     # sound yes, picture no
        body = (f'<rect x="80" y="46" width="160" height="92" rx="6" {w}/>'
                f'<rect x="88" y="54" width="144" height="76" rx="2" fill="#0A2A26"/>'
                f'<path d="M136 88v8M148 82a12 12 0 0 1 0 20M158 76a20 20 0 0 1 0 32" {a}/>'
                f'<path d="M136 138v10M112 150h96" {w}/>')
    else:                       # generic: monitor + wrench
        body = (f'<rect x="92" y="44" width="136" height="86" rx="7" {w}/>'
                f'<path d="M160 130v14M136 146h48" {w}/>'
                f'<path d="M140 96l24-24M170 66a8 8 0 1 1-8 14l-6 6" {a}/>')
    return (f'<svg viewBox="0 0 320 180" aria-hidden="true"><defs>{grid}</defs>'
            f'<rect width="320" height="180" fill="#0C312C"/><rect width="320" height="180" fill="url(#g{kind[:3]})"/>'
            f'{body}</svg>')


# ----------------------------------------------------------------------------
# Chrome
# ----------------------------------------------------------------------------
NAV = [("index.html", "خانه", "home"), ("shop/index.html", "فروشگاه", "shop"),
       ("services/index.html", "خدمات", "services"), ("monitor-repair/index.html", "تعمیر مانیتور", "monitor"),
       ("laptop-repair/index.html", "تعمیر لپ‌تاپ", "laptop"), ("blog/index.html", "مقالات", "blog"),
       ("contact/index.html", "تماس و آدرس", "contact")]
NAV_MOBILE = [("index.html", "خانه", "home"), ("services/index.html", "همهٔ خدمات", "services"),
              ("monitor-repair/index.html", "تعمیر مانیتور", "monitor"), ("laptop-repair/index.html", "تعمیر لپ‌تاپ", "laptop"),
              ("all-in-one-repair/index.html", "تعمیر آل‌این‌وان", "aio"), ("tv-repair/index.html", "تعمیر تلویزیون", "tv"),
              ("computer-repair/index.html", "تعمیر کامپیوتر", "pc"), ("printer-repair/index.html", "تعمیر پرینتر", "printer"),
              ("shop/index.html", "فروشگاه", "shop"), ("blog/index.html", "مقالات", "blog"),
              ("about/index.html", "درباره ما", "about"), ("contact/index.html", "تماس و آدرس", "contact")]

FX_SCRIPT = '<script>(function(){var r=document.documentElement,m="system";try{var s=localStorage.getItem("bm-theme-mode");if(s==="light"||s==="dark")m=s}catch(e){}r.setAttribute("data-theme-mode",m);var dk=m==="dark"||(m==="system"&&matchMedia&&matchMedia("(prefers-color-scheme:dark)").matches);if(dk)r.setAttribute("data-theme","dark");if(!matchMedia||!matchMedia("(prefers-reduced-motion:reduce)").matches)r.classList.add("fx")})()</script>'


def head(base, title, desc, kw="", canonical="", og_type="website", og_title="", og_desc="",
         ld="", extra_head="", preload_bold=False):
    if not canonical:
        raise ValueError("canonical URL is required")
    pre = (f'<link rel="preload" href="{base}assets/fonts/Vazirmatn-Bold.woff2" as="font" type="font/woff2" crossorigin>\n'
           if preload_bold else "")
    return f'''<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{kw}">
<meta name="author" content="مانیتور بزرگمهر">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="fa-IR" href="{canonical}">
<link rel="alternate" hreflang="x-default" href="{canonical}">
{FX_SCRIPT}
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="مانیتور بزرگمهر">
<meta property="og:locale" content="fa_IR">
<meta property="og:title" content="{og_title or title}">
<meta property="og:description" content="{og_desc or desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{DOMAIN}/assets/img/og-cover.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{og_title or title}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{og_title or title}">
<meta name="twitter:description" content="{og_desc or desc}">
<meta name="twitter:image" content="{DOMAIN}/assets/img/og-cover.png">
<meta name="geo.region" content="IR-07">
<meta name="geo.placename" content="تهران، ایرانشهر شمالی">
<meta name="theme-color" content="#0D3B36">
<link rel="icon" href="{base}assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{base}assets/img/apple-touch-icon.png">
<link rel="manifest" href="{base}site.webmanifest">
<link rel="preload" href="{base}assets/fonts/Vazirmatn-Regular.woff2" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="{base}assets/css/style.css">
<script src="{base}assets/js/main.js" defer></script>
{ld}
{extra_head}</head>
<body>
<a class="skip" href="#main">پرش به محتوای اصلی</a>
'''


def header(base, active=None):
    def cur(key):
        return ' aria-current="page"' if key == active else ""
    nav = "\n".join(f'        <a href="{base}{h}"{cur(k)}>{t}</a>' for h, t, k in NAV)
    mnav = "\n".join(f'    <a href="{base}{h}"{cur(k)}>{t}</a>' for h, t, k in NAV_MOBILE)
    return f'''
<header class="header">
  <div class="header__bar">
    <div class="wrap header__in">
      <a class="brand" href="{base}index.html" aria-label="مانیتور بزرگمهر، صفحه اصلی">
        <img class="brand__mark" src="{base}assets/img/logo.svg" alt="" width="42" height="42">
        <span class="brand__txt">
          <span class="brand__name">مانیتور بزرگمهر</span>
          <span class="brand__sub">تعمیرات مانیتور، لپ‌تاپ، آل‌این‌وان، تلویزیون و پرینتر</span>
        </span>
      </a>
      <nav class="nav" aria-label="منوی اصلی">
{nav}
      </nav>
      <div class="header__cta">
        <a class="header__phone" href="tel:{TEL}" aria-label="تماس تلفنی با مانیتور بزرگمهر، شماره {TEL_FA}">
          {icon("phone")}
          {TEL_FA}
        </a>
      <button class="theme-btn" type="button" data-theme-toggle aria-label="پوسته: هماهنگ با سیستم" title="پوسته: هماهنگ با سیستم (کلیک برای تغییر)">
        <svg class="theme-btn__auto" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17Z" fill="currentColor" stroke="none"/></svg>
        <svg class="theme-btn__moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.5 14.2A8.5 8.5 0 0 1 9.8 3.5a8.5 8.5 0 1 0 10.7 10.7Z"/></svg>
        <svg class="theme-btn__sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M4.9 4.9l1.6 1.6M17.5 17.5l1.6 1.6M2.5 12h2.2M19.3 12h2.2M4.9 19.1l1.6-1.6M17.5 6.5l1.6-1.6"/></svg>
      </button>
        <button class="burger" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="باز کردن منوی سایت"><span></span></button>
      </div>
    </div>
  </div>
  <div class="mobile-nav" id="mobile-nav">
{mnav}
    <a class="btn btn--accent" href="tel:{TEL}">تماس با مرکز: {TEL_FA}</a>
  </div>
</header>'''


def footer(base):
    def col(title, items):
        return (f'      <div>\n        <h3>{title}</h3>\n        <ul>\n' +
                "".join(f'          <li><a href="{base}{h}">{t}</a></li>\n' for h, t in items) + '        </ul>\n      </div>\n')

    monitor = col("تعمیر مانیتور", [("monitor-repair/index.html", "تعمیر مانیتور"),
                                   ("monitor-repair/backlight/index.html", "تعمیر بک‌لایت مانیتور"),
                                   ("monitor-repair/power-board/index.html", "تعمیر برد تغذیه"),
                                   ("monitor-repair/panel-replacement/index.html", "تعویض پنل")])
    laptop = (f'      <div>\n        <h3>تعمیر لپ‌تاپ</h3>\n        <ul>\n' +
              "".join(f'          <li><a href="{base}{h}">{t}</a></li>\n' for h, t in [
                  ("laptop-repair/index.html", "تعمیر لپ‌تاپ"),
                  ("laptop-repair/motherboard/index.html", "تعمیر مادربرد"),
                  ("laptop-repair/screen-replacement/index.html", "تعویض صفحه"),
                  ("laptop-repair/battery-replacement/index.html", "تعویض باطری"),
                  ("laptop-repair/upgrade/index.html", "ارتقا (SSD و رم)")]) +
              '        </ul>\n        <div class="tag-row"><b>بر اساس برند</b>\n' +
              "".join(f'          <a href="{base}laptop-repair/{s}/index.html">{n}</a>\n' for s, n in [
                  ("asus", "ایسوس"), ("hp", "اچ‌پی"), ("dell", "دل"), ("lenovo", "لنوو"), ("acer", "ایسر"), ("msi", "ام‌اس‌آی")]) +
              '        </div>\n      </div>\n')
    other = col("آل‌این‌وان، تلویزیون و پرینتر", [
        ("all-in-one-repair/index.html", "تعمیر آل‌این‌وان"),
        ("tv-repair/index.html", "تعمیر تلویزیون"),
        ("tv-repair/backlight/index.html", "بک‌لایت تلویزیون"),
        ("tv-repair/board/index.html", "برد تلویزیون"),
        ("computer-repair/index.html", "تعمیر کامپیوتر رومیزی"),
        ("printer-repair/index.html", "تعمیر پرینتر"),
        ("printer-repair/laser/index.html", "پرینتر لیزری"),
        ("printer-repair/inkjet/index.html", "پرینتر جوهرافشان")])
    quick = (f'      <div>\n        <h3>دسترسی و تماس</h3>\n        <ul>\n' +
             "".join(f'          <li><a href="{base}{h}">{t}</a></li>\n' for h, t in [
                 ("shop/index.html", "فروشگاه قطعات"), ("blog/index.html", "مقالات آموزشی"),
                 ("about/index.html", "دربارهٔ ما"), ("contact/index.html", "تماس و آدرس"),
                 ("sitemap.xml", "نقشهٔ سایت")]) +
             f'''        </ul>
        <div class="footer__nap" style="margin-top:14px">
          {ADDRESS}<br>
          <a class="ltr" href="tel:{TEL}">{TEL_FA}</a> و <a class="ltr" href="tel:{TEL_MOBILE}">{MOBILE_FA}</a><br>
          {HOURS_HTML}<br>
          پذیرش سفارش از سراسر ایران با چاپار، ماهکس و تیپاکس
          <div class="footer__msg">
            <a class="msg-pill msg-pill--wa" href="{WA_URL}" target="_blank" rel="noopener">{icon("wa")}واتساپ</a>
            <a class="msg-pill msg-pill--bale" href="{BALE_URL}" target="_blank" rel="noopener">{icon("bale")}بله ({BALE_ID})</a>
          </div>
        </div>
      </div>
''')
    return f'''
<footer class="footer">
  <div class="wrap">
    <div class="footer__grid">
      <div class="footer__brand">
        <a class="brand" href="{base}index.html" style="margin-bottom:14px">
          <img class="brand__mark" src="{base}assets/img/logo.svg" alt="" width="42" height="42" loading="lazy">
          <span class="brand__txt"><span class="brand__name">مانیتور بزرگمهر</span><span class="brand__sub">تعمیرات تخصصی سخت‌افزار</span></span>
        </a>
        <p>بیش از ۲۵ سال تجربه در تعمیر نمایشگر و سخت‌افزار؛ از CRT تا نمایشگرهای امروزی. تهران، ایرانشهر شمالی (نزدیک مترو مریم مقدس) و پذیرش از سراسر ایران با چاپار، ماهکس و تیپاکس.</p>
        <div class="tag-row">
          <a href="{base}monitor-repair/index.html">تعمیر مانیتور</a>
          <a href="{base}laptop-repair/index.html">تعمیر لپ‌تاپ</a>
          <a href="{base}all-in-one-repair/index.html">تعمیر آل‌این‌وان</a>
          <a href="{base}tv-repair/index.html">تعمیر تلویزیون</a>
          <a href="{base}printer-repair/index.html">تعمیر پرینتر</a>
        </div>
      </div>
{monitor}{laptop}{other}{quick}    </div>
    <div class="footer__bottom">
      <span>© <span data-year>۱۴۰۵</span> مانیتور بزرگمهر، تمام حقوق محفوظ است.</span>
      <span>تعمیرات مانیتور، لپ‌تاپ، آل‌این‌وان، تلویزیون و پرینتر — بیش از ۲۵ سال تجربه</span>
    </div>
  </div>
</footer>'''


def callbar():
    return f'''
<div class="callbar" role="region" aria-label="تماس سریع">
  <a class="cb-call" href="tel:{TEL}">
    {icon("phone")}
    تماس فوری
  </a>
  <a class="cb-route" href="{NESHAN}" target="_blank" rel="noopener">
    {icon("pin")}
    مسیریابی
  </a>
</div>
'''


def ld(*blocks):
    """JSON-LD @graph from python dicts."""
    return ('<script type="application/ld+json">\n' +
            json.dumps({"@context": "https://schema.org", "@graph": list(blocks)}, ensure_ascii=False, indent=2) +
            '\n</script>\n')


BUSINESS_ID = DOMAIN + "/#business"
PLACE = {"@type": "Place", "name": "مرکز مانیتور بزرگمهر",
         "address": {"@type": "PostalAddress", "streetAddress": ADDRESS_SHORT, "addressLocality": "تهران",
                     "addressCountry": "IR"}}


def ld_service(base, name, service_type, desc, url_path):
    return {"@type": "Service", "@id": DOMAIN + "/" + url_path + "#service", "name": name,
            "serviceType": service_type, "url": DOMAIN + "/" + url_path, "description": desc,
            "provider": {"@id": BUSINESS_ID}, "areaServed": [{"@type": "Country", "name": "ایران"}, {"@type": "City", "name": "تهران"}],
            "availableChannel": {"@type": "ServiceChannel", "serviceLocation": PLACE,
                                 "servicePhone": {"@type": "ContactPoint", "telephone": "+98-21-88831542",
                                                  "contactType": "customer service"}}}


def ld_breadcrumb(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n,
         **({} if i == len(items) - 1 else {"item": DOMAIN + "/" + h.lstrip("/")})}
        for i, (n, h) in enumerate(items)]}


def ld_faq(faq):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def crumbs(base, items):
    lis = "".join(f'      <li><a href="{base}{h}">{t}</a></li>\n' for t, h in items[:-1])
    return f'''
  <div class="wrap">
    <ol class="crumbs">
{lis}      <li><span aria-current="page">{items[-1][0]}</span></li>
    </ol>
  </div>'''


def related(base, title="خدمات تخصصی مرکز"):
    """Sitewide link columns: every service page links to every sub-topic."""
    def col(h, items):
        return (f'        <div>\n          <h3>{h}</h3>\n          <ul>\n' +
                "".join(f'            <li><a href="{base}{p}">{t}</a></li>\n' for t, p in items) + "          </ul>\n        </div>\n")
    return f'''
  <section class="section section--paper2">
    <div class="wrap">
      <div class="sec-head">
        <h2>{title}</h2>
      </div>
      <div class="linkcols">
{col("تعمیر مانیتور", [("تعمیر مانیتور", "monitor-repair/index.html"), ("تعمیر بک‌لایت مانیتور", "monitor-repair/backlight/index.html"), ("تعمیر برد تغذیه مانیتور", "monitor-repair/power-board/index.html"), ("تعویض پنل مانیتور", "monitor-repair/panel-replacement/index.html")])}\
{col("تعمیر لپ‌تاپ", [("تعمیر لپ‌تاپ", "laptop-repair/index.html"), ("تعمیر مادربرد", "laptop-repair/motherboard/index.html"), ("تعویض صفحه", "laptop-repair/screen-replacement/index.html"), ("تعویض باطری", "laptop-repair/battery-replacement/index.html"), ("ارتقا: SSD و رم", "laptop-repair/upgrade/index.html")])}\
{col("لپ‌تاپ بر اساس برند", [("ایسوس", "laptop-repair/asus/index.html"), ("اچ‌پی", "laptop-repair/hp/index.html"), ("دل", "laptop-repair/dell/index.html"), ("لنوو", "laptop-repair/lenovo/index.html"), ("ایسر", "laptop-repair/acer/index.html"), ("ام‌اس‌آی", "laptop-repair/msi/index.html")])}\
{col("آل‌این‌وان، تلویزیون و پرینتر", [("تعمیر آل‌این‌وان", "all-in-one-repair/index.html"), ("تعمیر بک‌لایت تلویزیون", "tv-repair/backlight/index.html"), ("تعمیر برد تلویزیون", "tv-repair/board/index.html"), ("تعمیر کامپیوتر رومیزی", "computer-repair/index.html"), ("تعمیر پرینتر لیزری", "printer-repair/laser/index.html"), ("تعمیر پرینتر جوهرافشان", "printer-repair/inkjet/index.html"), ("فروشگاه قطعات", "shop/index.html")])}\
{col("راهنماهای تعمیر", [("مانیتور روشن است ولی تصویر ندارد", "blog/monitor-no-display/index.html"), ("لپ‌تاپ داغ می‌کند", "blog/laptop-overheating/index.html"), ("تلویزیون صدا دارد ولی تصویر ندارد", "blog/tv-backlight/index.html"), ("گیر کاغذ پرینتر", "blog/printer-paper-jam/index.html"), ("همهٔ مقالات", "blog/index.html")])}      </div>
    </div>
  </section>'''


def cta(base, h2, p, ghost="مسیریابی"):
    return f'''
  <section class="section section--tight">
    <div class="wrap">
      <div class="cta-band">
        <div class="cta-band__in">
          <div>
            <h2>{h2}</h2>
            <p>{p}</p>
          </div>
          <div class="btn-row">
            <a class="btn btn--accent" href="tel:{TEL}">{TEL_FA}</a>
            <a class="btn btn--light" href="{base}contact/index.html">{ghost}</a>
          </div>
        </div>
      </div>
    </div>
  </section>'''
