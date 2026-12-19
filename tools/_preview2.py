# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import bmsite as S
p = ['<link rel="stylesheet" href="assets/css/style.css"><body class="wrap" style="padding-block:24px">']
p.append('<div class="grid" style="grid-template-columns:1fr 1fr">' + S.cut("../", "monitor", (2,), "نمای فنی مانیتور") + S.cut("../", "laptop", (1,), "نمای فنی لپ‌تاپ") + '</div>')
open(os.path.join(os.path.dirname(__file__), "..", "_preview.html"), "w", encoding="utf-8").write("".join(p))
