# -*- coding: utf-8 -*-
"""
polish.py — یک‌بار اجرا شود:  python tools/polish.py
۱) صفحات موجود را درجا به‌روز می‌کند (لوگو/آیکون‌ها، حذف برچسب‌ها و انیمیشن‌های عمومی، هدر و فوتر تازه، نقشهٔ فنی).
۲) صفحات تازه (زیرموضوع‌ها، برندها، کامپیوتر رومیزی و مقاله‌ها) را می‌سازد.
۳) sitemap.xml را از روی فهرست کامل صفحه‌ها بازمی‌سازد.
خروجی HTML ساده است؛ برای انتشار به این اسکریپت نیازی نیست.
"""
import io, os, re, sys, json, glob

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import bmsite as S
import content_services as C1
import content_services2 as C2
import content_articles as A

os.chdir(ROOT)
DOMAIN = S.DOMAIN
FX = S.FX_SCRIPT
LOG = []


def log(msg):
    LOG.append(msg)


def read(p):
    return io.open(p, encoding="utf-8").read()


ASSET_VERSION = "12"  # بعد از هر تغییر در css/js/لوگو یکی بالا ببرید تا مرورگرها نسخهٔ تازه را بگیرند
_BUST = re.compile(r'((?:src|href)="(?:\.\./)*assets/(?:css|js|img)/[^"?#]+\.(?:css|js|svg|png))"')


def write(p, s):
    d = os.path.dirname(p)
    if d and not os.path.isdir(d):
        os.makedirs(d)
    if p.endswith(".html"):
        s = _BUST.sub(lambda m: m.group(1) + "?v=" + ASSET_VERSION + '"', s)
    io.open(p, "w", encoding="utf-8", newline="\n").write(s)


# ---------------------------------------------------------------- icon mapping
SIGS = [("M6.6 3h3l1.5 4-2 1.5", "phone"), ("M12 21s7-5.6 7-11a7 7 0 1 0-14 0", "pin"),
        ("m4 12.5 5 5L20 6.5", "check"), ("m9 12 2 2 4-4", "check"), ("M14 6l-6 6 6 6", None),
        ("M5 12h14", "minus"), ("M12 7v5l3.5 2", "clock"), ("m16.5 16.5 4 4", "search"),
        ("M8 3.5l4 3.5 4-3.5", "tv"), ("M2 3.5l4 3.5 4-3.5", "route"), ("M8 20h8M12 16v4", "monitor"),
        ("M2 19h20l-1.6-2.6H3.6L2 19Z", "laptop"), ("M7 9V4h10v5", "printer"),
        ("M10 3v4M14 3v4", "chip"), ("M12 3l7 3v6c0 4.4", "shield"),
        ("M11 16.95V7.05", "shield")]
SYMPTOM = [("مانیتور تصویر ندارد", "mon_off"), ("چند ثانیه", "mon_timer"), ("خط عمودی", "mon_line"),
           ("لکهٔ سفید", "mon_spot"), ("سوسو", "mon_flick"), ("وزوز", "mon_buzz"),
           ("آل‌این‌وان روشن نمی‌شود", "aio_off"), ("آل‌این‌وان داغ", "aio_heat"),
           ("لپ‌تاپ روشن نمی‌شود", "lap_off"), ("شارژ نمی‌شود", "lap_nochg"), ("داغ شدن", "lap_heat"),
           ("کاغذ می‌خورد", "pr_jam"), ("چاپ خط‌دار", "pr_lines"), ("تلویزیون صدا دارد", "tv_sound"),
           ("چند لحظه روشن", "tv_power")]


def classify(svg):
    vb = re.search(r'viewBox="([^"]+)"', svg)
    if vb and vb.group(1) != "0 0 24 24":
        return "keep"
    for sig, name in SIGS:
        if sig in svg:
            return name
    return "keep"


