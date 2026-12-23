# 論文各階段用什麼：整合入口

> 這頁把本站和另外五個工具串成一條論文流程，從找題目到口試後修訂，每一站對到一頁說明、一個工具和一個要回原文核對的地方。先在第三節找到你卡住的那一列，照那一列做就好。同一節的細項表把每一站分成網頁版和 Claude Code／Codex 兩欄，只用網頁版 AI 也走得完。

---

## 一、用 AI 寫論文常卡住的地方

- 引用對不上原文。AI 寫的句子看起來有出處，回 PDF 才發現作者沒這樣說，或把別的變項的數字套了上來。
- 文獻多到管不住。讀了三十篇，筆記散在好幾個地方，寫第二章時想不起那句話出自哪一篇。
- 不知道哪一步該用什麼。每個工具都說能幫你寫論文，很少有人說它該用在哪一步、用完哪裡要自己核對。
- 論文寫一兩年，每次開新對話都要把進度從頭講一遍。

## 二、這套流程做什麼

把論文分成五站，每站給你一頁說明和一個現成的工具，再標出 AI 給的東西要回哪份原文核對。找文獻、整理筆記、檢查邏輯和文字可以交給 AI，判斷和負責的人是你。

| 資源 | 做什麼用 | 說明網址 |
|---|---|---|
| mis-thesis-guide | 研究方法與論文寫作的知識庫，查觀念、查判準，也有提示詞範本 | <https://wayhong0928.github.io/mis-thesis-guide/> |
| mis-thesis-skills（內含 plugin `thesis-toolkit`） | 讓 Claude Code 照固定判準稽核研究題目與寫作，另有流程導覽 SKILL | <https://github.com/wayhong0928/mis-thesis-skills>，沒有獨立介紹網站 |
| thesis-notes-template | 下載就能用的 Obsidian 論文筆記庫：五種筆記模板、填寫規則、文獻矩陣、給 AI 的提示詞 | 介紹頁 <https://wayhong0928.github.io/thesis-notes-template/>，說明頁見[論文筆記庫範本](thesis-notes-template.md) |
| md-to-slides | 用 Markdown 寫簡報，挑場合和主題就有一份範例可以改 | <https://wayhong0928.github.io/md-to-slides/> |
| claude-workflow-template | Claude Code 的工作流程設定：接續進度、派工模板、獨立驗收。制度怎麼運作寫在它自己的網站，這裡不重寫 | <https://wayhong0928.github.io/claude-workflow-template/> |
| ai-agent-notes | Claude、Codex 這類 AI 代理工具的概念、設定和協作方式 | <https://wayhong0928.github.io/ai-agent-notes/> |

---

## 三、你卡在哪一站

第一次用 AI 做研究的人，先做[網頁版一小時上手](ai-quickstart.md)；願意開終端機的人，接著做[Claude Code／Codex 版](ai-quickstart-agent.md)。已經在寫的人，從下面兩張表找到自己那一列。

<!-- family:flow:start -->
<link rel="stylesheet" href="../assets/family.css">
<div class="fam fam-flow" role="region" aria-label="論文流程圖">
<a class="fam-guide" style="--i:0" href="https://wayhong0928.github.io/mis-thesis-guide/"><b>論文指南</b><span>每一站該怎麼做，都有一頁說明</span></a>
<ol class="fam-stages">
<li class="fam-stage" style="--i:1"><b>找題目</b><a class="fam-chip" href="https://github.com/wayhong0928/mis-thesis-skills">thesis-toolkit</a></li>
<li class="fam-stage" style="--i:2"><b>讀文獻</b><a class="fam-chip" href="https://wayhong0928.github.io/thesis-notes-template/">論文筆記庫範本</a></li>
<li class="fam-stage" style="--i:3"><b>設計與分析</b><a class="fam-chip" href="https://wayhong0928.github.io/thesis-notes-template/#notes">假說推導：推演卡</a></li>
<li class="fam-stage" style="--i:4"><b>寫論文</b><a class="fam-chip" href="https://github.com/wayhong0928/mis-thesis-skills">thesis-toolkit</a></li>
<li class="fam-stage" style="--i:5"><b>口試與修訂</b><a class="fam-chip" href="https://wayhong0928.github.io/md-to-slides/">md-to-slides</a></li>
</ol>
<div class="fam-base" style="--i:6"><b>每一站都用得到的 AI 工作環境</b><a class="fam-chip" href="https://wayhong0928.github.io/claude-workflow-template/">Claude Code 工作流 template</a><a class="fam-chip" href="https://wayhong0928.github.io/ai-agent-notes/">AI Agent 筆記</a></div>
</div>
<script src="../assets/family.js" defer></script>
<!-- family:flow:end -->

