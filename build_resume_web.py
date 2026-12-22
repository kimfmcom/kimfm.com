# -*- coding: utf-8 -*-
"""由简历 HTML 生成 kimfm.com/resume.html，保证网页与 PDF 视觉一致（两张 A4 分页），
并额外加入顶部品牌导航与分页页码（打印时隐藏）。"""
import os
import re

ROOT = "C:/Users/92704/WorkBuddy/2026-12-20-09-40-03"
SRC = os.path.join(ROOT, "resumes", "金星KIM-景区管理酒店管理简历.html")
PDF_NAME = "金星KIM-景区管理酒店管理简历.pdf"
OUT = os.path.join(ROOT, "kimfm.com", "resume.html")

html = open(SRC, encoding="utf-8").read()

# 1) 内嵌证件照 -> 站点资源
html, n = re.subn(
    r'<img class="photo" src="data:image/jpeg;base64,[^"]+" alt="证件照">',
    '<img class="photo" src="assets/portrait.jpg" alt="证件照">',
    html,
)
assert n == 1, "portrait replacement failed"

# 2) 元信息
html = html.replace(
    "<title>金星 - 景区管理 + 酒店管理简历</title>",
    '<title>金星 — 景区管理 + 酒店管理简历 | KiMFm.com</title>\n'
    '<meta name="description" content="金星（Kim）的个人简历：14年+景区与酒店运营管理经验，擅长体系化、标准化、数字化、智能化运营，带领跨职能团队。">\n'
    '<link rel="canonical" href="https://kimfm.com/resume">\n'
    '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 32 32\'%3E%3Crect width=\'32\' height=\'32\' rx=\'8\' fill=\'%23152642\'/%3E%3Cpath d=\'M10 8v16M22 8v16M10 16h12\' stroke=\'%23f3ece3\' stroke-width=\'2.5\' fill=\'none\'/%3E%3C/svg%3E">',
)

# 3) 网页专属样式（打印时全部隐藏，保持与 PDF 一致）
WEB_CSS = r'''
  /* ---- 网页专属：分页展示 / 顶部导航 / 项目实景照片 ---- */
  .web-bar{
    position:sticky; top:0; z-index:20; height:52px;
    display:flex; align-items:center; justify-content:space-between; gap:16px;
    padding:0 20px; background:rgba(21,38,66,.96); color:#fff;
    box-shadow:0 2px 10px rgba(21,38,66,.18);
  }
  .web-bar .brand{display:inline-flex; align-items:center; gap:9px; color:#fff; text-decoration:none; font-weight:700; font-size:14px; letter-spacing:.3px;}
  .web-bar .avatar{display:inline-flex; align-items:center; justify-content:center; width:26px; height:26px; border-radius:6px; background:#f3ece3; color:#152642; font-weight:800; font-size:13px;}
  .web-bar-actions{display:flex; align-items:center; gap:14px; font-size:12px;}
  .web-bar-note{color:#c6d0e0; opacity:.9;}
  .web-bar .dl{color:#152642; background:#f3ece3; padding:6px 12px; border-radius:3px; text-decoration:none; font-weight:700; white-space:nowrap;}
  .web-bar .dl:hover{background:#fff;}
  .page{position:relative; margin:20px auto 0;}
  .page + .page{margin-top:22px;}
  .sheet-no{position:absolute; right:15mm; bottom:7mm; font-size:9px; color:#98a1ae; letter-spacing:.5px;}
  @media (max-width:820px){
    .page{width:auto; min-height:auto; margin:0 0 18px; padding:22px 16px; box-shadow:none;}
    .page + .page{margin-top:18px;}
    .cap-grid{grid-template-columns:repeat(2,1fr);}
    .web-bar-note{display:none;}
    .sheet-no{right:16px; bottom:10px;}
  }
  @media (max-width:520px){
    .cap-grid{grid-template-columns:1fr 1fr;}
  }
  @media print{
    .web-bar, .sheet-no{display:none !important;}
    .page{margin:0 !important;}
    .sheet-1{break-after:page; page-break-after:always;}
  }
'''
html = html.replace("</style>", WEB_CSS + "</style>", 1)

# 4) 顶部品牌栏（保留 KiMFm.com 返回首页）
WEB_BAR = r'''
<div class="web-bar">
  <a class="brand" href="https://kimfm.com/" aria-label="KiMFm.com — 返回首页">
    <span class="avatar" aria-hidden="true">K</span><span>KiMFm.com</span>
  </a>
  <div class="web-bar-actions">
    <span class="web-bar-note">景区管理 + 酒店管理</span>
    <a class="dl" href="{PDF_NAME}" download="{PDF_NAME}">下载 PDF</a>
  </div>
</div>
'''.replace("{PDF_NAME}", PDF_NAME)

# 5) 按 PDF 分页标记拆成两张 A4 纸
page_open = html.index('<div class="page">')
start = page_open + len('<div class="page">')
end = html.rindex('</div>\n</body>')
content = html[start:end]
marker = '<div class="pb" aria-hidden="true"></div>'
assert marker in content, "page break marker not found"
page1, page2 = content.split(marker, 1)

html = (
    html[:page_open]
    + WEB_BAR
    + '\n<div class="page sheet-1">\n' + page1 + '\n<span class="sheet-no">1 / 2</span>\n</div>'
    + '\n<div class="page sheet-2">\n' + page2 + '\n<span class="sheet-no">2 / 2</span>\n</div>'
    + '\n</body>\n</html>\n'
)

open(OUT, "w", encoding="utf-8").write(html)
print("Web resume written:", OUT, len(html))