def swap_icons(html):
    """Replace small inline svgs with the new family; drop link chevrons."""
    stat = {"icon": 0, "chevron": 0, "keep": 0}

    def repl(m):
        svg = m.group(0)
        name = classify(svg)
        if name == "keep":
            stat["keep"] += 1
            return svg
        if name is None:
            stat["chevron"] += 1
            return ""
        if name == "minus":
            stat["keep"] += 1
            return svg          # handled with the surrounding <li> text below
        stat["icon"] += 1
        return S.icon(name)

    html = re.sub(r"<svg\b.*?</svg>", repl, html, flags=re.S)

    # symptom list: the icon says what the symptom is (old markup: a bare dash in every row)
    def li_repl(m):
        text = m.group(2)
        for key, name in SYMPTOM:
            if key in text:
                stat["icon"] += 1
                return m.group(1) + S.icon(name) + text + m.group(3)
        return m.group(0)
    html = re.sub(r"(<li>)<svg\b.*?M5 12h14.*?</svg>(.*?)(</li>)", li_repl, html, flags=re.S)
    return html, stat


# ---------------------------------------------------------------- generic transforms
def strip_generic(html):
    n = {}
    html, n["eyebrow"] = re.subn(r'[ \t]*<p class="eyebrow">[^<]*</p>\n', "", html)
    html, a = re.subn(r' class="reveal"', "", html)
    html, b = re.subn(r' class="reveal ', ' class="', html)
    html, c = re.subn(r' reveal"', '"', html)
    html, d = re.subn(r' reveal ', ' ', html)
    n["reveal"] = a + b + c + d
    html, n["hl"] = re.subn(r'<span class="hl">([^<]*)</span>', r"\1", html)
    html = html.replace('alt="نشان مانیتور بزرگمهر"', 'alt=""')
    return html, n


def add_fx(html):
    if 'classList.add("fx")' in html:
        return html
    return re.sub(r'(<meta name="viewport"[^>]*>\n)', r"\1" + FX + "\n", html, count=1)


def swap_chrome(html, base, active):
    html, n1 = re.subn(r'<header class="header">.*?</header>', lambda m: S.header(base, active), html, flags=re.S)
    html, n2 = re.subn(r'<footer class="footer">.*?</footer>', lambda m: S.footer(base), html, flags=re.S)
    html, n3 = re.subn(r'<div class="callbar"[^>]*>.*?</div>(?=\s*(?:<script|</body>))', lambda m: S.callbar().strip(), html, flags=re.S)
    return html, {"header": n1, "footer": n2, "callbar": n3}


FIX_ITEMS = [("تعمیر مانیتور بدون تصویر", "monitor-repair/index.html", "monitor"),
             ("تعمیر بک‌لایت مانیتور", "monitor-repair/backlight/index.html", "monitor"),
             ("تعمیر برد تغذیه مانیتور", "monitor-repair/power-board/index.html", "monitor"),
             ("تعویض پنل مانیتور", "monitor-repair/panel-replacement/index.html", "monitor"),
             ("تعمیر مادربرد لپ‌تاپ", "laptop-repair/motherboard/index.html", "laptop"),
             ("تعویض صفحهٔ لپ‌تاپ", "laptop-repair/screen-replacement/index.html", "laptop"),
             ("تعویض باطری لپ‌تاپ", "laptop-repair/battery-replacement/index.html", "laptop"),
             ("ارتقای SSD و رم لپ‌تاپ", "laptop-repair/upgrade/index.html", "laptop"),
             ("تعمیر آل‌این‌وان (All-in-One)", "all-in-one-repair/index.html", "aio"),
             ("تعمیر بک‌لایت تلویزیون", "tv-repair/backlight/index.html", "tv"),
             ("تعمیر برد تلویزیون", "tv-repair/board/index.html", "tv"),
             ("تعمیر کامپیوتر رومیزی", "computer-repair/index.html", "pc"),
             ("تعمیر پرینتر لیزری", "printer-repair/laser/index.html", "printer"),
             ("تعمیر پرینتر جوهرافشان", "printer-repair/inkjet/index.html", "printer"),
             ("فروشگاه قطعات و لوازم", "shop/index.html", "store")]