| 卡住的時候 | 先看 | 用這個工具 | 回原文核對 |
|---|---|---|---|
| 碩一下，老師說題目自己想 | [從零開始](getting-started.md)第二節、第八節；[研究問題、假說與研究架構](problem-design.md) | thesis-toolkit 的 `research-direction-finding`、`research-question-audit` | AI 提的方向要能指到真實存在的文獻，帶著那幾篇去跟指導教授談 |
| 讀了三十篇，文獻探討還是寫不出來 | [論文筆記庫範本](thesis-notes-template.md)、[接上 Zotero 和 Claude Code](#筆記庫怎麼接上-zotero-和-claude-code)、[學術倫理與 AI 揭露](ethics.md) | 論文筆記庫範本 | 數字、頁碼、構念名稱回 PDF 逐項打勾 |
| 要發問卷，量表要改編 | [問卷調查法](method-survey.md) 2.1、4.2 | 論文筆記庫範本的 `07_模板/02_變數.md`，第 3 節記量表來源與題項 | 操作型定義和量表題項回原始論文核對，不用 AI 轉述的版本 |
| 統計跑完看不懂，或老師說數字不對 | [問卷調查法](method-survey.md) 3.3、6.3；[量化分析規劃與資料處理基礎](quant-analysis-basics.md) | 無 | AI 對結果的解讀，回你自己的輸出表逐項對 |
| 用 AI 寫了一段，老師說引用對不上 | [實例](ai-case-study.md)第四節、[學術倫理與 AI 揭露](ethics.md)第四節 | thesis-toolkit 的 `academic-writing-discipline` | 每個引用回原文確認作者真的這樣說 |
| 下個月口試 | [計畫書、口試與簡報](defense.md) | md-to-slides | 質詢清單的每一題都要能指回論文或文獻裡的位置 |
| 口試完拿到一堆修改意見 | [口試後修訂、典藏與結案](post-defense.md) | 無 | 修訂時改寫過的句子，引用要再回原文對一次 |

不確定自己在哪一站，可以直接對 Claude Code 說「我論文卡住了，不知道下一步」，thesis-toolkit 的 `thesis-roadmap` 會判斷階段並指出下一步。只用網頁版的話，用[AI 輔助研究工作流第十節](ai-workflow.md#十卡關診斷你站在哪個階段)的卡關診斷。

### 只裝其中一個

| 工具 | 怎麼裝 |
|---|---|
| thesis-toolkit | 在 Claude Code 輸入 `/plugin marketplace add wayhong0928/mis-thesis-skills`，再輸入 `/plugin install thesis-toolkit@mis-thesis-skills`。網頁版和 Codex 的裝法見該 repo 的 README |
| 論文筆記庫範本 | 從 GitHub 下載 ZIP 解壓縮，用 Obsidian 打開。有 Claude Code 或 Codex 的話，把範本 `00_總覽/prompt.md` 第 0 段貼給它，它會連 Zotero 一起裝 |
| md-to-slides | 在網站選場合和主題，下載起手包，用 VS Code 打開 |
| claude-workflow-template | 照它網站上的安裝步驟 |

想一次全部裝好，用[Claude Code／Codex 一小時上手第十節](ai-quickstart-agent.md#十選用一段-prompt-裝好筆記庫和其他工具)那段 prompt。

### 每一步的細項

表裡把用得到的東西分成兩欄。只用網頁版 AI 的人看「網頁版」那一欄，把提示詞貼進對話就能用；開終端機的人兩欄都能用，SKILL 會自己啟動，提示詞照樣可以貼。「回原文核對」那一欄兩種人都要做。

「提示詞」指[AI 提示詞範本](prompts.md)的節，「範本 6.x」指[論文筆記庫範本](thesis-notes-template.md)第六節的小節，除了 6.0 安裝只有 CLI 版，其餘都有網頁版和 CLI 版兩種寫法。

| # | 階段 | 網頁版 | Claude Code／Codex | 本站頁面 | 回原文核對 |
|---|---|---|---|---|---|
| 0 | 打地基，做一次就好 | [網頁版一小時上手](ai-quickstart.md)：開專案、貼專案指示、上傳三篇核心文獻 | [Claude Code／Codex 一小時上手](ai-quickstart-agent.md)：寫 `CLAUDE.md` 或 `AGENTS.md`、裝 thesis-toolkit | [學術倫理與 AI 揭露](ethics.md) | 指示裡的紅線就是後面每一站的標準：只依上傳的文獻回答、數字附出處、橫斷面資料不寫因果、不捏造引用 |
| 1 | 找方向 | 提示詞 [9.1](prompts.md#skill-lite-direction)、[1.1](prompts.md#11-環境掃描) | `research-direction-finding` | [從零開始](getting-started.md)第八節 | AI 提的方向要能指到真實存在的文獻，帶著那幾篇去跟指導教授談 |
| 2 | 稽核題目 | 提示詞 [9.2](prompts.md#skill-lite-audit)、[4.1](prompts.md#41-邏輯斷鏈檢查研究教練角色)、[4.3](prompts.md#43-理論縫合診斷)、[1.3](prompts.md#13-研究點子的價值與可行性審查)；[一小時上手 6.2、6.3](ai-quickstart.md#62-請-ai-對你的研究問題提出反駁) | `research-question-audit`；範本的 `00_總覽/研究設計速查.md` | [研究問題、假說與研究架構](problem-design.md) | 缺口寫成「在這幾篇裡沒看到」，再到資料庫搜一次 |
| 3 | 找文獻 | 提示詞 [2.1](prompts.md#21-把模糊方向收斂成納入排除準則)、[2.2](prompts.md#22-檢索式產生與搜尋結果接力)、[3.1](prompts.md#31-文獻事實查核三步查核的第二步)；Consensus、Elicit 網頁版 | Consensus、Elicit 的 MCP，加入指令見[Claude Code／Codex 一小時上手第七節](ai-quickstart-agent.md#七選用接上-consensuselicit) | [怎麼找、怎麼讀、怎麼選題目](finding-reading.md)、[AI 學術研究工具指南](tool-directory.md) | 每篇先確認文獻存在，再下載原文；搜尋工具給的摘要不能當原文引用 |
| 4 | 讀文獻與寫筆記 | 提示詞 [3.2](prompts.md#32-文獻矩陣)、[3.4](prompts.md#34-單篇論文導讀先自己讀再讓-ai-考你)；[一小時上手第五節](ai-quickstart.md#五文獻筆記模板)的筆記模板；範本 6.2、6.3 | 範本 6.2、6.3，加上三種文獻筆記模板、`文獻筆記填寫規則.md`、`文獻矩陣.base` | [文獻回顧與批判性思考](literature.md)、[文獻管理與知識庫](tools-knowledge.md)、[論文筆記庫範本](thesis-notes-template.md) | 數字、頁碼、構念名稱回 PDF 逐項打勾；範本 6.3 的核對要開新對話 |
| 5 | 構念整理與假說推演 | [一小時上手 6.1](ai-quickstart.md#61-用三篇核心文獻整理構念定義表) 的構念定義表；範本 6.4、6.5 | 範本 6.4 收料進構念卡、6.5 推演卡健檢，模板是 `07_模板/02_變數.md`、`07_模板/05_假設推演.md` | [研究問題、假說與研究架構](problem-design.md) | 隨機點幾個 `[[citekey]]` 回筆記，看那句話是不是真的在裡面 |
| 6 | 選方法、設計問卷 | 提示詞 [5.1](prompts.md#51-方法選擇的壓力測試)、[5.2](prompts.md#52-操作型定義檢查) | 範本的 `07_模板/06_方法.md`（方法）、`07_模板/02_變數.md`（量表來源與題項） | [方法論選擇地圖](methodology.md)、[問卷調查法](method-survey.md) | 操作型定義和量表題項回原始論文核對，不用 AI 轉述的版本 |
| 7 | 統計分析 | 提示詞 [5.3](prompts.md#53-結果詮釋的自我挑戰) | 無 | [量化分析規劃與資料處理基礎](quant-analysis-basics.md) | AI 對結果的解讀，回你自己的輸出表逐項對 |
| 8 | 寫章節 | 提示詞 [9.3](prompts.md#skill-lite-writing)、[6.1](prompts.md#61-去-ai-感自檢)、[6.2](prompts.md#62-送達測試) | `academic-writing-discipline`；範本的 `04_論文草稿`（只有說明檔） | [論文架構與各章寫作要領](writing.md)、[學術中文寫作紀律](style.md) | 橫斷面資料不寫「導致」這類動詞；每個引用回原文確認作者真的這樣說 |
| 9 | 計畫書、口試、簡報 | 提示詞 [6.3](prompts.md#63-摘要要素檢核)、[6.4](prompts.md#64-簡報結構檢查)、[9.2](prompts.md#skill-lite-audit) | `research-question-audit` 的對抗式審查，會產出預期質詢清單 | [計畫書、口試與簡報](defense.md)、[學術倫理與 AI 揭露](ethics.md) | AI 揭露照系所和指導教授的規定寫；質詢清單的每一題都要能指回論文或文獻裡的位置 |
| 跨 | 長專案接力、派工、獨立驗收 | 無 | [claude-workflow-template](https://wayhong0928.github.io/claude-workflow-template/) | 寫在它自己的網站 | 做的人不驗自己的活 |

### 來回跑的時候，先存一份凍結點

第 2 到第 5 列實際上會來回跑好幾輪，讀到新文獻就回頭改研究問題，問題改了再補文獻。來回跑的時候，常會看過文獻裡哪些關係比較常顯著，就回頭換構念、改假說。所以研究問題、構念與假說定案時，先存一份帶日期的版本當凍結點。

資料收回來之前再改，就記成一筆偏離，寫下改了什麼、為什麼改，並在方法章交代，寫法可參考[系統性回顧第八節](systematic-review.md#八報告更新與可重現紀錄)的「研究計畫書偏離項目及原因」。資料收回來之後就不再改原假說，看了統計結果才想到的新解釋，依[假說未獲支持怎麼辦](problem-design.md#41-假說未獲支持怎麼辦)標成探索性或事後分析。沒有凍結點，讀者分不出這次修改是出於理論，還是在挑會顯著的組合。

### 筆記庫怎麼接上 Zotero 和 Claude Code

第 4、5 列用的筆記庫範本，由三個工具分工：

| 工具 | 管什麼 |
|---|---|
| Zotero 加 Better BibTeX | 文獻清單、PDF、每篇文獻的 citekey（引用鍵，例如 `Davis1989`） |
| Obsidian | 筆記庫。文獻筆記的檔名就是 citekey，筆記之間用連結串起來 |
| Claude Code 或 Codex | 用 citekey 向 Better BibTeX 查出 PDF 在哪裡，讀完全文，照填寫規則寫進 `03_文獻筆記/` |

三邊靠 citekey 對上，所以 citekey 公式要在寫第一份筆記之前設好，定了就不改。照下面的順序做：

1. 裝工具、下載範本：用[範本 6.0](thesis-notes-template.md#60-安裝與匯入只有-cli-版) 那段安裝 prompt。
2. 設 citekey：看範本 README 的[第一週清單](https://github.com/wayhong0928/thesis-notes-template#第一週清單)和「Zotero 怎麼接」。中文作者姓名與日期格式的細節見[文獻管理與知識庫](tools-knowledge.md)第二節。
3. 寫筆記，再開新對話核對：用[範本 6.2](thesis-notes-template.md#62-寫文獻筆記) 和 [6.3](thesis-notes-template.md#63-核對文獻筆記一定要開新對話)。寫的那個對話看不出自己的錯，所以核對一定換新對話。你自己再回 PDF 看過，才把 `verified` 填上日期。
4. 累積幾張筆記之後往上整理：用[範本 6.4](thesis-notes-template.md#64-收料進構念卡) 收進構念卡，用 [6.5](thesis-notes-template.md#65-推演卡健檢) 檢查推演卡。

每一段實際測過哪些，寫在[範本說明頁第七節](thesis-notes-template.md#七這些提示詞測過哪些)。

### 用狀態欄追蹤讀到哪

筆記範本的每份文獻筆記，frontmatter 都有 `status` 欄（🌱 剛建立、🌿 充實中、🌳 可直接寫進論文），`文獻矩陣.base` 把它顯示成「狀態」欄。所以讀文獻時可以這樣追蹤進度：

1. 建筆記時先標 🌱，讀完全文、筆記能撐起論文某一句話時才改成 🌳。
2. 在 `文獻矩陣.base` 依狀態排序，看哪些還沒讀完。
3. 下一篇讀哪篇，從已讀筆記的「值得追讀的參考文獻」那一節挑，回原文核對過就填 `verified` 日期（這是建議做法）。

前兩點是範本本來就有的欄位和表格。第 3 點是站主的建議，範本沒有把它寫成固定流程。

---

## 四、核對抓得到什麼錯

下面兩個例子的草稿句都是為了示範寫的，不是哪一篇真實論文的內容。

**引用的方向寫反。** 假設你請 AI 依筆記寫一句文獻回顧，它寫出「Davis（1989）發現，知覺易用性和使用的相關高於知覺有用性」。這句讀起來很順。回到筆記庫範本附的示範筆記 `03_文獻筆記/Davis1989.md`，一句話結論寫的是知覺有用性和使用的相關（.63、.85）高於知覺易用性（.45、.59），出處是原文第 2 頁，AI 的句子剛好寫反。只看草稿抓不到這種錯，要回筆記和 PDF 才看得出來。

**主張寫得比證據強。** 一段虛構的第二章草稿，交給 thesis-toolkit 的 `academic-writing-discipline` 附的檢查腳本跑一次，結果如下。腳本只標出可疑句和行號，不會自動改稿；「證實」「導致」「大幅」「最強」這幾個詞，要回原文確認有沒有證據撐得住。

<figure class="fam fam-shot">
<a href="../assets/img/writing-audit-example.png"><img src="../assets/img/writing-audit-example.png" alt="左邊是虛構的第二章草稿，右邊是檢查腳本的輸出，標出第 3 到 5 行的「證實」「導致」「大幅」「最強」等字詞" loading="lazy"></a>
<figcaption>字太小的話，點圖看原尺寸。</figcaption>
</figure>

站主自己寫論文時，回原文核對抓到的錯列在[實例](ai-case-study.md)第四節。

---

## 五、限制：哪些事不能交給 AI

這套流程能幫你找文獻、整理筆記、核對數字、檢查邏輯和文字，但每篇要寫進論文的文獻，最好自己讀過。AI 寫的筆記照樣會漏東西，也會把原文沒有的話寫進去；你沒讀過原文，就看不出哪裡漏了、哪裡錯了。論文裡每一句話由你負責，口試時被問到的也是你。

第三節每一列的「回原文核對」，意思是 AI 給的東西要回 PDF 或原始資料對過才算數。統計判準與格式慣例依領域和系所而不同，以系所規定和指導教授意見為準。學術倫理與 AI 揭露怎麼寫，見[學術倫理與 AI 揭露](ethics.md)。

---

## 六、怎麼取得新版

| 資源 | 更新方式 |
|---|---|
| 本站 | 沒有訂閱機制，各頁改了什麼寫在[關於本站](about.md)的更新紀錄，需要時回來看 |
| thesis-toolkit | 在終端機跑 `claude plugin marketplace update mis-thesis-skills` 和 `claude plugin update thesis-toolkit@mis-thesis-skills`；或在 Claude Code 輸入 `/plugin`，到 Marketplaces 分頁選 `mis-thesis-skills`，開啟 Enable auto-update。更新後開新 session，或在正在用的 session 輸入 `/reload-plugins`。Codex 是把 SKILL 資料夾複製到 `.agents/skills/` 或建 symlink，複製的要下載新版再複製一次，symlink 的更新它指向的那份就好。各版改了什麼見該 repo 的 [CHANGELOG](https://github.com/wayhong0928/mis-thesis-skills/blob/main/plugins/thesis-toolkit/CHANGELOG.md) |
| thesis-notes-template | 只換 README「[怎麼更新](https://github.com/wayhong0928/thesis-notes-template#怎麼更新)」列的六項。`00_總覽/術語表.md` 和 `00_總覽/研究設計速查.md` 是你填過的，不要覆蓋；`01_理論` 到 `06_方法` 裡其他的檔案是你的筆記，也不要動。不要把整包新版蓋過去 |
| claude-workflow-template | 照它 README 寫的更新方式 |

換 `07_模板/` 之前，如果你自己改過模板，先把改過的檔案另存一份再換，換完再把想留的改動補回去。舊筆記不用重寫，缺的欄位照新模板補上就好。
