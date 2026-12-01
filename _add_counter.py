# -*- coding: utf-8 -*-
"""批量给博客所有 HTML 页面加"不蒜子"浏览量计数器（幂等，可重复运行）
- head 的 </style> 前插入计数器样式
- footer 前插入计数条（总访问量 / 访客数 / 本文阅读）
- </body> 前插入不蒜子脚本
"""
import os, re, io

ROOT = os.path.dirname(os.path.abspath(__file__))
POSTS = os.path.join(ROOT, "posts")

SCRIPT = '<script async src="//busuanzi.ibruce.info/busuanzi/2.3/busuanzi.pure.mini.js"></script>'

CSS = """        /* ===== 浏览量计数器 ===== */
        .visit-counter { text-align: center; color: #999; font-size: 0.82rem; margin-top: 10px; line-height: 1.9; }
        .visit-counter span { color: #1a73e8; font-weight: 600; }
        .visit-counter .sep { color: #ccc; margin: 0 8px; font-weight: normal; }
"""

BAR = """    <div class="visit-counter">
        👀 总访问 <span id="busuanzi_value_site_pv">—</span> 次<span class="sep">|</span>👤 访客 <span id="busuanzi_value_site_uv">—</span> 人<span class="sep">|</span>📄 本文阅读 <span id="busuanzi_value_page_pv">—</span> 次
    </div>
"""

def process(path):
    with io.open(path, "r", encoding="utf-8") as f:
        s = f.read()
    if 'busuanzi_value_site_pv' in s:  # 幂等：已加过就跳过
        return False, "skip"
    orig = s

    # 1) 样式：插到最后一个 </style> 前
    idx = s.rfind("</style>")
    if idx == -1:
        return False, "no-style"
    s = s[:idx] + CSS + s[idx:]

    # 2) 计数条：插到 footer 开始标签之后（让计数条显示在页脚里、版权上方）
    m = re.search(r'(<footer[^>]*>)', s)
    if m:
        pos = m.end()
        s = s[:pos] + "\n" + BAR + s[pos:]
    else:
        # 无 footer 的页面，插到 </body> 前
        idx = s.rfind("</body>")
        s = s[:idx] + BAR + s[idx:]

    # 3) 脚本：插到 </body> 前
    idx = s.rfind("</body>")
    if idx == -1:
        return False, "no-body"
    s = s[:idx] + "    " + SCRIPT + "\n" + s[idx:]

    if s == orig:
        return False, "nochange"
    with io.open(path, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    return True, "ok"

# 根目录 HTML + posts 下所有 HTML
targets = []
for name in os.listdir(ROOT):
    if name.lower().endswith(".html"):
        targets.append(os.path.join(ROOT, name))
for name in os.listdir(POSTS):
    if name.lower().endswith(".html"):
        targets.append(os.path.join(POSTS, name))

added = skipped = failed = 0
for p in targets:
    ok, why = process(p)
    if ok:
        added += 1
    elif why == "skip":
        skipped += 1
    else:
        failed += 1
        print("FAIL", why, p)

print(f"总计 {len(targets)} 个HTML：新增 {added}，已存在跳过 {skipped}，失败 {failed}")
