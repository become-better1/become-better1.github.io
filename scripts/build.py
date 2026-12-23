"""Build a portable static blog from local Markdown and JSON metadata."""
from pathlib import Path
import json, html, re
from datetime import datetime
from xml.sax.saxutils import escape
import markdown

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://become-better1.github.io'
posts = []
for meta in sorted((ROOT / 'content/posts').glob('*.json')):
    p = json.loads(meta.read_text())
    p['slug'] = meta.stem
    p['body'] = meta.with_suffix('.md').read_text()
    posts.append(p)
posts.sort(key=lambda p: p['date'], reverse=True)
esc = html.escape

def layout(title, content, active='home', desc='Hao的技术笔记，记录大数据基础设施、源码阅读与故障恢复实践。', path='/'):
    links = [('home','/','首页'),('archive','/archive/','文章归档'),('projects','/projects/','项目'),('about','/about/','关于')]
    nav = ''.join(f'<a href="{u}" {"aria-current=\"page\"" if k==active else ""}>{t}</a>' for k,u,t in links)
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} · Hao的技术笔记</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{BASE}{path}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="{'article' if path.startswith('/posts/') else 'website'}"><meta property="og:url" content="{BASE}{path}"><meta name="theme-color" content="#f7f6f2"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/style.css"><link rel="alternate" type="application/rss+xml" title="Hao的技术笔记" href="/feed.xml"></head><body><a class="skip" href="#main">跳到正文</a><header class="header"><a class="brand" href="/"><span class="monogram">H.</span><span>Hao的技术笔记</span></a><nav aria-label="主导航">{nav}</nav></header><main id="main">{content}</main><footer><span>© {datetime.now().year} Hao的技术笔记 · 把问题追到源码里</span><span><a href="https://github.com/become-better1">GitHub ↗</a><a href="https://blog.csdn.net/xiaoshazheng">CSDN ↗</a><a href="/feed.xml">RSS</a></span></footer><script src="/assets/main.js" defer></script></body></html>'''

def write(path, text):
    dest = ROOT / path
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(text)

def card(p):
    tags=''.join(f'<span>{esc(t)}</span>' for t in p['tags'])
    return f'''<article class="post-card" data-search="{esc(p['title']+' '+p['summary']+' '+' '.join(p['tags']))}"><div class="post-meta"><time datetime="{p['date']}">{p['date']}</time><span>{esc(p['category'])}</span></div><h3><a href="/posts/{p['slug']}/">{esc(p['title'])}<span class="arrow" aria-hidden="true">↗</span></a></h3><p>{esc(p['summary'])}</p><div class="tags">{tags}</div></article>'''

cards=''.join(card(p) for p in posts)
by_slug = {p['slug']: p for p in posts}
featured = by_slug['yarn-retry-state-store']
categories = {}
for post in posts:
    categories.setdefault(post['category'], []).append(post)

def category_panel(name, entries):
    links = ''.join(
        f'<li><a href="/posts/{p["slug"]}/">{esc(p["title"])}<span aria-hidden="true">↗</span></a></li>'
        for p in entries
    )
    return f'''<section class="topic-panel"><div class="topic-number">{len(entries)} 篇</div>
    <h3>{esc(name)}</h3><ul>{links}</ul></section>'''