def fixlist(base):
    def group(dup=False):
        aria = ' aria-hidden="true"' if dup else ''
        tab = ' tabindex="-1"' if dup else ''
        lis = "".join(
            f'          <li><a href="{base}{h}"{tab}><span class="fixpill__ico" aria-hidden="true">{S.icon(ico)}</span><span>{t}</span></a></li>\n'
            for t, h, ico in FIX_ITEMS
        )
        return f'        <ul class="fixrail__group"{aria}>\n{lis}        </ul>\n'
    return (
        '  <nav class="fixlist" aria-label="خدمات سریع مرکز" data-rail>\n'
        '    <div class="wrap fixlist__in">\n'
        '      <button class="fixrail__btn" type="button" data-rail-dir="1" aria-label="مشاهدهٔ خدمات قبلی">'
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>'
        '</button>\n'
        '      <div class="fixrail__viewport" data-rail-vp>\n'
        '        <div class="fixrail__track" data-rail-track>\n'
        + group(False) + group(True) +
        '        </div>\n'
        '      </div>\n'
        '      <button class="fixrail__btn" type="button" data-rail-dir="-1" aria-label="مشاهدهٔ خدمات بعدی">'
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 6-6 6 6 6"/></svg>'
        '</button>\n'
        '    </div>\n'
        '  </nav>\n'
    )


