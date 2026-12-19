# -*- coding: utf-8 -*-
"""Dev only: renders every icon, cutaway state and thumbnail for visual review."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import bmsite as S
parts = ['<link rel="stylesheet" href="assets/css/style.css"><body class="wrap" style="padding-block:30px">']
parts.append('<h2>Icons</h2><div style="display:flex;flex-wrap:wrap;gap:22px">')
for k, v in S.ICONS.items():
    parts.append(f'<div style="text-align:center;color:var(--brand)"><div style="width:48px;height:48px;margin:auto">{v}</div><small style="color:var(--muted);direction:ltr">{k}</small></div>')
parts.append('</div><h2>Cutaways</h2>')
for d in S.CUTS:
    parts.append(f'<div class="grid" style="grid-template-columns:repeat(3,1fr)"><figure class="cut">{S.CUTS[d]()}</figure><figure class="cut">{S.CUTS[d]((1,))}</figure><figure class="cut">{S.CUTS[d]((3,))}</figure></div>')
parts.append('<h2>Thumbs</h2><div class="grid" style="grid-template-columns:repeat(3,1fr);--icon-bg:#0C312C">')
for k in ["mon_dark", "mon_line", "mon_timer", "lap_heat", "lap_charger", "pr_jam", "pr_head", "tv_dark", "generic"]:
    parts.append(f'<div class="post-card__thumb">{S.thumb(k)}</div>')
parts.append('</div><h2>Cut with legend</h2>' + S.cut("../", "laptop", (1,), "نمای فنی لپ‌تاپ") + S.cut("../", "monitor", (2,), "نمای فنی مانیتور"))
open(os.path.join(os.path.dirname(__file__), "..", "_preview.html"), "w", encoding="utf-8").write("".join(parts))
print("ok")
