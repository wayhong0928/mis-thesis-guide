# 論文各階段用什麼：整合入口

> 這頁把本站和另外四個工具串成一條論文流程，從找題目到口試後修訂，每一站對到一頁說明、一個工具和一個要回原文核對的地方。先在第一張表找到你卡住的那一列，照那一列做就好。後面的細項表把每一站分成網頁版和 Claude Code／Codex 兩欄，只用網頁版 AI 也走得完。

---

## 一、你卡在哪一站

第一次用 AI 做研究的人，先做[網頁版一小時上手](ai-quickstart.md)，再讀[學術倫理與 AI 揭露](ethics.md)，這樣就夠開始了，之後卡住再回來查。已經在寫的人，從下面這張表找到自己那一列，想看每一站的完整清單就往下翻到[每一步的細項](#每一步的細項)。

| 卡住的時候 | 先看 | 用這個工具 | 回原文核對 |
|---|---|---|---|
| 碩一下，老師說題目自己想 | [從零開始](getting-started.md)第二節、第八節；[研究問題、假說與研究架構](problem-design.md) | thesis-toolkit 的 `research-direction-finding`、`research-question-audit` | AI 提的方向要能指到真實存在的文獻，帶著那幾篇去跟指導教授談 |
| 讀了三十篇，文獻探討還是寫不出來 | [文獻回顧與批判性思考](literature.md)、[論文筆記庫範本](thesis-notes-template.md)、[接上 Zotero 和 Claude Code](#筆記庫怎麼接上-zotero-和-claude-code) | 論文筆記庫範本 | 數字、頁碼、構念名稱回 PDF 逐項打勾 |
| 要發問卷，量表要改編 | [問卷調查法](method-survey.md) 2.1、4.2 | 論文筆記庫範本的 `07_模板/02_變數.md`，第 3 節記量表來源與題項 | 操作型定義和量表題項回原始論文核對，不用 AI 轉述的版本 |
| 統計跑完看不懂，或老師說數字不對 | [問卷調查法](method-survey.md) 6.3、6.4；[量化分析規劃與資料處理基礎](quant-analysis-basics.md) | 無 | AI 對結果的解讀，回你自己的輸出表逐項對 |
| 用 AI 寫了一段，老師說引用對不上 | [實例](ai-case-study.md)第四節、[引用的三步查核](tool-directory.md#十二工具幻覺的三步查核) | 提示詞 [3.1](prompts.md#31-文獻事實查核三步查核的第二步)，先確認那篇文獻存在 | 每個引用回原文確認作者真的這樣說 |
| 下個月口試 | [計畫書、口試與簡報](defense.md) | md-to-slides | 質詢清單的每一題都要能指回論文或文獻裡的位置 |
| 口試完拿到一堆修改意見 | [口試後修訂、典藏與結案](post-defense.md) | 無 | 修訂時改寫過的句子，引用要再回原文對一次 |

不確定自己在哪一站，用[AI 輔助研究工作流第五節](ai-workflow.md#五卡關診斷你站在哪個階段)的卡關診斷。

### 每個工具怎麼裝

用得到哪個就裝哪個，不用全部裝。

| 工具 | 怎麼裝 |
|---|---|
| [thesis-toolkit](https://github.com/wayhong0928/mis-thesis-skills) | 在 Claude Code 輸入 `/plugin marketplace add wayhong0928/mis-thesis-skills`，再輸入 `/plugin install thesis-toolkit@mis-thesis-skills`。網頁版和 Codex 的裝法見該 repo 的 README |
| [論文筆記庫範本](https://wayhong0928.github.io/thesis-notes-template/) | 從 GitHub 下載 ZIP 解壓縮，用 Obsidian 打開。有 Claude Code 或 Codex 的話，把範本的[安裝提示詞](https://github.com/wayhong0928/thesis-notes-template/blob/main/00_總覽/prompt.md#0-安裝與匯入只有-cli-版)貼給它，它會連 Zotero 一起裝。Codex、Mac 和從零安裝還沒測過 |
| [md-to-slides](https://wayhong0928.github.io/md-to-slides/) | 在網站選場合和主題，下載起手包，用 VS Code 打開 |
| [claude-workflow-template](https://wayhong0928.github.io/claude-workflow-template/) | 照它網站上的安裝步驟 |

### 每一步的細項

表裡把用得到的東西分成兩欄。只用網頁版 AI 的人看「網頁版」那一欄，把提示詞貼進對話就能用；開終端機的人兩欄都能用，SKILL 會自己啟動，提示詞照樣可以貼。「回原文核對」那一欄兩種人都要做。

「提示詞」指[AI 提示詞範本](prompts.md)的節，「筆記庫提示詞」指[論文筆記庫範本](thesis-notes-template.md)附的 [`prompt.md`](https://github.com/wayhong0928/thesis-notes-template/blob/main/00_總覽/prompt.md)，除了第 0 段安裝只有 CLI 版（給在終端機跑的 Claude Code、Codex 用），其餘都有網頁版和 CLI 版兩種寫法。

| # | 階段 | 網頁版 | Claude Code／Codex | 本站頁面 | 回原文核對 |
|---|---|---|---|---|---|
| 0 | 打地基，做一次就好 | [網頁版一小時上手](ai-quickstart.md)：開專案、貼專案指示、上傳三篇核心文獻 | [Claude Code／Codex 一小時上手](ai-quickstart-agent.md)：寫 `CLAUDE.md` 或 `AGENTS.md`、裝 thesis-toolkit | [學術倫理與 AI 揭露](ethics.md) | 指示裡的紅線就是後面每一站的標準：只依上傳的文獻回答、數字附出處、因果動詞配得上研究設計、不捏造引用 |
| 1 | 找方向 | 提示詞 [9.1](prompts.md#skill-lite-direction)、[1.1](prompts.md#11-環境掃描) | `research-direction-finding` | [從零開始](getting-started.md)第八節 | AI 提的方向要能指到真實存在的文獻，帶著那幾篇去跟指導教授談 |
| 2 | 稽核題目 | 提示詞 [9.2](prompts.md#skill-lite-audit)、[4.3](prompts.md#43-理論縫合診斷)；[一小時上手 6.2、6.3](ai-quickstart.md#62-請-ai-對你的研究問題提出反駁) | `research-question-audit`；範本的 `00_總覽/研究設計速查.md` | [研究問題、假說與研究架構](problem-design.md) | 缺口寫成「在這幾篇裡沒看到」，再到資料庫搜一次 |
| 3 | 找文獻 | 提示詞 [2.1](prompts.md#21-把模糊方向收斂成納入排除準則)、[2.2](prompts.md#22-檢索式產生與搜尋結果接力)、[3.1](prompts.md#31-文獻事實查核三步查核的第二步)；Consensus、Elicit 網頁版 | Consensus、Elicit 的 MCP（讓 AI 工具直接連上搜尋服務），加入指令見[Claude Code／Codex 一小時上手第七節](ai-quickstart-agent.md#七選用接上-consensuselicitperplexity) | [怎麼找、怎麼讀、怎麼選題目](finding-reading.md)、[AI 學術研究工具指南](tool-directory.md) | 每篇先確認文獻存在，再下載原文；搜尋工具給的摘要不能當原文引用 |
| 4 | 讀文獻與寫筆記 | 提示詞 [3.2](prompts.md#32-文獻矩陣)、[3.4](prompts.md#34-單篇論文導讀先自己讀再讓-ai-考你)；[一小時上手第五節](ai-quickstart.md#五文獻筆記模板)的筆記模板；筆記庫提示詞第 2、3 段 | 筆記庫提示詞第 2、3 段，加上範本的三種文獻筆記模板、`文獻筆記填寫規則.md`、`文獻矩陣.base` | [文獻回顧與批判性思考](literature.md)、[文獻管理與知識庫](tools-knowledge.md)、[論文筆記庫範本](thesis-notes-template.md) | 數字、頁碼、構念名稱回 PDF 逐項打勾；第 3 段的核對要開新對話 |
| 5 | 構念整理與假說推演 | [一小時上手 6.1](ai-quickstart.md#61-用三篇核心文獻整理構念定義表) 的構念定義表；筆記庫提示詞第 4、5 段 | 筆記庫提示詞第 4 段收料進構念卡、第 5 段推演卡健檢，模板是 `07_模板/02_變數.md`、`07_模板/05_假設推演.md` | [研究問題、假說與研究架構](problem-design.md) | 隨機點幾個 `[[citekey]]` 回筆記，看那句話是不是真的在裡面 |
| 6 | 選方法、設計問卷 | 提示詞 [5.1](prompts.md#51-方法選擇的壓力測試)、[5.2](prompts.md#52-操作型定義檢查) | 範本的 `07_模板/06_方法.md`（方法）、`07_模板/02_變數.md`（量表來源與題項） | [方法論選擇地圖](methodology.md)、[問卷調查法](method-survey.md) | 操作型定義和量表題項回原始論文核對，不用 AI 轉述的版本 |
| 7 | 統計分析 | 提示詞 [5.3](prompts.md#53-結果詮釋的自我挑戰) | 無 | [量化分析規劃與資料處理基礎](quant-analysis-basics.md) | AI 對結果的解讀，回你自己的輸出表逐項對 |
| 8 | 寫章節 | 提示詞 [4.1](prompts.md#41-邏輯斷鏈檢查研究教練角色)、[9.3](prompts.md#skill-lite-writing)、[6.1](prompts.md#61-去-ai-感自檢)、[6.2](prompts.md#62-送達測試) | 同左邊的提示詞；範本的 `04_論文草稿`（只有說明檔） | [論文架構與各章寫作要領](writing.md)、[學術中文寫作紀律](style.md) | 橫斷面資料不寫「導致」這類動詞；每個引用回原文確認作者真的這樣說 |
| 9 | 計畫書、口試、簡報 | 提示詞 [6.3](prompts.md#63-摘要要素檢核)、[6.4](prompts.md#64-簡報結構檢查)、[4.2](prompts.md#42-魔鬼代言人)、[9.2](prompts.md#skill-lite-audit)；做投影片用 [md-to-slides](https://wayhong0928.github.io/md-to-slides/) | `research-question-audit`，問它「口委會問什麼」，它會列出質詢清單；投影片同左 | [計畫書、口試與簡報](defense.md)、[學術倫理與 AI 揭露](ethics.md) | AI 揭露照系所和指導教授的規定寫；質詢清單的每一題都要能指回論文或文獻裡的位置 |
| 跨 | 長專案接力、派工、獨立驗收 | 無 | [claude-workflow-template](https://wayhong0928.github.io/claude-workflow-template/) | 寫在它自己的網站 | 做的人不驗收自己做的東西 |

第 2 到第 5 列會來回跑好幾輪。研究問題、構念與假說定案時，[先存一份凍結點](problem-design.md#42-定案時存一份凍結點)。

### 筆記庫怎麼接上 Zotero 和 Claude Code

第 4、5 列用的筆記庫範本，由三個工具分工：

| 工具 | 管什麼 |
|---|---|
| Zotero 加 Better BibTeX | 文獻清單、PDF、每篇文獻的 citekey（引用鍵，例如 `Davis1989`） |
| Obsidian | 筆記庫。文獻筆記的檔名就是 citekey，筆記之間用連結串起來 |
| Claude Code 或 Codex | 用 citekey 向 Better BibTeX 查出 PDF 在哪裡，讀完全文，照填寫規則寫進 `03_文獻筆記/` |

三邊靠 citekey 對上，所以 citekey 公式要在寫第一份筆記之前設好，定了就不改。照下面的順序做：

1. 裝工具、下載範本：用[筆記庫提示詞第 0 段](https://github.com/wayhong0928/thesis-notes-template/blob/main/00_總覽/prompt.md#0-安裝與匯入只有-cli-版)。
2. 設 citekey：看範本 README 的[第一週清單](https://github.com/wayhong0928/thesis-notes-template#第一週清單)和「Zotero 怎麼接」。中文作者姓名與日期格式的細節見[文獻管理與知識庫](tools-knowledge.md)第二節。
3. 寫筆記，再開新對話核對：用[第 2 段](https://github.com/wayhong0928/thesis-notes-template/blob/main/00_總覽/prompt.md#2-寫文獻筆記)和[第 3 段](https://github.com/wayhong0928/thesis-notes-template/blob/main/00_總覽/prompt.md#3-核對文獻筆記一定要開新對話)。寫的那個對話看不出自己的錯，所以核對一定換新對話。你自己再回 PDF 看過，才把 `verified` 填上日期。
4. 累積幾張筆記之後往上整理：用[第 4 段](https://github.com/wayhong0928/thesis-notes-template/blob/main/00_總覽/prompt.md#4-收料進構念卡)收進構念卡，用[第 5 段](https://github.com/wayhong0928/thesis-notes-template/blob/main/00_總覽/prompt.md#5-推演卡健檢)檢查推演卡。

每一段實際測過哪些，寫在[範本說明頁第六節](thesis-notes-template.md#六這些提示詞測過哪些)。

### 用狀態欄追蹤讀到哪

筆記範本的每份文獻筆記，最上方的欄位區（frontmatter）都有 `status` 欄（🌱 剛建立、🌿 充實中、🌳 可直接寫進論文），`文獻矩陣.base` 把它顯示成「狀態」欄。所以讀文獻時可以這樣追蹤進度：

1. 建筆記時先標 🌱，讀完全文、筆記能撐起論文某一句話時才改成 🌳。
2. 在 `文獻矩陣.base` 依狀態排序，看哪些還沒讀完。
3. 下一篇讀哪篇，從已讀筆記的「值得追讀的參考文獻」那一節挑，回原文核對過就填 `verified` 日期（這是建議做法）。

前兩點是範本本來就有的欄位和表格。第 3 點是站主的建議，範本沒有把它寫成固定流程。

---

## 二、限制：哪些事不能交給 AI

這套流程能幫你找文獻、整理筆記、核對數字、檢查邏輯和文字，但每篇要寫進論文的文獻，最好自己讀過。AI 寫的筆記照樣會漏東西，也會把原文沒有的話寫進去；你沒讀過原文，就看不出哪裡漏了、哪裡錯了。論文裡每一句話由你負責，口試時被問到的也是你。

第一節兩張表裡的「回原文核對」，意思是 AI 給的東西要回 PDF 或原始資料對過才算數。站主寫論文時靠這一步抓到的錯，列在[實例](ai-case-study.md#四ai-在論文裡犯過的錯)第四節。統計判準與格式慣例依領域和系所而不同，以系所規定和指導教授意見為準。學術倫理與 AI 揭露怎麼寫，見[學術倫理與 AI 揭露](ethics.md)。

---

## 三、怎麼取得新版

| 資源 | 更新方式 |
|---|---|
| 本站 | 沒有訂閱機制，各頁改了什麼寫在[關於本站](about.md)的更新紀錄，需要時回來看 |
| thesis-toolkit | 在終端機跑 `claude plugin marketplace update mis-thesis-skills` 和 `claude plugin update thesis-toolkit@mis-thesis-skills`；或在 Claude Code 輸入 `/plugin`，到 Marketplaces 分頁選 `mis-thesis-skills`，開啟 Enable auto-update。更新後關掉重開，或在正在用的對話輸入 `/reload-plugins`。Codex 是把 SKILL 資料夾複製到 `.agents/skills/` 或建捷徑（symlink），複製的要下載新版再複製一次，建捷徑的更新它指向的那份就好。各版改了什麼見該 repo 的 [CHANGELOG](https://github.com/wayhong0928/mis-thesis-skills/blob/main/plugins/thesis-toolkit/CHANGELOG.md) |
| thesis-notes-template | 只換 README「[怎麼更新](https://github.com/wayhong0928/thesis-notes-template#怎麼更新)」列的六項。`00_總覽/術語表.md` 和 `00_總覽/研究設計速查.md` 是你填過的，不要覆蓋；`01_理論` 到 `06_方法` 裡其他的檔案是你的筆記，也不要動。不要把整包新版蓋過去 |
| claude-workflow-template | 照它 README 寫的更新方式 |

換 `07_模板/` 之前，如果你自己改過模板，先把改過的檔案另存一份再換，換完再把想留的改動補回去。舊筆記不用重寫，缺的欄位照新模板補上就好。
