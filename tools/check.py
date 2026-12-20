# -*- coding: utf-8 -*-
"""
check.py — اعتبارسنجی کامل سایت.  اجرا:  python tools/check.py
بررسی می‌کند: لینک‌های داخلی، فایل‌های ارجاع‌شده، یکتا بودن h1، متای هر صفحه، سلامت JSON-LD،
وجود همهٔ صفحه‌ها در sitemap و نبودن الگوهای قدیمی. خروجی: فهرست خطاها؛ کد خروج ۱ اگر خطا باشد.
"""
import io, os, re, sys, json, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DOMAIN = "https://bozorgmehrmonitor.ir"
errors, warns = [], []


def err(msg): errors.append(msg)
def warn(msg): warns.append(msg)


def read(p): return io.open(p, encoding="utf-8").read()

pages = sorted(p.replace("\\", "/") for p in glob.glob("**/*.html", recursive=True) if not p.startswith("tools") and not os.path.basename(p).startswith("_"))
sm = read("sitemap.xml")
sm_urls = set(re.findall(r"<loc>([^<]+)</loc>", sm))

for p in pages:
    s = read(p)
    d = os.path.dirname(p)
    tag = p

    # --- one h1, title, description, canonical, viewport, lang/dir
    h1_n = len(re.findall(r"<h1[\s>]", s))
    if h1_n != 1:
        err(f"{tag}: h1 count = {h1_n}")
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    if not t or not t.group(1).strip(): err(f"{tag}: missing <title>")
    elif len(t.group(1).strip()) > 75: warn(f"{tag}: title is {len(t.group(1).strip())} chars")
    dsc = re.search(r'<meta name="description" content="([^"]*)"', s)
    if p == "404.html":
        if "noindex" not in s: err(f"{tag}: 404 page should be noindex")
    elif not dsc or not dsc.group(1).strip(): err(f"{tag}: missing meta description")
    elif not 50 <= len(dsc.group(1)) <= 175: warn(f"{tag}: description length {len(dsc.group(1))}")
    if '<html lang="fa" dir="rtl">' not in s: err(f"{tag}: html lang/dir")
    if 'name="viewport"' not in s: err(f"{tag}: viewport")
    if p == "404.html": 
        continue
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    if not canon: err(f"{tag}: missing canonical")
    else:
        c = canon.group(1)
        if c not in sm_urls: err(f"{tag}: canonical {c} not in sitemap")
        want = DOMAIN + "/" + p.replace("index.html", "")
        if c != want: err(f"{tag}: canonical {c} != {want}")

    # --- internal links resolve
    for href in re.findall(r'href="([^"#]+)"', s):
        if re.match(r"^(https?:|tel:|mailto:|javascript:)", href) or href.endswith(".xml") and href.startswith("http"):
            continue
        if href.startswith("http"):
            if href.startswith(DOMAIN):
                rel = href[len(DOMAIN):].lstrip("/")
                if rel and not (os.path.exists(rel) or os.path.exists(os.path.join(rel, "index.html"))):
                    err(f"{tag}: absolute link to missing {href}")
            continue
        target = os.path.normpath(os.path.join(d, href.split("#")[0].split("?")[0]))
        if not os.path.exists(target):
            err(f"{tag}: broken link {href}")
    for src in re.findall(r'(?:src|href)="([^"#]+?\.(?:css|js|svg|png|woff2|webmanifest)(?:\?[^"#]*)?)"', s):
        if src.startswith("http"): continue
        if not os.path.exists(os.path.normpath(os.path.join(d, src.split("?")[0]))):
            err(f"{tag}: missing asset {src}")

    # --- JSON-LD
    blocks = re.findall(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', s, re.S)
    if not blocks: err(f"{tag}: no JSON-LD")
    for b in blocks:
        try:
            data = json.loads(b)
            graph = data.get("@graph", [data])
            types = [n.get("@type") for n in graph]
            if "LocalBusiness" in types or "ElectronicsStore" in types or p == "index.html":
                pass
            # every service/article page should have a breadcrumb
            if p not in ("index.html",) and "BreadcrumbList" not in types:
                err(f"{tag}: no BreadcrumbList")
            faq_visible = len(re.findall(r"<summary>", s))
            faq_ld = sum(len(n.get("mainEntity", [])) for n in graph if n.get("@type") == "FAQPage")
            if faq_visible and faq_visible != faq_ld:
                err(f"{tag}: {faq_visible} visible FAQ items but {faq_ld} in JSON-LD")
        except Exception as e:
            err(f"{tag}: JSON-LD parse error: {e}")

    # --- leftovers from the old design
    for pat, label in [(r'class="eyebrow', "eyebrow"), (r'class="[^"]*reveal', "reveal"), (r"M5 12h14", "old minus icon"),
                       (r'class="ticker', "ticker"), (r'class="hl"', "headline highlight"), (r"YOUR-TELEGRAM-ID", "placeholder id")]:
        if re.search(pat, s): err(f"{tag}: leftover {label}")

# --- sitemap ↔ pages
page_urls = {DOMAIN + "/" + p.replace("index.html", "") for p in pages if p != "404.html"}
for u in sorted(page_urls - sm_urls): err(f"sitemap missing {u}")
for u in sorted(sm_urls - page_urls): err(f"sitemap has unknown {u}")
# --- robots
rb = read("robots.txt")
if DOMAIN + "/sitemap.xml" not in rb: err("robots.txt sitemap URL mismatch")

print(f"checked {len(pages)} pages, {len(sm_urls)} sitemap urls")
for w in warns: print("WARN ", w)
for e in errors: print("ERROR", e)
print("OK" if not errors else f"{len(errors)} error(s)")
sys.exit(1 if errors else 0)