panels = ''.join(category_panel(name, entries) for name, entries in categories.items())
latest = ''.join(card(p) for p in posts[:5])
home = f'''
<section class="hero home-intro">
  <h1>把问题追到<span>源码里。</span></h1>
  <p class="hero-desc">我是 Hao，关注 Hadoop、YARN、HDFS 与 Ceph，也关注 AI 如何改变软件开发。<br>从源码调用链到故障现场，我记录问题、设计取舍与验证过程，也思考 AI 时代程序员的角色与价值。</p>
</section>
<section id="articles" class="section latest">
  <div class="section-heading">
    <div><div class="eyebrow">LATEST POSTS</div><h2>最新文章</h2></div>
    <a class="text-link" href="/archive/">全部 {len(posts)} 篇文章 ↗</a>
  </div>
  {latest}
</section>
<section class="section"><div class="section-heading"><div><div class="eyebrow">EDITOR'S PICK</div><h2>精选文章</h2></div><a class="text-link" href="/archive/">全部 {len(posts)} 篇文章 ↗</a></div><article class="featured-post"><div><div class="post-meta"><span>YARN · 源码改造</span><span>2026-12-04</span></div><h3><a href="/posts/{featured['slug']}/">{esc(featured['title'])}</a></h3><p>{esc(featured['summary'])}</p><a class="text-link" href="/posts/{featured['slug']}/">阅读设计与实现 ↗</a></div><aside><span class="eyebrow">这篇关注什么</span><ul><li>App / Attempt 两层状态机</li><li>失败保存操作的人工重试</li><li>异步回调与原终止语义</li></ul><p>本地补丁 · 故障注入验证<br>真实 ZooKeeper 集群验证待完成</p></aside></article></section>
<section class="section topics-section">
  <div class="section-heading"><div><div class="eyebrow">CATEGORIES</div><h2>分类阅读</h2></div></div>
  <div class="topic-grid">{panels}</div>
</section>
<a class="button" href="/archive/">查看全部文章 ↗</a>
'''
write('index.html', layout('首页', home, desc='Hao 的 Hadoop、YARN、HDFS 与 Ceph 源码阅读、故障排查记录，以及对 AI 与软件工程的思考。'))
write('archive/index.html',layout('文章归档',f'''<section class="page-intro"><div class="eyebrow">ARCHIVE</div><h1>文章归档<span class="count">{len(posts):02d}</span></h1><p>围绕具体问题展开，留下可追溯的分析过程。</p></section><section class="section"><label class="search-label" for="search">按标题、关键词或标签查找</label><input id="search" class="search" type="search" placeholder="搜索文章，例如 YARN、状态机…" autocomplete="off"><p id="search-status" class="search-status" role="status">共 {len(posts)} 篇文章</p>{cards}<p id="empty" hidden>没有找到匹配文章，换个关键词试试。</p></section>''','archive',path='/archive/'))
write('projects/index.html',layout('项目实践','''<section class="page-intro"><div class="eyebrow">SELECTED WORK</div><h1>从理解，到实现。</h1><p>记录具体改动、设计选择和验证范围。</p></section><section class="section"><article class="project"><div class="post-meta"><span>01 / HADOOP YARN</span><span>本地补丁 · 故障注入验证</span></div><h2>终态持久化失败恢复</h2><p>为非 HA ResourceManager 增加人工恢复命令，记录失败的终态保存操作，在原 StateStore 队列中重试，成功后复用原状态机回调，保留正常完成、失败与 Kill 的语义。</p><dl><div><dt>实现范围</dt><dd>CLI / RPC / 权限校验 / StateStore / 状态机</dd></div><div><dt>验证边界</dt><dd>内存 StateStore 故障注入；真实 ZooKeeper 集群验证尚未完成</dd></div><div><dt>代码状态</dt><dd>本地补丁，尚未提交上游；公开补丁链接待补充</dd></div></dl><a class="text-link" href="/posts/yarn-retry-state-store/">阅读设计与实现 ↗</a></article><article class="project"><div class="post-meta"><span>02 / WEB EXPERIMENT</span><span>交互作品</span></div><h2>FlowerGame</h2><p>保留在站点中的交互小作品。</p><a class="text-link" href="/FlowerGame/">打开作品 ↗</a></article></section>''','projects',path='/projects/'))
write('about/index.html',layout('关于','''<section class="page-intro"><div class="eyebrow">ABOUT</div><h1>你好，我是 Hao。</h1><p>我关注 Hadoop、YARN、HDFS 与 Ceph，也关注 AI 如何改变软件开发。</p></section><section class="section prose about"><h2>这里写什么</h2><p>从源码调用链到故障现场，我记录问题是怎么出现的、为什么选择某个方案，以及如何验证它是否有效。</p><p>我也写读书笔记，思考 AI 时代程序员的角色与价值。重读《人月神话》时，我开始思考一个问题：当 AI 让代码更容易写出来，程序员该如何判断什么值得做？我把这些思考写进了<a href="/posts/ai-software-engineering/">《当软件实现不再困难》</a>。</p><h2>如何阅读</h2><p>从文章归档查找具体主题，也可以从项目页了解一次改动的整体思路。涉及自定义补丁的文章会注明适用条件，不将原型验证描述为生产结论。</p><h2>找到我</h2><div class="contact-links"><a href="https://github.com/become-better1">GitHub · become-better1 ↗</a><a href="https://blog.csdn.net/xiaoshazheng">CSDN · become__better ↗</a></div></section>''','about',desc='Hao 的源码阅读、故障排查与读书笔记，以及对 AI 如何改变软件开发和程序员角色的思考。',path='/about/'))
for p in posts:
    md=markdown.Markdown(extensions=['fenced_code','tables','toc','sane_lists'],extension_configs={'toc':{'permalink':False}})
    body=md.convert('[TOC]\n\n'+p['body'])
    revision = (f'<span>校订于 {esc(p["updated"])}</span>' if p.get('updated') else '')
    head=f'''<div class="article-top"><a class="text-link" href="/archive/">← 文章归档</a><div class="post-meta"><time datetime="{p['date']}">{p['date']}</time><span>{esc(p['category'])}</span>{revision}</div><h1>{esc(p['title'])}</h1><p class="article-summary">{esc(p['summary'])}</p><div class="tags">{''.join('<span>'+esc(t)+'</span>' for t in p['tags'])}</div></div>'''
    source = (f'<a href="{esc(p["source_url"], quote=True)}">{esc(p.get("source_label", "原文"))}</a>' if p.get('source_url') else '')
    edition = '本文为迁移校订版，保留原始发表日期；文字整理与技术核对由 AI 辅助完成。' if p.get('edition') else ''
    end=f'''<aside class="article-end"><strong>来源与版本</strong><p>{source}</p><p>{edition} 内容按文中标注的版本和验证范围理解。</p><a href="/archive/">← 返回文章归档</a></aside>'''
    write(f"posts/{p['slug']}/index.html",layout(p['title'],head+'<article class="prose">'+body+'</article>'+end,'archive',p['summary'],f"/posts/{p['slug']}/"))
write('404.html',layout('页面未找到','<section class="page-intro"><div class="eyebrow">404</div><h1>这条路径还没有记录。</h1><p>页面可能已经移动，可以从首页重新出发。</p><a class="button" href="/">返回首页 →</a></section>'))
items=''.join(f'<item><title>{escape(p["title"])}</title><link>{BASE}/posts/{p["slug"]}/</link><guid>{BASE}/posts/{p["slug"]}/</guid><description>{escape(p["summary"])}</description></item>' for p in posts)
write('feed.xml',f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Hao的技术笔记</title><link>{BASE}/</link><description>大数据基础设施、源码阅读与故障恢复实践</description><language>zh-CN</language>{items}</channel></rss>')
urls=['/','/archive/','/projects/','/about/']+[f'/posts/{p["slug"]}/' for p in posts]
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{u}</loc></url>' for u in urls)+'</urlset>')
write('robots.txt',f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
print(f'Built {len(posts)} posts and 4 pages.')
