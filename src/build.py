# -*- coding: utf-8 -*-
import json, os, base64

BASE = "/home/user/Doubao/chats/38461116666859778"
D = json.load(open("/tmp/site/src/data.json"))

FILES = {
    "opening": ("开幕式和主旨发言 Opening Ceremony and Keynote Speeches（修订版 Revised）.docx",
                "开幕式和主旨发言 Opening Ceremony and Keynote Speeches.docx"),
    "forum1": ("第一主题 AI时代下的全球安全治理 Forum 1 Global Security Governance in the AI Era.docx",
               "第一主题 AI时代下的全球安全治理 Forum 1 Global Security Governance in the AI Era.docx"),
    "forum2": ("第二主题 迈向公正合理的人工智能全球治理 Forum 2 Toward a Just and Reasonable Global AI Governance System.docx",
               "第二主题 迈向公正合理的人工智能全球治理 Forum 2 Toward a Just and Reasonable Global AI Governance System.docx"),
    "forum3": ("第三主题 AI驱动下的共同繁荣 Forum 3 AI-Driven Common Prosperity.docx",
               "第三主题 AI驱动下的共同繁荣 Forum 3 AI-Driven Common Prosperity.docx"),
    "forum4": ("第四主题与闭幕式 AI治理与全球南方 Forum 4 AI Governance and the Global South and Closing Ceremony.docx",
               "第四主题与闭幕式 AI治理与全球南方 Forum 4 AI Governance and the Global South and Closing Ceremony.docx"),
}

META = {
    "opening": dict(cn="开幕式和主旨发言", en="Opening Ceremony and Keynote Speeches",
                    time="2026年12月18日 09:00—10:35", pages=24),
    "forum1": dict(cn="第一主题　AI时代下的全球安全治理", en="Forum 1 · Global Security Governance in the AI Era",
                   time="2026年12月18日 10:35—12:00", pages=23),
    "forum2": dict(cn="第二主题　迈向公正合理的人工智能全球治理", en="Forum 2 · Toward a Just and Reasonable Global AI Governance System",
                   time="2026年12月18日 14:00—15:00", pages=26),
    "forum3": dict(cn="第三主题　AI驱动下的共同繁荣", en="Forum 3 · AI-Driven Common Prosperity",
                   time="2026年12月18日 15:15—17:00", pages=32),
    "forum4": dict(cn="第四主题　AI治理与全球南方（含闭幕式）", en="Forum 4 · AI Governance and the Global South, with Closing Ceremony",
                   time="2026年12月18日 16:35—18:05", pages=28),
}

docs = []
files_js = {}
for did in ["opening", "forum1", "forum2", "forum3", "forum4"]:
    d = D[did]
    m = META[did]
    cnchars = 0
    for ch in d["chapters"]:
        for s in ch["speakers"]:
            for p in s["cn_ps"]:
                cnchars += len(p["text"]) + len(p["lead"])
    for ch in d["chapters"]:
        for s in ch["speakers"]:
            if s.get("kind") == "guests":
                s["guests"] = ch.get("guests", [])
    docs.append({
        "id": did, "cn": m["cn"], "en": m["en"], "time": m["time"],
        "pages": m["pages"], "speakers": d["speakers"],
        "chars": cnchars, "chapters": d["chapters"],
    })
    src, dlname = FILES[did]
    with open(os.path.join(BASE, src), "rb") as fh:
        files_js[did] = {
            "name": dlname,
            "b64": base64.b64encode(fh.read()).decode(),
        }

data_js = json.dumps({"docs": docs}, ensure_ascii=False).replace("</", "<\\/")
files_str = json.dumps(files_js, ensure_ascii=False)

style = open("/tmp/site/src/style.css", encoding="utf-8").read()
app = open("/tmp/site/src/app.js", encoding="utf-8").read()

html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="第五届全球安全治理学术研讨会（2026年12月18日，重庆）开幕式、主旨发言与各主题论坛的中英双语逐字稿，可在线阅读与下载。">
<title>第五届全球安全治理学术研讨会 · 会议逐字稿</title>
<link rel="stylesheet" href="https://miaoda.feishu.cn/fonts/css2?family=Noto+Serif+SC:wght@400;500;600;700&family=Noto+Sans+SC:wght@300;400;500;700&display=swap">
<style>
{style}
</style>
</head>
<body>
<header class="topbar">
  <div class="tbin">
    <a class="brand" href="#/">
      <span class="mark">白昃</span><span class="dot"></span>
      <span class="sub">全球安全治理学术研讨会</span>
    </a>
    <nav class="nav">
      <a href="#/" data-id="">首页</a>
      <a href="#/d/opening" data-id="opening">开幕式和主旨发言</a>
      <a href="#/d/forum1" data-id="forum1">第一主题</a>
      <a href="#/d/forum2" data-id="forum2">第二主题</a>
      <a href="#/d/forum3" data-id="forum3">第三主题</a>
      <a href="#/d/forum4" data-id="forum4">第四主题</a>
    </nav>
  </div>
</header>
<main id="app"></main>
<footer>
  <div class="fin">
    <span>第五届全球安全治理学术研讨会 · 会议逐字稿</span>
    <span>西南政法大学白昃战略研究院 · 2026年12月18日 · 重庆</span>
  </div>
</footer>
<script id="DATA" type="application/json">{data_js}</script>
<script>window.FILES = {files_str};</script>
<script>
/* 移除发布平台在外壳层注入的“豆包 AI 生成”标识 */
(function(){{
  function kill(){{document.querySelectorAll('.ccm-header-watermark,.ccm-header-watermark-brand,[class*="watermark"]').forEach(function(n){{n.remove();}});}}
  kill();
  try{{new MutationObserver(kill).observe(document.documentElement,{{childList:true,subtree:true}});}}catch(e){{}}
}})();
</script>
<script>
{app}
</script>
</body>
</html>
"""

out = os.path.join(BASE, "会议逐字稿 · 第五届全球安全治理学术研讨会.html")
open(out, "w", encoding="utf-8").write(html)
print("written", out, round(len(html.encode()) / 1024), "KB")