# ---------------------------------------------------------------- home
def do_home():
    p = "index.html"
    h = read(p)
    h = add_fx(h)
    h, n = strip_generic(h)
    h, st = swap_icons(h)
    h, nc = swap_chrome(h, "", "home")
    # hero: remove the old art, drop the highlight, install the bench readout
    h, k1 = re.subn(r'      <div class="hero__art">.*?\n      </div>(?=\n    </div>\n  </section>)', lambda m: S.bench("").lstrip("\n"), h, flags=re.S)
    h, k2 = re.subn(r'  <div class="ticker" aria-hidden="true">.*?\n  </div>\n', lambda m: fixlist(""), h, flags=re.S)
    # compact homepage: no link wall in the middle
    k3 = 0
    # JSON-LD: richer offer catalog
    def ld_repl(m):
        data = json.loads(m.group(1))
        biz = data["@graph"][0]
        offers = []
        for nm, u in [("تعمیر مانیتور", "monitor-repair/"), ("تعمیر بک‌لایت مانیتور", "monitor-repair/backlight/"),
                      ("تعمیر برد تغذیه مانیتور", "monitor-repair/power-board/"), ("تعویض پنل مانیتور", "monitor-repair/panel-replacement/"),
                      ("تعمیر لپ‌تاپ", "laptop-repair/"), ("تعمیر مادربرد لپ‌تاپ", "laptop-repair/motherboard/"),
                      ("تعویض صفحهٔ لپ‌تاپ", "laptop-repair/screen-replacement/"), ("تعویض باطری لپ‌تاپ", "laptop-repair/battery-replacement/"),
                      ("ارتقای لپ‌تاپ", "laptop-repair/upgrade/"),
                      ("تعمیر آل‌این‌وان", "all-in-one-repair/"),
                      ("تعمیر تلویزیون", "tv-repair/"), ("تعمیر بک‌لایت تلویزیون", "tv-repair/backlight/"),
                      ("تعمیر برد تلویزیون", "tv-repair/board/"), ("تعمیر کامپیوتر رومیزی", "computer-repair/"),
                      ("تعمیر پرینتر", "printer-repair/"), ("تعمیر پرینتر لیزری", "printer-repair/laser/"),
                      ("تعمیر پرینتر جوهرافشان", "printer-repair/inkjet/")]:
            offers.append({"@type": "Offer", "itemOffered": {"@type": "Service", "name": nm, "url": DOMAIN + "/" + u}})
        biz["hasOfferCatalog"]["itemListElement"] = offers
        biz["slogan"] = "اول عیب را پیدا می‌کنیم، بعد هزینه را می‌گوییم"
        biz["knowsAbout"] = ["تعمیر مانیتور", "تعمیر برد تغذیه", "بک‌لایت", "تعمیر مادربرد لپ‌تاپ", "سرویس دوره‌ای لپ‌تاپ", "تعمیر آل‌این‌وان", "تعمیر تلویزیون", "تعمیر پرینتر"]
        return '<script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=2) + "\n</script>"
    h, k4 = re.subn(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', ld_repl, h, count=1, flags=re.S)
    write(p, h)
    log(f"home: {n} icons={st} chrome={nc} hero={k1} ticker={k2} linkcols={k3} ld={k4}")


# ---------------------------------------------------------------- main service pages
CUT_CAPTION = {"monitor": "نمای فنی مانیتور. هر شماره، بخشی است که جداگانه تست و تعمیر می‌شود؛ با کلیک روی هر بخش، صفحهٔ همان خدمت باز می‌شود.",
               "laptop": "نمای فنی لپ‌تاپ. هر شماره، بخشی است که جداگانه تست و تعمیر می‌شود؛ با کلیک روی هر بخش، صفحهٔ همان خدمت باز می‌شود.",
               "printer": "نمای فنی پرینتر. هر شماره، بخشی است که جداگانه تست و تعمیر می‌شود؛ با کلیک روی هر بخش، صفحهٔ همان خدمت باز می‌شود.",
               "aio": "نمای فنی آل‌این‌وان. هر شماره، بخشی است که روی میز تست جداگانه بررسی و تعمیر می‌شود.",
               "tv": "نمای فنی تلویزیون. هر شماره، بخشی است که جداگانه تست و تعمیر می‌شود؛ با کلیک روی هر بخش، صفحهٔ همان خدمت باز می‌شود."}


def do_service(slug, active):
    p = f"{slug}/index.html"
    h = read(p)
    h = add_fx(h)
    h, n = strip_generic(h)
    h, st = swap_icons(h)
    h, nc = swap_chrome(h, "../", active)
    fig = S.cut("../", slug.replace("-repair", ""), (), CUT_CAPTION[slug.replace("-repair", "")])
    h, k1 = re.subn(r'(<section class="phero">\s*)<div class="wrap">(.*?)\n    </div>(\s*</section>)',
                    lambda m: m.group(1) + '<div class="wrap phero--split">\n      <div>' + m.group(2) + "\n      </div>\n      " + fig + "\n    </div>" + m.group(3),
                    h, count=1, flags=re.S)
    rel_repl = "" if slug == "laptop-repair" else S.related("../").rstrip("\n")
    h, k2 = re.subn(r'\n?  <section class="section">\s*<div class="wrap">\s*<div class="sec-head[^"]*">\s*<h2>خدمات مرتبط</h2>\s*</div>.*?\n  </section>',
                    lambda m: ("\n" + rel_repl) if rel_repl else "", h, count=1, flags=re.S)
    write(p, h)
    log(f"{p}: {n} icons={st} chrome={nc} cutaway={k1} related={k2}")


# ---------------------------------------------------------------- other existing pages
def do_plain(p, base, active, extra=None):
    h = read(p)
    h = add_fx(h)
    h, n = strip_generic(h)
    h, st = swap_icons(h)
    h, nc = swap_chrome(h, base, active)
    info = ""
    if extra:
        h, info = extra(h)
    write(p, h)
    log(f"{p}: {n} icons={st} chrome={nc} {info}")


def extra_services(h):
    cards = f'''
        <article class="svc">
          <div class="svc__icon">{S.icon("pc")}</div>
          <h3>تعمیر کامپیوتر رومیزی</h3>
          <p>سیستم‌های رومیزی خانگی و اداری؛ روشن نمی‌شود، ری‌استارت می‌کند، هنگ می‌کند.</p>
          <ul class="svc__list"><li>منبع تغذیه</li><li>مادربرد</li><li>ارتقا</li><li>سرویس دوره‌ای</li></ul>
          <a class="svc__more" href="../computer-repair/index.html">جزئیات تعمیر کامپیوتر</a>
        </article>
'''
    h, a = re.subn(r'<div class="grid grid--2"', '<div class="grid grid--3"', h, count=1)
    h, b = re.subn(r'(\n      </div>)(\s*<p class="note)', lambda m: cards.rstrip("\n") + m.group(1) + m.group(2), h, count=1)
    h, c = re.subn(r'(\n  <section class="section section--tight">)', lambda m: S.related("../").rstrip("\n") + m.group(1), h, count=1)
    return h, f"services grid={a} cards={b} linkcols={c}"


THUMBS = {"monitor-no-display": "mon_dark", "laptop-overheating": "lap_heat", "printer-paper-jam": "pr_jam", "tv-backlight": "tv_dark"}


def card(base, slug, title, excerpt, cat, mins, kind):
    return f'''
        <article class="post-card">
          <div class="post-card__thumb" aria-hidden="true">
            {S.thumb(kind)}
          </div>
          <div class="post-card__body">
            <div class="post-meta"><span>{A.DATE_FA}</span><span>{cat}</span><span>{S.fa(mins)} دقیقه مطالعه</span></div>
            <h3><a href="{base}blog/{slug}/index.html">{title}</a></h3>
            <p>{excerpt}</p>
          </div>
        </article>
'''


def extra_blog(h):
    for slug, kind in THUMBS.items():
        pat = re.compile(r'(<article class="post-card">\s*<div class="post-card__thumb" aria-hidden="true">\s*)<svg\b.*?</svg>(.*?href="\.\./blog/' + re.escape(slug) + r'/index.html")', re.S)
        h, k = pat.subn(lambda m: m.group(1) + S.thumb(kind) + m.group(2), h, count=1)
        if k != 1:
            log(f"  ! thumb not replaced: {slug}")
    new = "".join(card("../", p["slug"], p["h1"], p["og_desc"], p["cat"], p["mins"], p["thumb"]) for p in A.POSTS)
    h, k = re.subn(r'(\s*)(<article class="post-card">)', lambda m: m.group(1) + new.rstrip("\n") + m.group(1) + m.group(2), h, count=1)
    return h, f"blog newcards={k}"


# ---------------------------------------------------------------- new pages: services
BRING = {"monitor": ["آداپتور در مدل‌های آداپتوردار", "کابل برق در صورت خاص بودن سوکت", "اگر مشکل با یک دستگاه خاص است، آن را هنگام تحویل توضیح دهید"],
         "laptop": ["آداپتور شارژ و کابل آن", "اگر عیب با یک برنامه یا بازی خاص رخ می‌دهد، نامش را یادداشت کنید"],
         "aio": ["آداپتور و کابل برق اصلی دستگاه", "اگر کیبورد یا ماوس بی‌سیم اختصاصی دارد و مشکل از آن است، همراه بیاورید", "اگر عیب با برنامه یا شرایط خاصی رخ می‌دهد، یادداشت کنید"],
         "printer": ["کابل برق در صورت خاص بودن سوکت", "اگر دستگاه چاپ می‌گیرد و ایراد در کیفیت چاپ است (خط، لکه یا کم‌رنگ بودن)، یک نمونهٔ چاپ‌شده همراه بیاورید", "اگر کارتریج یا تانک تازه عوض کرده‌اید، هنگام تحویل بگویید"],
         "tv": ["کابل برق و ریموت دستگاه", "برای مدل‌های بزرگ‌تر از ۵۵ اینچ، پیش از حمل تلفنی هماهنگ کنید"],
         "pc": ["فقط کیس؛ مانیتور و کیبورد لازم نیست", "کابل برق در صورت خاص بودن سوکت", "اگر عیب با یک برنامه خاص رخ می‌دهد، نامش را یادداشت کنید"]}
BRING_TITLE = "همراه دستگاه چه بیاورید؟"


def faq_html(faq):
    out = []
    for i, (q, a) in enumerate(faq):
        out.append(f'        <details{" open" if i == 0 else ""}>\n          <summary>{q}</summary>\n          <div class="faq__a"><p>{a}</p></div>\n        </details>')
    return "\n".join(out)


def checklist(items):
    return '<ul class="checklist">' + "".join(f'<li>{S.icon("check")}<span>{t}</span></li>' for t in items) + "</ul>"


def rows(items):
    return '<ol class="rows">' + "".join(f'<li><b>{b}</b><span>{t}</span></li>' for b, t in items) + "</ol>"


def nsteps(items):
    return '<ol class="nsteps">' + "".join(
        f'<li><b class="n" aria-hidden="true">{S.fa(i)}</b><div><h3>{b}</h3><p>{t}</p></div></li>' for i, (b, t) in enumerate(items, 1)) + "</ol>"


def service_page(P):
    path = P["path"]
    depth = path.count("/")
    base = "../" * depth
    url_path = path.replace("index.html", "")
    name, stype, sdesc = P["service"]
    ld = S.ld(S.ld_service(base, name, stype, sdesc, url_path),
              S.ld_breadcrumb([(t, h) for t, h in P["crumbs"]]), S.ld_faq(P["faq"]))
    crumbs = [(t, h + "index.html" if h else "index.html") for t, h in P["crumbs"]]
    device = P["device"]
    fig = S.cut(base, device, P["on"], CUT_CAPTION.get(device, "نمای فنی دستگاه. هر شماره، بخشی است که جداگانه تست و تعمیر می‌شود."))
    chips = "".join(f'<span class="chip">{c}</span>' for c in P["chips"])
    intro = "".join(f"      <p>{t}</p>\n" for t in P["intro"])
    if P.get("kind") == "brand":
        bname, latin = P["brand"]
        body = f'''
  <section class="section">
    <div class="wrap wrap-narrow prose">
      <h2>{P["intro_title"]}</h2>
{intro}    </div>
  </section>

  <section class="section section--paper2">
    <div class="wrap">
      <div class="sec-head">
        <h2 id="issues">{P["issues_title"]}</h2>
      </div>
      <div class="wrap-narrow">
        {rows(P["issues"])}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="split">
        <div>
          <h2>{P["steps_title"]}</h2>
          <p class="lead">با داشتن شمارهٔ مدل، پیش از مراجعه می‌شود قطعهٔ لازم و بازهٔ هزینه را بررسی کرد.</p>
          {nsteps(P["steps"])}
        </div>
        <div class="card card--ink">
          <h3>{P["charger_title"]}</h3>
          <p>{P["charger"]}</p>
          <p class="note" style="color:rgba(255,255,255,.7)">{S.TEL_FA}</p>
        </div>
      </div>
    </div>
  </section>
'''
    else:
        body = f'''
  <section class="section">
    <div class="wrap wrap-narrow prose">
      <h2>{P["intro_title"]}</h2>
{intro}    </div>
  </section>

  <section class="section section--paper2">
    <div class="wrap">
      <div class="split">
        <div>
          <h2 id="signs">{P["signs_title"]}</h2>
          {checklist(P["signs"])}
        </div>
        <div>
          <h2>{P["causes_title"]}</h2>
          {rows(P["causes"])}
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap wrap-narrow">
      <h2>{P["proc_title"]}</h2>
      {nsteps(P["proc"])}
    </div>
  </section>

  <section class="section section--paper2">
    <div class="wrap">
      <div class="split">
        <div>
          <h2>{P.get("cost_title", "هزینه بر چه اساسی حساب می‌شود؟")}</h2>
          {"".join(f"<p>{t}</p>" for t in P["cost"])}
        </div>
        <div>
          <h3>{BRING_TITLE}</h3>
          {checklist(BRING[device])}
        </div>
      </div>
    </div>
  </section>
'''
    h2, p2 = P["cta"]
    html = (S.head(base, P["title"], P["desc"], P["kw"], canonical=DOMAIN + "/" + url_path, og_type="website",
                   og_title=P["title"], og_desc=P["og_desc"], ld=ld, preload_bold=True) +
            S.header(base, P["active"]) + '\n<main id="main">\n' + S.crumbs(base, crumbs) + f'''
  <section class="phero">
    <div class="wrap phero--split">
      <div>
        <h1>{P["h1"]}</h1>
        <p class="lead">{P["lead"]}</p>
        <div class="btn-row">
          <a class="btn btn--accent" href="tel:{S.TEL}">{S.icon("phone")}تماس برای عیب‌یابی</a>
          <a class="btn btn--ghost" href="#{"issues" if P.get("kind") == "brand" else "signs"}">دیدن نشانه‌ها</a>
        </div>
        <div class="phero__meta">
          {chips}
        </div>
      </div>
      {fig}
    </div>
  </section>
{body}
  <section class="section">
    <div class="wrap wrap-narrow">
      <h2>پرسش‌های متداول</h2>
      <div class="faq" data-faq-single>
{faq_html(P["faq"])}
      </div>
    </div>
  </section>
''' + ("" if path.startswith("laptop-repair/") else S.related(base).rstrip("\n") + "\n") + S.cta(base, h2, p2) + "\n</main>\n" + S.footer(base) + S.callbar() + "</body>\n</html>\n")
    write(path, html)
    return path


# ---------------------------------------------------------------- new pages: articles
def article_page(P):
    slug = P["slug"]
    path = f"blog/{slug}/index.html"
    base = "../../"
    url_path = f"blog/{slug}/"
    article = {"@type": "BlogPosting", "@id": DOMAIN + "/" + url_path + "#article", "headline": P["h1"],
               "description": P["desc"], "datePublished": A.DATE_ISO, "dateModified": A.DATE_ISO, "inLanguage": "fa-IR",
               "author": {"@type": "Organization", "name": "مانیتور بزرگمهر", "url": DOMAIN + "/"},
               "publisher": {"@type": "Organization", "name": "مانیتور بزرگمهر", "logo": {"@type": "ImageObject", "url": DOMAIN + "/assets/img/logo.svg"}},
               "image": DOMAIN + "/assets/img/og-cover.png", "mainEntityOfPage": DOMAIN + "/" + url_path,
               "articleSection": P["cat"]}
    ld = S.ld(article, S.ld_breadcrumb([("خانه", ""), ("مقالات", "blog/"), (P["h1"], url_path)]))
    extra = (f'<meta property="article:published_time" content="{A.DATE_ISO}">\n'
             f'<meta property="article:modified_time" content="{A.DATE_ISO}">\n')
    toc = "".join(f'          <li><a href="#{i}">{t}</a></li>\n' for i, t in P["toc"])
    blocks = []
    for b in P["body"]:
        if b[0] == "h2":
            blocks.append(f'        <h2 id="{b[1]}">{b[2]}</h2>')
        elif b[0] == "p":
            blocks.append(f"        <p>{b[1]}</p>")
        elif b[0] in ("ul", "ol"):
            blocks.append(f"        <{b[0]}>\n" + "".join(f"          <li>{i}</li>\n" for i in b[1]) + "        </" + b[0] + ">")
        elif b[0] == "callout":
            blocks.append(f'        <div class="callout"><p>{b[1]}</p></div>')
    rel = []
    for q in A.POSTS:
        if q["slug"] != slug:
            rel.append((q["h1"], f"../{q['slug']}/index.html", q["og_desc"]))
    rel = rel[:2] + [("همهٔ مقالات و راهنماها", "../index.html", "راهنماهایی که پیش از تعمیر خودتان می‌توانید بررسی کنید.")]
    cards = "".join(f'''
        <a class="svc" href="{u}">
          <h3>{t}</h3>
          <p>{d}</p>
          <span class="svc__more">خواندن مقاله</span>
        </a>''' for t, u, d in rel)
    html = (S.head(base, P["title"], P["desc"], P["kw"], canonical=DOMAIN + "/" + url_path, og_type="article",
                   og_desc=P["og_desc"], ld=ld, extra_head=extra, preload_bold=True) +
            S.header(base, "blog") + '\n<main id="main">\n' +
            S.crumbs(base, [("خانه", "index.html"), ("مقالات", "blog/index.html"), (P["h1"], f"blog/{slug}/index.html")]) + f'''
  <section class="phero">
    <div class="wrap wrap-narrow">
      <h1>{P["h1"]}</h1>
      <p class="lead">{P["lead"]}</p>
      <div class="post-meta" style="margin-top:18px">
        <span>مانیتور بزرگمهر</span>
        <span>{A.DATE_FA}</span>
        <span>{S.fa(P["mins"])} دقیقه مطالعه</span>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap wrap-narrow">
      <div class="toc" aria-label="فهرست مطالب">
        <b>در این مقاله</b>
        <ol>
{toc}        </ol>
      </div>
      <div class="prose">
{chr(10).join(blocks)}
      </div>

      <div class="card" style="margin-top:32px;display:flex;flex-wrap:wrap;gap:18px;align-items:center;justify-content:space-between">
        <div>
          <h3 style="margin-bottom:.2em">دستگاه را بررسی کنیم؟</h3>
          <p style="margin:0">{S.ADDR_HOURS_HTML}</p>
        </div>
        <a class="btn btn--accent" href="tel:{S.TEL}">{S.TEL_FA}</a>
      </div>
    </div>
  </section>

  <section class="section section--paper2">
    <div class="wrap">
      <div class="sec-head">
        <h2>مقاله‌های مرتبط</h2>
      </div>
      <div class="grid grid--3">
{cards}
      </div>
    </div>
  </section>
''' + S.related(base, "خدمات مرکز") + "\n</main>\n" + S.footer(base) + S.callbar() + "</body>\n</html>\n")
    write(path, html)
    return path


# ---------------------------------------------------------------- sitemap
def build_sitemap():
    urls = [("", 1.0, "weekly"), ("services/", 0.9, "monthly"), ("monitor-repair/", 1.0, "weekly"), ("laptop-repair/", 0.9, "weekly"),
            ("all-in-one-repair/", 0.9, "weekly"), ("tv-repair/", 0.9, "weekly"), ("printer-repair/", 0.8, "weekly"),
            ("shop/", 0.8, "weekly"), ("blog/", 0.8, "weekly"), ("about/", 0.6, "yearly"), ("contact/", 0.7, "yearly")]
    seen = {u for u, _, _ in urls}
    for P in C1.PAGES + C2.PAGES:
        u = P["path"].replace("index.html", "")
        if u not in seen:
            urls.append((u, 0.8, "monthly"))
            seen.add(u)
    urls += [("blog/" + s + "/", 0.7, "monthly") for s in ["monitor-no-display", "laptop-overheating", "printer-paper-jam", "tv-backlight"]]
    urls += [("blog/" + P["slug"] + "/", 0.7, "monthly") for P in A.POSTS]
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, pr, cf in urls:
        out.append(f"  <url>\n    <loc>{DOMAIN}/{u}</loc>\n    <lastmod>{A.DATE_ISO}</lastmod>\n    <changefreq>{cf}</changefreq>\n    <priority>{pr:.1f}</priority>\n  </url>")
    out.append("</urlset>\n")
    write("sitemap.xml", "\n".join(out))
    log(f"sitemap: {len(urls)} urls")


# ---------------------------------------------------------------- run
def restore():
    """صفحات اصلی را از نسخهٔ پشتیبان (tools/_orig) برمی‌گرداند تا اسکریپت قابل اجرای دوباره باشد."""
    n = 0
    for src in glob.glob(os.path.join(HERE, "_orig", "**", "*.*"), recursive=True):
        rel = os.path.relpath(src, os.path.join(HERE, "_orig"))
        dst = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        io.open(dst, "w", encoding="utf-8", newline=chr(10)).write(io.open(src, encoding="utf-8").read())
        n += 1
    return n


if __name__ == "__main__":
    log(f"restored {restore()} original files")
    do_home()
    for slug, active in [("monitor-repair", "monitor"), ("laptop-repair", "laptop"), ("printer-repair", "services"), ("tv-repair", "services")]:
        do_service(slug, active)
    do_plain("services/index.html", "../", "services", extra_services)
    do_plain("shop/index.html", "../", "shop")
    do_plain("about/index.html", "../", None)
    do_plain("contact/index.html", "../", "contact")
    do_plain("blog/index.html", "../", "blog", extra_blog)
    for s in ["monitor-no-display", "laptop-overheating", "printer-paper-jam", "tv-backlight"]:
        do_plain(f"blog/{s}/index.html", "../../", "blog")
    # 404: keep minimal chrome, inject dark-theme boot script + theme toggle
    h = read("404.html")
    h = add_fx(h)
    h, n = strip_generic(h)
    write("404.html", h)
    log(f"404.html: {n}")
    for P in C1.PAGES + C2.PAGES:
        service_page(P)
    log(f"generated service pages: {len(C1.PAGES) + len(C2.PAGES)}")
    for P in A.POSTS:
        article_page(P)
    log(f"generated articles: {len(A.POSTS)}")
    build_sitemap()
    print("\n".join(LOG))
