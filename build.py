#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
從 docs/*.md 產生 pages/*.html。
用法：python3 build.py
需求：pip install markdown
"""
import os
import re
import json
import html
import subprocess
import markdown
from markdown.extensions.toc import slugify_unicode

ROOT = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(ROOT, "docs")
PAGES = os.path.join(ROOT, "pages")

# (檔名, 標題, 一句話說明)
NAV = [
    ("研究的基礎", [
        ("getting-started", "從零開始：研究所的第一個月", "研究所與大學的差別、第一個月的五件事、兩年節奏感"),
        ("research-basics", "研究的本質、歷程與時程", "研究到底在做什麼、四大核心能力、兩年時間表"),
        ("finding-reading", "怎麼找、怎麼讀、怎麼選題目", "檢索管道與關鍵字、五個層次的讀法、缺口的五種類型"),
        ("venues", "期刊與研討會清單", "AIS Basket、各子領域 Q1 期刊、國際研討會、台灣本地期刊與研討會，可當選題目錄用"),
        ("is-research", "資訊管理研究的範疇與取向", "研究對象、行為科學與設計科學、方法取捨、研究策略"),
        ("problem-design", "研究問題、假說與研究架構", "從實務問題到可驗證的學術問題"),
        ("literature", "文獻回顧與批判性思考", "關鍵字迭代、文獻矩陣、文獻探討每一節怎麼寫"),
        ("theory-building", "理論的構成與評估", "構念與假說、Gregor 五型、可否證性、概化的四種形式"),
        ("theories", "常用理論家族與選用原則", "TAM 家族、SOR／SDT、組織理論與理論索引"),
    ]),
    ("研究方法", [
        ("methodology", "方法論選擇地圖", "研究問題分流、方法適配與相對代價"),
        ("research-ethics-data", "研究倫理與資料管理", "倫理審查、知情同意、風險與資料生命週期"),
        ("systematic-review", "系統性回顧與範疇回顧", "問題界定、可重做檢索、篩選、擷取與綜整"),
        ("quant-analysis-basics", "量化分析規劃與資料處理基礎", "分析計畫、資料字典、清理、假設檢查與可重現紀錄"),
        ("method-survey", "問卷調查法", "抽樣、信效度、PLS-SEM、共同方法變異"),
        ("method-experiment", "實驗法", "操弄、控制、隨機化與內外部效度"),
        ("method-dsr", "系統發展法與設計科學研究", "四種產出、Hevner 七大規範、Peffers 六個步驟、評估設計"),
        ("method-data", "演算法、最佳化與資料分析", "選方法、資料切分、評估指標，以及用大型語言模型做研究要注意的事"),
        ("method-secondary-data", "次級資料分析與檔案研究", "資料來源適配、使用權限、證據脈絡與穩健性檢查"),
        ("method-qualitative", "質性研究方法", "訪談、個案研究、紮根理論與信實度"),
    ]),
    ("論文寫作", [
        ("writing", "論文架構與各章寫作要領", "六大部分的功能、寫作次序與台灣碩論慣例"),
        ("style", "學術中文寫作紀律", "因果動詞、台灣用語、APA 7、去 AI 感"),
        ("defense", "計畫書、口試與簡報", "十二個考古題、八大核心能力、投影片架構"),
        ("post-defense", "口試後修訂、典藏與結案", "修訂回覆、版本控制、授權送存、離校與研究結案"),
    ]),
    ("AI 輔助研究", [
        ("ai-quickstart", "一小時上手：用網頁版 AI 建立你的論文助手", "建專案、填指示、做第一份文獻筆記，練習抓出 AI 的錯"),
        ("ai-quickstart-agent", "一小時上手：用 Claude Code 或 Codex 建立你的論文助手", "建研究資料夾、寫指示檔、裝 thesis-toolkit，用研究問題稽核檢查自己的題目；最後附一段安裝筆記庫和 Zotero 的 prompt"),
        ("ai-thesis-stages", "論文各階段用什麼：整合入口", "從找方向到口試，每一站在網頁版和 Claude Code／Codex 各用什麼，哪裡要回原文核對"),
        ("ai-workflow", "AI 輔助研究工作流", "三層架構、戰略聚焦單、各階段的能與不能"),
        ("ai-case-study", "實例：一個碩士生的 AI 研究流程", "六個階段的實際做法、提示詞範本與 AI 犯過的錯"),
        ("ethics", "學術倫理與 AI 揭露", "法規、期刊政策、揭露聲明範本、降 AI 感工具的界線"),
    ]),
    ("工具箱", [
        ("tools-knowledge", "文獻管理與知識庫", "Zotero／EndNote、Obsidian／Notion、筆記欄位、備份策略"),
        ("thesis-notes-template", "論文筆記庫範本", "下載就能用的 Obsidian 筆記庫：五種模板、填寫規則、文獻矩陣、寫筆記與核對筆記的提示詞"),
        ("tool-directory", "AI 學術研究工具指南", "依研究階段分類：檢索、引文網絡、閱讀、SLR、分析"),
        ("checklists", "檢查清單", "提案、文獻、方法、寫作、口試的自檢表"),
        ("prompts", "AI 提示詞範本", "文獻、批判、方法檢核、寫作潤飾"),
        ("glossary", "名詞與用語對照", "統計術語、常見縮寫、英中對照"),
        ("sources", "延伸閱讀與資源指南", "書籍導讀、經典論文、線上講座、開源專案與官方規範入口"),
        ("about", "關於本站", "內容來源、可靠性等級、不包含什麼、授權、回報錯誤與更新紀錄"),
    ]),
]

# 併掉或搬走的頁面。舊檔名留一個轉址頁，舊連結和書籤才不會斷。
# 值是新位置：同站寫「slug.html#錨點」，外站寫完整網址。
AGENT_NOTES = "https://wayhong0928.github.io/ai-agent-notes/pages/"
REDIRECTS = {
    "ai-workflow-map": "ai-thesis-stages.html#每一步的細項",
    "ai-zotero-obsidian": "ai-thesis-stages.html#筆記庫怎麼接上-zotero-和-claude-code",
    "ai-full-install": "ai-quickstart-agent.html#十選用一段-prompt-裝好筆記庫和其他工具",
    "ai-tools": "tool-directory.html#15-全自動研究工具放在哪一段",
    "claude-tools-overview": AGENT_NOTES + "tools-compare.html",
    "ai-agents": AGENT_NOTES + "agent-basics.html",
    "harness": AGENT_NOTES + "harness.html",
    "skill-build": AGENT_NOTES + "skill-build.html",
}

SLUG_TITLE = {}
FLAT = []
for _sec, items in NAV:
    for slug, title, desc in items:
        SLUG_TITLE[slug] = title
        FLAT.append((slug, title, desc))


_UPDATED_CACHE = {}


def source_updated(src):
    """取得來源檔最後一次 Git 提交的 Unix 時間戳。

    未安裝 Git、指令失敗或檔案尚無提交紀錄時，改用檔案的
    mtime。結果會在單次建置期間快取，避免每次產生側欄都重複查詢。
    """
    if src in _UPDATED_CACHE:
        return _UPDATED_CACHE[src]

    rel = os.path.relpath(src, ROOT).replace(os.sep, "/")
    updated = None
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%ct", "--", rel],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
            timeout=5,
        )
        value = result.stdout.strip()
        if result.returncode == 0 and value.isdigit():
            updated = int(value)
    except (OSError, subprocess.TimeoutExpired):
        pass

    if updated is None:
        updated = int(os.stat(src).st_mtime)
    _UPDATED_CACHE[src] = updated
    return updated


def nav_html(active, prefix=""):
    out = ['<nav class="sidenav" id="sidenav" aria-label="全站導覽">']
    out.append(f'<a class="brand" href="{prefix}index.html"><span class="brand-mark">◈</span>'
               f'<span class="brand-text">研究方法</span></a>')
    out.append('<div class="navsearch"><input type="search" id="navfilter" '
               'placeholder="篩選頁面…" aria-label="篩選頁面"></div>')
    out.append(f'<a class="navread" href="{prefix}reading.html">閱讀追蹤</a>')
    for sec, items in NAV:
        out.append(f'<div class="navsec"><h2>{sec}</h2><ul>')
        for slug, title, _d in items:
            cls = ' class="active"' if slug == active else ""
            updated = source_updated(os.path.join(DOCS, slug + ".md"))
            out.append(f'<li{cls}><a href="{prefix}pages/{slug}.html" '
                       f'data-title="{title}" data-slug="{slug}" '
                       f'data-updated="{updated}">{title}</a></li>')
        out.append("</ul></div>")
    out.append("</nav>")
    return "\n".join(out)


TEMPLATE = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}｜研究方法與論文寫作知識網絡</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>&#128218;</text></svg>">
<link rel="stylesheet" href="../assets/style.css">
<link rel="stylesheet" href="../assets/diagram.css">
</head>
<body>
<a class="skip" href="#main">跳到主要內容</a>
<button class="navtoggle" id="navtoggle" aria-label="開啟導覽">☰</button>
{nav}
<div class="wrap">
<main id="main">
<p class="crumb"><a href="../index.html">首頁</a> ／ {section}</p>
<article class="doc" data-updated="{updated}">
{body}
</article>
<nav class="pager">{pager}</nav>
<footer class="foot">
<p>本站為個人學習筆記彙整，非官方規範。實際要求一律以系所規定、指導教授意見與投稿單位作者須知為準。</p>
<p><a href="../pages/sources.html">延伸閱讀與資源指南</a>　·　<a href="../pages/about.html">關於本站</a></p>
</footer>
</main>
<aside class="toc" id="toc"><h2>本頁目錄</h2>{toc}</aside>
</div>
<script src="../assets/site.js"></script>
{legacy}</body>
</html>
"""


SEC_DESC = {
    "研究的基礎": "做研究到底在做什麼、問題怎麼問、文獻怎麼讀、理論怎麼選。",
    "研究方法": "從倫理與資料規劃，到證據綜整、量化基礎與各種研究設計。",
    "論文寫作": "從章節架構、用字紀律與口試，到修訂、典藏與結案。",
    "AI 輔助研究": "把 AI 放在流程中的正確位置，以及不能越過的界線。第一次用 AI 做研究，從「一小時上手」開始。",
    "工具箱": "可以直接拿來用的清單、範本、速查表與延伸閱讀。",
}

INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>研究方法與論文寫作知識網絡</title>
<meta name="description" content="社會科學／資訊管理取向的研究方法、論文寫作與 AI 輔助研究知識庫。">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>&#128218;</text></svg>">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<a class="skip" href="#main">跳到主要內容</a>
<button class="navtoggle" id="navtoggle" aria-label="開啟導覽">☰</button>
{nav}
<div class="wrap solo">
<main id="main">

<header class="hero">
<h1>研究方法與論文寫作<br>知識網絡</h1>
<p><strong>寫論文卡住時，來這裡查那一步該怎麼做，以及用 AI 時哪裡要回原文核對。</strong></p>
<p>把學習筆記、方法論書籍、公開規範與 AI 輔助研究的實務整理成一張可以反覆查閱的地圖。內容涵蓋研究的本質、研究倫理、證據綜整、量化基礎與多種研究設計，以及論文寫作、口試和結案。</p>
<p>本站以<strong>社會科學取向的資訊管理研究</strong>為預設情境。統計判準、章節慣例與寫作規範都有領域限定，其他領域請以自身系所規範為準。</p>
<p>站內沒有任何特定研究的題目或架構，範例都是通用的教科書級範例。</p>
</header>

<section class="fam fam-pains" aria-labelledby="fam-pains-h">
<h2 id="fam-pains-h">你卡在哪裡</h2>
<div class="fam-pain-grid">
<div class="fam-pain"><b>碩一下，老師說題目自己想</b><q>我的興趣能不能變成題目？這題站得住嗎？</q><p>先看第一個月該做的五件事和收斂方向的例子；完全沒頭緒的話，有一段可以直接貼給 AI。</p><p class="fam-go"><a href="pages/getting-started.html">從零開始</a><a href="pages/problem-design.html">研究問題與假說</a><a href="https://github.com/wayhong0928/mis-thesis-skills">thesis-toolkit</a></p></div>
<div class="fam-pain"><b>讀了三十篇，文獻探討還是寫不出來</b><q>筆記要怎麼做才寫得出來？AI 摘要能直接用嗎？</q><p>先看一份填好的示範筆記和文獻矩陣，再看 AI 摘要為什麼不能直接放進正文。</p><p class="fam-go"><a href="pages/thesis-notes-template.html">論文筆記庫範本</a><a href="pages/ai-thesis-stages.html#筆記庫怎麼接上-zotero-和-claude-code">接上 Zotero 與 Obsidian</a><a href="pages/ethics.html">學術倫理與 AI 揭露</a></p></div>
<div class="fam-pain"><b>要發問卷，量表要改編</b><q>改了題目還算原量表嗎？預試和前測差在哪？</q><p>先看題項沿用與改編要交代什麼，以及預試和前測各自檢查什麼。</p><p class="fam-go"><a href="pages/method-survey.html">問卷調查法</a></p></div>
<div class="fam-pain"><b>統計跑完看不懂，或老師說數字不對</b><q>這個值代表什麼？樣本數要怎麼定？</q><p>先看 PLS-SEM 的常用判準、事前規劃樣本數的做法，再從分析計畫和資料清理順序回頭查。</p><p class="fam-go"><a href="pages/method-survey.html">問卷調查法</a><a href="pages/quant-analysis-basics.html">量化分析基礎</a></p></div>
<div class="fam-pain"><b>用 AI 寫了一段，老師說引用對不上</b><q>AI 能幫到哪裡？怎麼查出它寫錯的地方？要怎麼揭露？</q><p>先看每一站要回原文核對的位置、站主自己論文裡被抓到的錯，和揭露聲明範本。</p><p class="fam-go"><a href="pages/ai-thesis-stages.html">論文各階段用什麼</a><a href="pages/ai-case-study.html">一個碩士生的實例</a><a href="pages/ethics.html">學術倫理與 AI 揭露</a><a href="https://github.com/wayhong0928/mis-thesis-skills">thesis-toolkit</a></p></div>
<div class="fam-pain"><b>下個月口試</b><q>會被問什麼？簡報怎麼做？</q><p>先看口試委員常問的十二個問題和簡報架構，再挑一份簡報範例來改。</p><p class="fam-go"><a href="pages/defense.html">計畫書、口試與簡報</a><a href="https://wayhong0928.github.io/md-to-slides/">md-to-slides</a></p></div>
<div class="fam-pain"><b>口試完拿到一堆修改意見</b><q>怎麼改才不會越改越亂？</q><p>先把意見整理成修訂清單，每一項留回覆紀錄，頁面上有兩份表格的範例。</p><p class="fam-go"><a href="pages/post-defense.html">口試後修訂與結案</a></p></div>
</div>
</section>

<!-- family:flow:start -->
<link rel="stylesheet" href="assets/family.css">
<div class="fam fam-flow" role="region" aria-labelledby="fam-flow-h">
<h2 id="fam-flow-h">在整套論文流程的哪一站</h2>
<a class="fam-guide fam-on" style="--i:0" href="https://wayhong0928.github.io/mis-thesis-guide/"><b>論文指南<em class="fam-tag">你在這裡</em></b><span>每一站該怎麼做，都有一頁說明</span></a>
<ol class="fam-stages">
<li class="fam-stage" style="--i:1"><b>找題目</b><a class="fam-chip" href="https://github.com/wayhong0928/mis-thesis-skills">thesis-toolkit</a></li>
<li class="fam-stage" style="--i:2"><b>讀文獻</b><a class="fam-chip" href="https://wayhong0928.github.io/thesis-notes-template/">論文筆記庫範本</a></li>
<li class="fam-stage" style="--i:3"><b>設計與分析</b><a class="fam-chip" href="https://wayhong0928.github.io/thesis-notes-template/#notes">假說推導：推演卡</a></li>
<li class="fam-stage" style="--i:4"><b>寫論文</b><a class="fam-chip" href="https://github.com/wayhong0928/mis-thesis-skills">thesis-toolkit</a></li>
<li class="fam-stage" style="--i:5"><b>口試與修訂</b><a class="fam-chip" href="https://wayhong0928.github.io/md-to-slides/">md-to-slides</a></li>
</ol>
<div class="fam-base" style="--i:6"><b>每一站都用得到的 AI 工作環境</b><a class="fam-chip" href="https://wayhong0928.github.io/claude-workflow-template/">Claude Code 工作流 template</a><a class="fam-chip" href="https://wayhong0928.github.io/ai-agent-notes/">AI Agent 筆記</a></div>
<p class="fam-more"><a href="https://wayhong0928.github.io/mis-thesis-guide/pages/ai-thesis-stages.html">看整套流程怎麼走</a></p>
</div>
<!-- family:flow:end -->

<section class="fam fam-install" aria-labelledby="fam-install-h">
<h2 id="fam-install-h">怎麼開始</h2>
<div class="fam-box">
<p>本站不用安裝，直接讀。第一次用 AI 做研究，從<a href="pages/ai-quickstart.html">網頁版一小時上手</a>或 <a href="pages/ai-quickstart-agent.html">Claude Code、Codex 一小時上手</a>開始。想一次裝好筆記庫範本、Zotero、Obsidian 和 thesis-toolkit，把<a href="pages/ai-quickstart-agent.html#十選用一段-prompt-裝好筆記庫和其他工具">終端機版第十節</a>那段 prompt 貼給你的 AI。</p>
</div>
</section>

<div class="notice">
<b>先講清楚四件事</b>
<ol>
<li>這是<strong>個人學習筆記</strong>的彙整，不是任何機構的官方文件，也不能取代系所規定。</li>
<li>實際要求依序以系所規範、指導教授意見、研究倫理委員會、投稿單位作者須知為準。</li>
<li>站內的判準門檻（信效度、統計指標、格式慣例）會因領域與期刊而異，引用前請自行查證最新版本。</li>
<li>本站內容由作者規劃、篩選與審定，撰寫過程使用 AI 工具協助蒐集資料、查證出處與草擬文字。站內引用的卷期、DOI 與連結均經工具查證並標明查證日期，但作者尚未逐篇取得原文核對。<strong>請勿直接引用本站的整理，一律回到原始文獻查證後再引用。</strong>作者對本站公開的內容負責：發現錯誤請回報，作者會更正或撤下。</li>
</ol>
</div>

<div class="homesearch">
<input type="search" id="homefilter" placeholder="搜尋主題…（例如：信效度、口試、文獻矩陣）" aria-label="搜尋主題">
</div>

<div class="flowbox">
<h2>研究的骨架：解決問題的五個階段</h2>
<div class="flow">
<div class="step"><b>問題探索</b><span>找到實務上重要、學術上有趣的問題<br><em>→ 第一章 緒論</em></span></div>
<div class="arrow">→</div>
<div class="step"><b>案例觀摩</b><span>前人做到哪裡？哪裡還不夠好？<br><em>→ 第二章 文獻探討</em></span></div>
<div class="arrow">→</div>
<div class="step"><b>方案設計</b><span>我打算怎麼做？為什麼合理？<br><em>→ 第三章 研究方法</em></span></div>
<div class="arrow">→</div>
<div class="step"><b>方案執行</b><span>實際做出來的結果是什麼？<br><em>→ 第四章 結果分析</em></span></div>
<div class="arrow">→</div>
<div class="step"><b>結果與反思</b><span>代表什麼？限制在哪？下一步？<br><em>→ 第五章 結論建議</em></span></div>
</div>
</div>

{sections}

<!-- family:cards:start -->
<div class="fam fam-cards" role="region" aria-labelledby="fam-cards-h">
<h2 id="fam-cards-h">同一套的工具</h2>
<div class="fam-grid">
<div class="fam-card fam-here" aria-current="page"><small>網站</small><b>論文指南</b><span>研究方法、論文寫作和口試，每一站該怎麼做的說明。</span><em class="fam-tag">你在這裡</em></div>
<a class="fam-card" href="https://github.com/wayhong0928/mis-thesis-skills"><small>Claude Code 外掛</small><b>thesis-toolkit</b><span>幫你收斂題目、稽核研究問題、檢查學術寫法的 SKILL。</span></a>
<a class="fam-card" href="https://wayhong0928.github.io/thesis-notes-template/"><small>Obsidian 範本</small><b>論文筆記庫範本</b><span>文獻筆記、構念卡和假說推導放在同一個筆記庫，寫文獻探討和假說時從這裡取材。</span></a>
<a class="fam-card" href="https://wayhong0928.github.io/md-to-slides/"><small>簡報工具</small><b>md-to-slides</b><span>用 Markdown 寫簡報，挑場合和主題就有一份範例可以改。</span></a>
<a class="fam-card" href="https://wayhong0928.github.io/claude-workflow-template/"><small>Claude Code 設定</small><b>Claude Code 工作流 template</b><span>開場接上次進度，產出交給另一個 agent 驗收，論文跨很多 session 也不會斷。</span></a>
<a class="fam-card" href="https://wayhong0928.github.io/ai-agent-notes/"><small>網站</small><b>AI Agent 筆記</b><span>Claude、Codex 這類 AI 代理工具的概念、設定和協作方式。</span></a>
</div>
</div>
<script src="assets/family.js" defer></script>
<!-- family:cards:end -->

<footer class="foot">
<p>本站為個人學習筆記彙整，非官方規範。實際要求一律以系所規定、指導教授意見與投稿單位作者須知為準。</p>
<p><a href="pages/sources.html">延伸閱讀與資源指南</a>　·　<a href="pages/about.html">關於本站</a></p>
</footer>

</main>
</div>
<script src="assets/site.js"></script>
</body>
</html>
"""


def build_index():
    parts = []
    for i, (sec, items) in enumerate(NAV, start=1):
        cards = []
        for slug, title, desc in items:
            cards.append(f'<a class="card" href="pages/{slug}.html">'
                         f'<h3>{title}</h3><p>{desc}</p></a>')
        parts.append(
            f'<section class="mapsec"><h2>{sec}</h2>'
            f'<p class="secdesc">{SEC_DESC.get(sec, "")}</p>'
            f'<div class="cards">{"".join(cards)}</div></section>')
    out = INDEX_TEMPLATE.format(nav=nav_html(None, prefix=""), sections="\n".join(parts))
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(out)
    print("  ✓ index.html")


def section_of(slug):
    for sec, items in NAV:
        for s, _t, _d in items:
            if s == slug:
                return sec
    return ""


# 2026-10 錨點改由標題文字決定（slugify_unicode）。舊網址 #_5 這類自動編號錨點
# 靠 reports/anchor-map.json 的對照，在每頁內嵌一小段 JS 轉到新錨點。
ANCHOR_MAP = os.path.join(ROOT, "reports", "anchor-map.json")


def legacy_anchor_script(slug, body):
    if not os.path.exists(ANCHOR_MAP):
        return ""
    rows = json.load(open(ANCHOR_MAP, encoding="utf-8")).get(slug, [])
    ids = set(re.findall(r'\sid="([^"]*)"', body))
    m = {}
    for r in rows:
        if r["old"] == r["new"] or r["old"] in ids:
            continue
        if r["new"] not in ids:
            print("  ! %s：舊錨點 #%s 的對照目標 #%s 已不存在（標題改過？）" % (slug, r["old"], r["new"]))
            continue
        m[r["old"]] = r["new"]
    if not m:
        return ""
    data = json.dumps(m, ensure_ascii=False, separators=(",", ":"))
    return ("<script>(function(){var m=%s;function f(){var h=decodeURIComponent(location.hash.slice(1));"
            "if(h&&m[h]&&!document.getElementById(h)){var n=m[h];history.replaceState(null,\"\",\"#\"+encodeURIComponent(n));"
            "var g=function(){var e=document.getElementById(n);if(e)e.scrollIntoView();};"
            "document.readyState===\"complete\"?g():addEventListener(\"load\",g);}}"
            "f();addEventListener(\"hashchange\",f);})();</script>\n" % data)


def wrap_tables(body):
    """每張表包一層可左右捲動的外框；內容長的欄在表頭加 col-w，樣式給最小寬度，避免擠成一行一兩個字。"""
    def width(cell):
        t = html.unescape(re.sub(r"<[^>]+>", "", cell)).strip()
        return sum(1 if ord(c) > 0x2E7F else .55 for c in t)

    def one(m):
        table = m.group(0)
        rows = [re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, flags=re.S)
                for r in re.findall(r"<tr[^>]*>(.*?)</tr>", table, flags=re.S)]
        wide = {i for r in rows[1:] for i, c in enumerate(r) if width(c) >= 5}
        n = iter(range(len(rows[0]) if rows else 0))
        head, sep, rest = table.partition("</tr>")
        head = re.sub(r"<th(?=[ >])", lambda _: '<th class="col-w"' if next(n) in wide else "<th", head)
        return '<div class="tablewrap">' + head + sep + rest + "</div>"
    return re.sub(r"<table[^>]*>.*?</table>", one, body, flags=re.S)


def build():
    os.makedirs(PAGES, exist_ok=True)
    md = markdown.Markdown(extensions=["extra", "toc", "sane_lists", "admonition"],
                           extension_configs={"toc": {"toc_depth": "2-3",
                                                  "slugify": slugify_unicode}})
    for i, (slug, title, desc) in enumerate(FLAT):
        src = os.path.join(DOCS, slug + ".md")
        if not os.path.exists(src):
            print("  ! 缺少", src)
            continue
        md.reset()
        text = open(src, encoding="utf-8").read()
        # 移除 Markdown 檔開頭的 H1（HTML 由樣板統一呈現）
        text = re.sub(r"\A#\s+.*\n", "", text)
        body = wrap_tables(md.convert(text))
        # 內部連結：docs/*.md → 同目錄的 *.html
        body = re.sub(r'href="(?!https?:|#|\.\./)([A-Za-z0-9\-_]+)\.md(#[^"]*)?"',
                      lambda m: 'href="%s.html%s"' % (m.group(1), m.group(2) or ""), body)
        body = f"<h1>{title}</h1>\n<p class='lede'>{desc}</p>\n" + body
        # 讓 - [ ] 變成可勾選；文字包進 <label>，螢幕報讀器才念得出題目（巢狀清單留在 label 外）
        body = re.sub(r"<li>\[( |x)\] (.*?)(?=</li>|<ul>|<ol>)",
                      lambda m: '<li class="chk"><label><input type="checkbox"%s> %s</label>'
                      % (" checked" if m.group(1) == "x" else "", m.group(2)),
                      body, flags=re.S)
        prev_ = FLAT[i - 1] if i > 0 else None
        next_ = FLAT[i + 1] if i < len(FLAT) - 1 else None
        pager = ""
        if prev_:
            pager += f'<a class="prev" href="{prev_[0]}.html">← {prev_[1]}</a>'
        if next_:
            pager += f'<a class="next" href="{next_[0]}.html">{next_[1]} →</a>'
        toc = md.toc.replace('<div class="toc">', '<div class="toc-body">')
        out = TEMPLATE.format(title=title, desc=html.escape(desc, quote=True),
                              nav=nav_html(slug, prefix="../"), body=body,
                              toc=toc, pager=pager, section=section_of(slug),
                              legacy=legacy_anchor_script(slug, body),
                              updated=source_updated(src))
        with open(os.path.join(PAGES, slug + ".html"), "w", encoding="utf-8") as f:
            f.write(out)
        print("  ✓", slug + ".html")

    # 給首頁搜尋用的索引
    idx = [{"slug": s, "title": t, "desc": d, "section": section_of(s)} for s, t, d in FLAT]
    with open(os.path.join(ROOT, "assets", "index.json"), "w", encoding="utf-8") as f:
        json.dump(idx, f, ensure_ascii=False, indent=1)


REDIRECT_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<title>這一頁已經搬家｜研究方法與論文寫作知識網絡</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={url}">
</head>
<body>
<p>這一頁已經併到新位置，沒有自動轉過去的話，請點<a href="{url}">這裡</a>。</p>
</body>
</html>
"""


def build_redirects():
    """替併掉或搬走的頁面產生轉址頁。"""
    for old, url in REDIRECTS.items():
        if old in SLUG_TITLE:
            raise SystemExit("轉址名稱和現有頁面重複：%s" % old)
        with open(os.path.join(PAGES, old + ".html"), "w", encoding="utf-8") as f:
            f.write(REDIRECT_TEMPLATE.format(url=html.escape(url, quote=True)))
        print("  → %s.html 轉到 %s" % (old, url))


READING_BODY = """
<header class="hero">
<h1>閱讀追蹤</h1>
<p>本站的文章頁都列在下面，讀完一頁就勾起來，沒勾的就是還沒讀的。勾過的頁面之後如果改版，會出現在「讀後有更新」。</p>
</header>

<div id="reading" class="rd" data-site="mtg"></div>

<div class="notice">
<b>紀錄存在哪裡</b>
<p>勾選紀錄只存在你這台裝置的這個瀏覽器，不會上傳，別人也看不到。換瀏覽器、換電腦或清除網站資料後就會不見，想保留的話，先匯出成 JSON 檔，需要時再匯入。匯入會跟現有紀錄合併。</p>
<p class="rd-io"><button type="button" id="rd-export">匯出紀錄</button> <button type="button" id="rd-import">匯入紀錄</button><input type="file" id="rd-file" accept="application/json,.json" hidden> <span id="rd-io-msg" role="status"></span></p>
</div>
"""


def build_reading():
    """閱讀追蹤頁：頁框沿用首頁模板，頁面清單由 assets/reading.js 從側邊選單讀出。"""
    head, rest = INDEX_TEMPLATE.split('<main id="main">', 1)
    tail = rest.split('</main>', 1)[1]
    page = head + '<main id="main">\n' + READING_BODY + '\n</main>' + tail
    page = page.replace('{nav}', nav_html(None, prefix=""))
    page = re.sub(r'<title>([^<]*)</title>', lambda m: '<title>閱讀追蹤｜' + m.group(1) + '</title>', page, count=1)
    page = re.sub(r'<meta name="description" content="[^"]*">',
                  '<meta name="description" content="勾選讀過的頁面，看本站還有哪些頁面沒讀。">', page, count=1)
    page = page.replace('<script src="assets/site.js"></script>',
                        '<script src="assets/site.js"></script>\n<script src="assets/reading.js"></script>')
    with open(os.path.join(ROOT, "reading.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print("  ✓ reading.html")


if __name__ == "__main__":
    build()
    build_redirects()
    build_index()
    build_reading()
    print("完成。")
