# -*- coding: utf-8 -*-
"""只美化 index.html 的 <style> 块，HTML 结构/文字/链接一律不动。"""
import re, io, shutil, os

P = r'D:\嘉驰蓝海项目\博客发布\index.html'

NEW_CSS = r'''        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
            color: #2c3444;
            line-height: 1.8;
            background:
                radial-gradient(1200px 600px at 15% -5%, rgba(26,115,232,0.06), transparent 60%),
                radial-gradient(1000px 500px at 95% 10%, rgba(79,195,247,0.07), transparent 55%),
                #f6f8fc;
            -webkit-font-smoothing: antialiased;
            -moz-osx-font-smoothing: grayscale;
        }
        .container { max-width: 1100px; margin: 0 auto; padding: 0 24px; }

        /* ===== 导航栏 ===== */
        header {
            background: rgba(255,255,255,0.82);
            backdrop-filter: saturate(180%) blur(20px);
            -webkit-backdrop-filter: saturate(180%) blur(20px);
            position: sticky;
            top: 0;
            z-index: 100;
            box-shadow: 0 4px 30px rgba(20,50,100,0.06);
            border-bottom: 1px solid rgba(26,115,232,0.07);
        }
        header .container {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 13px 24px;
        }
        header h1 {
            font-size: 1.4rem;
            font-weight: 800;
            letter-spacing: -0.4px;
        }
        header h1 span {
            background: linear-gradient(135deg, #29b6f6, #1a73e8 60%, #1558c0);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        header h1 em { color: #2c3444; font-style: normal; font-weight: 800; }
        header nav { display: flex; gap: 4px; }
        header nav a {
            color: #5a6478;
            text-decoration: none;
            padding: 8px 18px;
            border-radius: 22px;
            font-size: 0.92rem;
            font-weight: 600;
            transition: all 0.25s ease;
        }
        header nav a:hover {
            color: #1a73e8;
            background: linear-gradient(135deg, #eaf2ff, #e1edff);
            transform: translateY(-1px);
        }

        /* ===== Hero 区域 ===== */
        .hero {
            position: relative;
            overflow: hidden;
            color: white;
            padding: 100px 0 78px;
            text-align: center;
            background:
                radial-gradient(900px 420px at 50% 115%, rgba(33,150,243,0.45), transparent 62%),
                linear-gradient(150deg, #07111f 0%, #0c2138 26%, #10345c 52%, #12477e 78%, #0d3a6e 100%);
            background-size: 100% 100%, 220% 220%;
            animation: heroFlow 18s ease infinite;
            isolation: isolate;
        }
        @keyframes heroFlow {
            0% { background-position: 0 0, 0% 50%; }
            50% { background-position: 0 0, 100% 50%; }
            100% { background-position: 0 0, 0% 50%; }
        }
        /* 网格线背景 */
        .hero::before {
            content: '';
            position: absolute;
            inset: 0;
            background-image:
                linear-gradient(rgba(120,190,255,0.09) 1px, transparent 1px),
                linear-gradient(90deg, rgba(120,190,255,0.09) 1px, transparent 1px);
            background-size: 46px 46px;
            animation: gridShift 24s linear infinite;
            mask-image: radial-gradient(ellipse 78% 62% at 50% 38%, black 25%, transparent 100%);
            -webkit-mask-image: radial-gradient(ellipse 78% 62% at 50% 38%, black 25%, transparent 100%);
            z-index: 0;
        }
        @keyframes gridShift {
            0% { background-position: 0 0; }
            100% { background-position: 46px 46px; }
        }
        /* 光晕装饰 */
        .hero::after {
            content: '';
            position: absolute;
            top: -12%;
            left: 50%;
            transform: translateX(-50%);
            width: 780px;
            height: 440px;
            background: radial-gradient(ellipse, rgba(33,150,243,0.28) 0%, rgba(79,195,247,0.12) 42%, transparent 70%);
            pointer-events: none;
            z-index: 0;
        }
        /* 浮动光点 */
        .hero-glow-orb {
            position: absolute;
            border-radius: 50%;
            filter: blur(58px);
            opacity: 0.5;
            animation: floatOrb 9s ease-in-out infinite alternate;
            pointer-events: none;
            z-index: 0;
        }
        .hero-glow-orb.orb1 {
            width: 320px; height: 320px;
            background: radial-gradient(circle, rgba(33,150,243,0.55), transparent 70%);
            top: 6%; right: 7%;
            animation-delay: 0s;
        }
        .hero-glow-orb.orb2 {
            width: 230px; height: 230px;
            background: radial-gradient(circle, rgba(79,195,247,0.45), transparent 70%);
            bottom: 10%; left: 10%;
            animation-delay: -4.5s;
        }
        @keyframes floatOrb {
            0% { transform: translate(0, 0) scale(1); }
            100% { transform: translate(24px, -24px) scale(1.14); }
        }

        .hero .container {
            position: relative;
            z-index: 2;
            animation: heroIn 0.95s cubic-bezier(.2,.8,.2,1) both;
        }
        @keyframes heroIn {
            from { opacity: 0; transform: translateY(26px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .hero-badge {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(255,255,255,0.1);
            border: 1px solid rgba(160,210,255,0.28);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            padding: 7px 20px;
            border-radius: 20px;
            font-size: 0.83rem;
            color: rgba(255,255,255,0.9);
            margin-bottom: 24px;
            letter-spacing: 0.5px;
            box-shadow: 0 4px 18px rgba(0,0,0,0.15);
        }
        .hero-badge::before {
            content: '';
            width: 7px; height: 7px;
            border-radius: 50%;
            background: #69f0c0;
            box-shadow: 0 0 10px #69f0c0;
            animation: pulse 2s ease-in-out infinite;
        }
        @keyframes pulse { 0%,100% { opacity: 1; transform: scale(1); } 50% { opacity: .45; transform: scale(.7); } }
        .hero h2 {
            font-size: 3rem;
            font-weight: 800;
            margin-bottom: 18px;
            letter-spacing: -0.8px;
            line-height: 1.2;
            text-shadow: 0 4px 30px rgba(0,0,0,0.25);
        }
        .hero h2 em { font-style: normal; background: linear-gradient(135deg, #7ee8ff, #b3e5fc 55%, #4fc3f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .hero p {
            font-size: 1.15rem;
            opacity: 0.82;
            max-width: 540px;
            margin: 0 auto 38px;
            line-height: 1.75;
            text-shadow: 0 2px 12px rgba(0,0,0,0.2);
        }

        /* 统计数字 - 玻璃态卡片 */
        .hero-stats {
            display: flex;
            justify-content: center;
            gap: 18px;
            flex-wrap: wrap;
        }
        .stat-card {
            position: relative;
            background: rgba(255,255,255,0.09);
            border: 1px solid rgba(180,220,255,0.22);
            backdrop-filter: blur(18px);
            -webkit-backdrop-filter: blur(18px);
            box-shadow: 0 8px 30px rgba(0,0,0,0.22), inset 0 1px 0 rgba(255,255,255,0.12);
            border-radius: 18px;
            padding: 20px 32px;
            min-width: 128px;
            transition: all 0.35s cubic-bezier(.2,.8,.2,1);
            overflow: hidden;
        }
        .stat-card::after {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0; height: 2px;
            background: linear-gradient(90deg, transparent, rgba(160,220,255,0.85), transparent);
            opacity: 0.55;
        }
        .stat-card:hover {
            background: rgba(255,255,255,0.17);
            transform: translateY(-6px) scale(1.04);
            border-color: rgba(130,205,255,0.6);
            box-shadow: 0 14px 42px rgba(60,170,255,0.3), inset 0 1px 0 rgba(255,255,255,0.2);
        }
        .stat-number {
            font-size: 2.2rem;
            font-weight: 800;
            display: block;
            line-height: 1.15;
            letter-spacing: -1px;
            background: linear-gradient(135deg, #ffffff, #a8e2ff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .stat-label {
            font-size: 0.84rem;
            opacity: 0.74;
            margin-top: 3px;
            letter-spacing: 0.5px;
        }

        /* ===== 分类标签区 ===== */
        .categories {
            background: #fff;
            padding: 34px 0 30px;
            margin-top: -30px;
            position: relative;
            z-index: 3;
            border-radius: 24px 24px 0 0;
            box-shadow: 0 -6px 30px rgba(20,60,120,0.08);
        }
        .category-header {
            display: flex;
            align-items: center;
            gap: 10px;
            margin-bottom: 22px;
        }
        .category-header::before {
            content: '';
            width: 5px;
            height: 24px;
            background: linear-gradient(180deg, #29b6f6, #1a73e8);
            border-radius: 3px;
            box-shadow: 0 2px 8px rgba(26,115,232,0.35);
        }
        .section-title {
            font-size: 1.4rem;
            color: #1b2434;
            font-weight: 800;
            letter-spacing: 0.3px;
        }
        .categories .container { display: block; }
        .tag-cloud {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
        }
        .category-tag {
            display: inline-flex;
            align-items: center;
            gap: 7px;
            padding: 9px 20px;
            background: linear-gradient(135deg, #f6f9ff, #eef4fc);
            color: #46536a;
            text-decoration: none;
            border-radius: 24px;
            font-size: 0.9rem;
            font-weight: 600;
            transition: all 0.3s cubic-bezier(.25,.8,.25,1);
            border: 1px solid #e6eefb;
        }
        .category-tag:hover {
            background: linear-gradient(135deg, #1a73e8, #1565c0);
            color: #fff;
            transform: translateY(-3px);
            box-shadow: 0 8px 22px rgba(26,115,232,0.32);
            border-color: transparent;
        }

        /* ===== 文章区域 ===== */
        .articles-section {
            background: #fff;
            padding: 40px 0 60px;
        }
        .section-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 26px;
        }
        .view-all {
            color: #1a73e8;
            text-decoration: none;
            font-size: 0.95rem;
            font-weight: 700;
            display: flex;
            align-items: center;
            gap: 5px;
            transition: gap 0.2s, color 0.2s;
        }
        .view-all:hover { gap: 10px; color: #0d47a1; }

        .article-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(310px, 1fr));
            gap: 22px;
        }
        /* 首篇文章大卡片 */
        .article-card.featured {
            grid-column: 1 / -1;
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 0;
            background: linear-gradient(120deg, #f6faff 0%, #eaf2ff 100%);
            border: 1px solid #d3e4fb;
            border-radius: 18px;
            overflow: hidden;
            box-shadow: 0 8px 30px rgba(26,115,232,0.08);
            transition: all 0.35s ease;
        }
        .article-card.featured:hover {
            transform: translateY(-4px);
            box-shadow: 0 16px 44px rgba(26,115,232,0.18);
            border-color: #b9d5f8;
        }
        .article-card.featured .featured-left {
            padding: 32px 34px;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }
        .article-card.featured .featured-right {
            background:
                radial-gradient(circle at 70% 30%, rgba(255,255,255,0.22), transparent 55%),
                linear-gradient(135deg, #2196f3 0%, #1565c0 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 30px;
            position: relative;
            overflow: hidden;
        }
        .article-card.featured .featured-right::before {
            content: '';
            position: absolute;
            inset: 0;
            background-image:
                linear-gradient(rgba(255,255,255,0.07) 1px, transparent 1px),
                linear-gradient(90deg, rgba(255,255,255,0.07) 1px, transparent 1px);
            background-size: 28px 28px;
            animation: gridRotate 34s linear infinite;
            transform-origin: center;
        }
        @keyframes gridRotate {
            0% { transform: rotate(0deg) scale(1.4); }
            100% { transform: rotate(360deg) scale(1.4); }
        }
        .article-card.featured .featured-icon {
            font-size: 4.4rem;
            position: relative;
            z-index: 1;
            opacity: 0.96;
            filter: drop-shadow(0 8px 18px rgba(0,0,0,0.25));
            animation: iconFloat 5s ease-in-out infinite;
        }
        @keyframes iconFloat { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-10px); } }
        .article-card.featured .card-tag {
            background: linear-gradient(135deg, #1a73e8, #1565c0);
            color: white;
            padding: 5px 14px;
            font-size: 0.78rem;
            box-shadow: 0 3px 10px rgba(26,115,232,0.3);
        }
        .article-card.featured h3 {
            font-size: 1.42rem;
            margin-top: 14px;
            margin-bottom: 10px;
            line-height: 1.45;
            color: #14233c;
        }
        .article-card.featured .card-meta { font-size: 0.88rem; }
        .article-card.featured .featured-desc {
            color: #5b6980;
            font-size: 0.95rem;
            margin-top: 10px;
            line-height: 1.7;
        }

        /* 普通文章卡片 */
        .article-card {
            background: #fff;
            border-radius: 16px;
            padding: 24px;
            border: 1px solid #ecf0f6;
            transition: all 0.32s cubic-bezier(.25,.8,.25,1);
            cursor: pointer;
            text-decoration: none;
            color: inherit;
            display: block;
            position: relative;
            overflow: hidden;
            box-shadow: 0 2px 12px rgba(20,50,100,0.04);
        }
        .article-card::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 3px;
            background: linear-gradient(90deg, #29b6f6, #1a73e8, #7ee8ff);
            opacity: 0;
            transition: opacity 0.3s;
        }
        .article-card:hover {
            transform: translateY(-6px);
            box-shadow: 0 16px 38px rgba(26,115,232,0.14);
            border-color: #c9def8;
        }
        .article-card:hover::before { opacity: 1; }
        .article-card .card-tag {
            display: inline-block;
            background: linear-gradient(135deg, #eaf2ff, #e1edff);
            color: #1a73e8;
            padding: 4px 12px;
            border-radius: 11px;
            font-size: 0.76rem;
            margin-bottom: 12px;
            font-weight: 700;
            letter-spacing: 0.2px;
        }
        .article-card h3 {
            font-size: 1.08rem;
            color: #1b2434;
            margin-bottom: 11px;
            line-height: 1.5;
            font-weight: 700;
        }
        .article-card .card-meta {
            color: #98a2b3;
            font-size: 0.84rem;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .article-card .card-meta .dot {
            width: 4px;
            height: 4px;
            background: #cfd6e0;
            border-radius: 50%;
        }

        /* ===== 特色区域 ===== */
        .features {
            background: linear-gradient(180deg, #f2f6fc 0%, #e9eff8 100%);
            padding: 60px 0;
            border-top: 1px solid #e6edf7;
        }
        .features-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 24px;
        }
        .feature-item {
            background: #fff;
            text-align: center;
            padding: 36px 24px;
            border-radius: 18px;
            border: 1px solid #e9eef5;
            transition: all 0.32s cubic-bezier(.2,.8,.2,1);
            box-shadow: 0 3px 14px rgba(20,50,100,0.04);
        }
        .feature-item:hover {
            transform: translateY(-6px);
            box-shadow: 0 16px 40px rgba(26,115,232,0.13);
            border-color: #c9def8;
        }
        .feature-icon {
            width: 66px; height: 66px;
            margin: 0 auto 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 2.1rem;
            border-radius: 18px;
            background: linear-gradient(135deg, #eaf2ff, #dceaff);
            box-shadow: inset 0 1px 0 rgba(255,255,255,0.8), 0 4px 12px rgba(26,115,232,0.1);
            transition: all 0.32s ease;
        }
        .feature-item:hover .feature-icon {
            transform: scale(1.08) rotate(-4deg);
            background: linear-gradient(135deg, #1a73e8, #1565c0);
        }
        .feature-item h3 {
            font-size: 1.12rem;
            color: #1b2434;
            margin-bottom: 9px;
            font-weight: 800;
        }
        .feature-item p {
            color: #7c879a;
            font-size: 0.92rem;
            line-height: 1.65;
        }

        /* ===== 页脚 ===== */
        footer {
            text-align: center;
            padding: 30px;
            color: #9aa4b5;
            font-size: 0.85rem;
            background: #fff;
            border-top: 1px solid #eef1f6;
        }

        /* ===== 响应式 ===== */
        @media (max-width: 768px) {
            .hero { padding: 66px 0 54px; }
            .hero h2 { font-size: 2.1rem; }
            .hero-stats { gap: 12px; }
            .stat-card { padding: 15px 20px; min-width: 104px; }
            .stat-number { font-size: 1.7rem; }
            .article-card.featured { grid-template-columns: 1fr; }
            .article-card.featured .featured-right { padding: 26px; min-height: 150px; }
            .article-card.featured .featured-icon { font-size: 3.2rem; }
            .article-grid { grid-template-columns: 1fr; }
            .features-grid { grid-template-columns: 1fr; }
            header nav { gap: 2px; }
            header nav a { padding: 6px 10px; font-size: 0.84rem; }
        }'''

with io.open(P, 'r', encoding='utf-8') as f:
    html = f.read()

new_html, n = re.subn(
    r'(<style>).*?(</style>)',
    lambda m: m.group(1) + '\n' + NEW_CSS + '\n        ' + m.group(2),
    html,
    count=1,
    flags=re.S,
)
assert n == 1, 'style block not found (n=%d)' % n

with io.open(P, 'w', encoding='utf-8') as f:
    f.write(new_html)

print('OK: style replaced. size %d -> %d' % (len(html), len(new_html)))
