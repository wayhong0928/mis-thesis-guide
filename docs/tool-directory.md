# AI 學術研究工具指南

> 依研究階段分類的工具清單。重點不是「有哪些工具」，而是「哪一段流程值得交給工具，哪一段不能」。

!!! warning "先讀這段再看清單"
    這份清單只描述工具**能做什麼**，不代表你**被允許用它做什麼**。實際能否使用、使用到什麼程度與如何揭露，會因系所、指導教授、研究倫理審查與投稿單位而異，請逐一確認適用規範。

    另外：**所有工具的功能、涵蓋範圍與收費方案都會變。** 本頁的數字是 2026 年 9 月查詢官方網站當時的說法，使用前請自行到官網確認現況。

---

## 一、怎麼用這份清單

### 1.1 三個層級，責任不同

| 層級 | 工具做什麼 | 你必須做什麼 |
|---|---|---|
| **索引層**（找得到） | 幫你找到論文的存在 | 判斷相關性 |
| **理解層**（讀得懂） | 摘要、翻譯、問答、視覺化 | **開原文確認它沒有講錯** |
| **判斷層**（用得對） | 工具不能代替判斷 | 全部由你負責 |

愈往下，工具能幫的愈少，你要負的責任愈大。這條線就是本站反覆講的那句話：**AI 處理資訊密集但低判斷含量的工作。**

### 1.2 選工具的五個問題

不要用 GitHub 星數選工具，先問這五題：

| 問題 | 為什麼要問 |
|---|---|
| 它覆蓋研究流程的哪一段？ | 決定它能省多少事，也決定風險在哪 |
| 它的引用驗證機制是什麼？ | 沒有驗證機制的文獻工具，會把編造的引用直接帶進論文 |
| 你可以在哪裡介入？ | 沒有介入點，等於把判斷權交出去 |
| 資料會送到哪裡？ | 涉及受訪者資料或未公開文件時，這是資安與倫理問題 |
| 授權條款允許什麼用途？ | 部分專案是非商業授權，用之前先確認 |

### 1.3 通用資料治理核對框

- [ ] **隱私**：上傳前已移除可識別個人或機構的資訊，且資料處理符合知情同意與倫理審查。
- [ ] **保存**：已確認服務是否保留輸入、保留多久，以及能否刪除；敏感資料另依研究計畫保存。
- [ ] **授權**：已確認輸入材料與輸出內容的使用條款，不上傳未獲授權的全文或資料。
- [ ] **匯出**：已實際測試原始資料、書目、註記與分析紀錄能否用可讀格式匯出。

### 1.4 一條不能妥協的紀律

> **凡是要寫進論文的引用，都必須自己開過原文。**

工具告訴你「這篇文獻存在」，跟「這篇文獻真的說了那句話」，是兩件事。[口試委員可能隨機抽問你引用的文獻內容](literature.md)。

### 1.5 全自動研究工具放在哪一段

給一個問題就自己搜尋、閱讀、寫成長篇報告的工具（英文常叫 deep research 或 auto research），例如 ChatGPT、Claude、Gemini 的深度研究模式，或開源的 gpt-researcher、STORM。它們適合用在題目探索階段，幫你快速看一遍這個領域有哪些東西。報告引用的來源要自己逐條核對，報告的深度也不夠拿來建構理論。STORM 以英文為主，對中文文獻幫助有限。

它們多半假設研究問題已經定了，直接從搜尋開始。問題怎麼訂、範圍怎麼收、一百篇裡哪一篇的理論適合你的情境，還是要你自己判斷。進到建立架構和討論結果的階段，就換回你主導、AI 幫忙查核的做法：

| | AI 當副駕駛 | AI 當自動駕駛 |
|---|---|---|
| 怎麼運作 | 你決定問題和架構，AI 處理你指定的一段 | 輸入一個問題，AI 自己跑完並交出報告 |
| 主要防的錯 | 編造的研究框架或理論脈絡，靠你在設計問題和審稿時抓 | 捏造的數據或文獻，靠多來源比對和原文引用抓 |
| 用在學位論文 | 各階段都可以 | 只用在前段蒐集資料，引用逐條回原文查 |

研究資料敏感、不能送到外部服務的話，可以看 [local-deep-research](https://github.com/LearningCircuit/local-deep-research)，它能接在自己電腦上跑的語言模型，但電腦要夠力，設定也比較麻煩。模型在自己電腦上跑，網路搜尋的關鍵字還是會送到搜尋引擎，所以受訪者資料不要寫進問題裡。需要邊查資料邊跑分析程式的，可以看 [DeerFlow](https://github.com/bytedance/deer-flow)，要自己架設並設定模型，接雲端模型的話，資料一樣會送出去。

標榜十分鐘寫出兩萬字草稿的工具，對學位論文是警訊。寫得愈快，你要回頭查核的東西愈多。改寫工具和「降 AI 感」工具能不能用，見[學術倫理與 AI 揭露 6.1](ethics.md#61-降-ai-感工具能不能用)。

---

## 二、階段一：題目探索與環境掃描

目標是**建立領域地圖**，不是找到定稿的文獻清單。這個階段容許「寬而淺」。

| 工具 | 定位 | 適合用在 | 注意 |
|---|---|---|---|
| **Perplexity**（[perplexity.ai](https://www.perplexity.ai/)） | 帶引用的網路搜尋 | 快速摸清一個陌生名詞的輪廓 | 來源包含大量非學術網頁 |
| **ChatGPT / Claude / Gemini 的深度研究模式** | 多輪搜尋後產出長篇報告 | 環境掃描、跨領域術語橋接 | 引用必須逐條查核 |
| **Elicit**（[elicit.com](https://elicit.com/)） | 學術論文的 AI 研究助理 | 從研究問題直接找出相關實證研究 | 見下節 |
| **Consensus**（[consensus.app](https://consensus.app/)） | 針對「某個主張是否成立」的學術搜尋 | 快速看某個因果主張的文獻分布 | 「多數研究支持」不等於「成立」 |

!!! tip "這個階段的正確心態"
    你要的是**版圖**，不是答案。一個動不動就丟給你上百條文獻的報告，初看豐富，實則會讓你淹沒在資訊洪流裡。
    先寫好[納入與排除準則](ai-workflow.md)，再啟動任何工具。

---

## 三、階段二：文獻檢索與發現

### 3.1 基礎檢索

| 工具 | 特性 | 為什麼你需要它 |
|---|---|---|
| **Google Scholar**（[scholar.google.com](https://scholar.google.com/)） | 涵蓋最廣，含灰色文獻與碩博士論文 | 引文追蹤（"被引用次數"）與 Alert 功能 |
| **Semantic Scholar**（[semanticscholar.org](https://www.semanticscholar.org/)） | Allen Institute for AI（AI2）維運的免費學術搜尋引擎，索引超過 2 億篇論文 | 提供 TLDR 摘要、引文脈絡、Semantic Reader、開放 API 與 S2ORC 語料庫 |
| **OpenAlex**（[openalex.org](https://openalex.org/)） | 免費開放的著作資料庫，收錄超過 2 億筆著作紀錄，資料完全開放且可查 API | 沒有校方帳號權限時，作為 Scopus／Web of Science 的免費替代或補充；也可用來核對兩邊資料庫的收錄差異 |
| **Scopus**（[scopus.com](https://www.scopus.com/)） / **Web of Science**（[clarivate.com](https://clarivate.com/academia-government/scientific-and-academic-research/research-discovery-and-referencing/web-of-science/)） | 商業資料庫，收錄經篩選 | 期刊分級、JCR/SJR 影響指標、系統性回顧的標準來源 |
| **SSRN**（[ssrn.com](https://www.ssrn.com/)） | 經濟、財金、法律、管理領域的工作論文（working paper）預印本平台 | 找最新、尚未正式發表的實證研究；財金／消費者行為取向的題目（例如信用卡、支付、消費者切換行為）尤其容易在這裡找到比期刊版更早的版本——**注意是預印本，未經同儕審查，引用時要標明並謹慎使用** |
| **華藝線上圖書館（airiti Library）**（[airitilibrary.com](https://www.airitilibrary.com/)） | 中文期刊與論文 | 中文文獻不可繞過的一站 |
| **臺灣博碩士論文知識加值系統**（[ndltd.ncl.edu.tw](https://ndltd.ncl.edu.tw/)） | 全台碩博士論文 | 看同領域學長姊怎麼做、抓研究缺口 |

### 3.2 AI 輔助檢索

**Elicit**（[elicit.com](https://elicit.com/)）

- 官網自述搜尋範圍超過 1.38 億篇學術論文與 54.5 萬筆臨床試驗
- 核心功能：Research Agent（跨來源蒐證並產出帶引用的報告、表格、圖表）、論文搜尋、系統性回顧的自動化篩選與**資料萃取**（把一批論文的樣本數、方法、結果抽成表格）
- 最有價值的用法：把「幫我找文獻」換成「幫我把這 30 篇的**研究設計欄位**抽成一張表」。這正是[文獻比較表](literature.md)的半自動版本
- 限制：抽取結果**必須逐格核對原文**；官網並未說明它不適用的情境

**Consensus**（[consensus.app](https://consensus.app/)）

- 定位是「科學研究的 AI 工作區」，2021 年創立，官網宣稱超過千萬名研究者、12,500 所以上大學使用
- 特色是把一個問句對應到一批實證研究，並呈現這些研究的立場分布
- **最大的誤用風險**：把「多數研究支持」當成「這件事成立」。研究數量不等於證據強度，而且發表偏誤（publication bias）會系統性地扭曲分布

**Undermind、Scite Assistant 等**

- 主打「深度搜尋」，用較長時間換較高的召回率
- 適合已經確定研究問題、要做窮盡式搜尋時；不適合題目還在漂移的階段

這一類工具都要你自己輸入檢索式、自己判讀回傳的清單。要把「請 AI 產檢索式 → 自己貼到工具跑 → 把結果貼回來請 AI 分類」串成固定流程，可套用[AI 提示詞範本的「檢索式產生與搜尋結果接力」](prompts.md#22-檢索式產生與搜尋結果接力)，該則附有「AI 並未實際搜尋、判斷只根據貼回去的文字」的誠實條款。

**接進 Claude Code（MCP）**

Consensus、Elicit、Perplexity 都有官方遠端 MCP，接上後可以在 Claude Code 對話裡直接搜尋。MCP 的概念與安裝方式見 [ai-agent-notes 的 MCP 專篇](https://wayhong0928.github.io/ai-agent-notes/pages/mcp.html)；以下指令語法依 [Claude Code 官方文件](https://code.claude.com/docs/en/mcp)。

- **Consensus**：`claude mcp add --transport http consensus https://mcp.consensus.app/mcp`。
  用 OAuth 登入 Consensus 帳號，第一次使用會自動開瀏覽器，也可以在 Claude Code 輸入 `/mcp` 授權。不登入也能試用，額度較低；免費帳號每月有 30 次 API 與 MCP 呼叫額度，不必先訂閱付費方案（2026-10 查詢）。見[官方 MCP 文件](https://docs.consensus.app/consensus-mcp)、[官方 README](https://github.com/Consensus-NLP/consensus-mcp)與[方案說明](https://help.consensus.app/en/articles/10087865-subscription-plans)。
- **Elicit**：`claude mcp add --transport http elicit https://elicit.com/api/mcp`。
  加入後輸入 `/mcp`，選 `elicit` 再按 Authenticate，用 Elicit 帳號登入授權。MCP 與 API 都要 Pro 以上付費方案，Basic／Plus 不能用（2026-10 查詢）。見[官方 MCP 範例](https://github.com/elicit/api-examples/tree/main/integrations/mcp)與[官方 API 文件](https://docs.elicit.com/#mcp-server)。
- **Perplexity**：`claude mcp add --transport http perplexity https://api.perplexity.ai/mcp`。
  加入後輸入 `/mcp` 登入 Perplexity 帳號，帳號必須是能支付 API 費用的組織管理員。也可改用 API key，在加入指令末加上 `--header "Authorization: Bearer YOUR_API_KEY"`（以自己的 key 取代佔位文字）。MCP 按 API 用量計費，例如標準 Search API 每 1,000 次請求 US$5，其他工具另依 API 價目計費（2026-10 查詢）。見[官方 MCP 文件](https://docs.perplexity.ai/docs/getting-started/integrations/mcp-server)與[API 價目](https://docs.perplexity.ai/docs/getting-started/pricing)。

本頁的題目探索與基本文獻搜尋，先用三家的免費網頁版即可（2026-10 查詢；見 [Consensus](https://help.consensus.app/en/articles/10087865-subscription-plans)、[Elicit](https://elicit.com/pricing)、[Perplexity](https://www.perplexity.ai/help-center/en/articles/11187416-which-perplexity-subscription-plan-is-right-for-you) 官方方案說明）。如果你目前沒有付費，不必為了 MCP 去升級。接上後查到的結果，一樣要照本頁「工具幻覺的三步查核」核對。

---

## 四、階段三：引文網絡與研究地圖

這一類工具解決一個具體問題：**你怎麼知道自己漏了什麼？**

| 工具 | 做什麼 | 適合的時機 |
|---|---|---|
| **Connected Papers**（[connectedpapers.com](https://www.connectedpapers.com/)） | 從一篇種子論文生成相似度圖譜，視覺化呈現該主題的論文群落 | 剛進入一個新主題，想快速看見「有哪些聚落」 |
| **ResearchRabbit**（[researchrabbit.ai](https://www.researchrabbit.ai/)） | 引文網絡視覺化 + Collections + 推薦引擎；官網稱可存取超過 3.1 億篇論文，可與參考文獻管理工具連動、追蹤新論文 | 需要**持續**維護一個文獻集合、並收到新文獻通知 |
| **Litmaps**（[litmaps.com](https://www.litmaps.com/)） | 以種子文獻為中心建立地圖並持續監看新增文獻 | 論文寫作期間避免遺漏最新研究 |
| **Inciteful**（[incitefulmed.com](https://incitefulmed.com/academic/)） | 建立論文網絡並找出關鍵節點 | 想找出領域內的「必讀經典」 |
| **Open Knowledge Maps**（[openknowledgemaps.org](https://openknowledgemaps.org/)） | 依主題把搜尋結果分群成知識地圖 | 主題還很寬、需要先分群 |
| **VOSviewer**（[vosviewer.com](https://www.vosviewer.com/)） / **CiteSpace** | 書目計量（bibliometrics）分析與視覺化 | 要做**書目計量研究**本身，或想在文獻探討放一張正式的共被引圖 |

!!! note "視覺化圖不是文獻回顧"
    這些圖能告訴你「哪些論文彼此相關」，不能告訴你「哪一篇的理論框架適合我」。
    圖是**搜尋的輔助**，判斷仍然要靠[讀論文](literature.md)。
    另外，這類工具通常建立在特定的引文資料庫上，冷門主題或非英文文獻的覆蓋率會明顯偏低。

---

## 五、階段四：引用脈絡與證據品質

找到文獻之後，下一個問題是：**這篇後來有沒有被推翻？**

**scite**（[scite.ai](https://scite.ai/)）

- 核心是 **Smart Citations**：不只算「被引用幾次」，而是判斷後續研究**怎麼引用**它
- 三種分類：
  - **Supporting（支持）**：後續研究證實該論文的發現
  - **Contrasting（對照／質疑）**：後續研究提出相反或質疑的證據
  - **Mentioning（提及）**：提及但未直接支持或質疑
- 官網數據：索引超過 16 億筆引用陳述、3.17 億篇全文文章，與 35 家以上出版商有直接授權
- **對碩論最有用的一個動作**：把你打算當作理論基礎的那幾篇經典論文丟進去，看看有沒有大量 Contrasting。有的話，那就是你[文獻矛盾切入點](literature.md)的候選

**其他品質檢查**

- **Retraction Watch / 期刊的 retraction 公告**：確認你引用的論文沒有被撤稿
- **期刊本身的分級**：JCR、SJR、以及所屬領域公認的期刊清單（資管領域常參考 AIS Senior Scholars' Basket）
- **預印本的處理**：arXiv、SSRN 上的預印本**未經同儕審查**，引用時要標明並謹慎使用

---

## 六、階段五：閱讀與理解

| 工具 | 做什麼 | 風險 |
|---|---|---|
| **Gemini Notebook**（原 NotebookLM，Google 於 2026 年 7 月改名）（[notebook.google](https://notebook.google/)） | 只根據你**上傳的來源**回答並附出處，可產生摘要、大綱、問答 | 仍會誤讀；出處要點開確認 |
| **SciSpace**（[scispace.com](https://scispace.com/)） | PDF 逐段解釋、名詞解釋、跨論文比較 | 摘要可能抹平原文的限制條件 |
| **ChatPDF**（[chatpdf.com](https://www.chatpdf.com/)） / **Humata**（[humata.ai](https://www.humata.ai/)） | 針對單一 PDF 的問答 | 同上 |
| **Scholarcy**（[scholarcy.com](https://www.scholarcy.com/)） | 自動生成論文摘要卡片與關鍵詞 | 摘要卡不能取代閱讀 |
| **Semantic Reader**（[semanticscholar.org/product/semantic-reader](https://www.semanticscholar.org/product/semantic-reader)） | 在閱讀介面中內嵌引文脈絡 | — |

!!! danger "摘要工具最危險的地方，不是它講錯，而是它講對但講不完"
    AI 摘要傾向保留「結論」而丟掉「條件」。一篇論文寫「在 A 條件下、以 B 樣本、用 C 方法，X 正向預測 Y」，摘要常常只剩「X 正向預測 Y」。
    把那句話直接寫進文獻探討，就會扭曲原作者的主張範圍。這正是[主張強度與證據強度匹配](style.md)那一節要防止的問題。

**限定來源型工具（如 Gemini Notebook）的一個優勢**：它只根據你給的來源回答，因此主要風險會轉為誤讀既有文獻。原文就在手上，研究者較容易逐項核對。

---

## 七、階段六：系統性文獻回顧

如果你的研究本身就是系統性文獻回顧（SLR）或 scoping review，這一組是專業工具。

| 工具 | 定位 | 特性 |
|---|---|---|
| **Rayyan**（[rayyan.ai](https://www.rayyan.ai/)） | 證據合成平台 | 完整流程：匯入 → 協作者分工 → 去重 → 題目摘要篩選 → 全文篩選與**衝突解決** → 資料萃取 → 偏誤風險評估 → 產出 PRISMA 流程圖；有免費方案 |
| **Covidence**（[covidence.org](https://www.covidence.org/)） | 同類商業平台 | 醫學領域常見，多半由機構訂閱 |
| **ASReview**（[asreview.nl](https://asreview.nl/)） | **開源**，由荷蘭 Utrecht 大學協調 | 以 **active learning** 加速標題與摘要篩選；官網稱可減少高達 95% 的篩選工作量，強調程式碼可驗證、使用者完全掌握資料與決策 |
| **PRISMA**（[prisma-statement.org](https://www.prisma-statement.org/)） | 不是工具，是**報告準則** | SLR 論文的標準骨架與流程圖規範 |

!!! warning "active learning 加速的是排序，不是決策"
    ASReview 這類工具的做法是：你標記幾篇之後，它把「最可能相關」的排到前面，讓你更早看完該看的。
    但**排序不是判斷**。納入／排除的準則要你自己定，邊界個案要你自己決定，而且必須記錄下來寫進論文。工具只是改變閱讀順序。

---

## 八、階段七：文獻管理與知識累積

多數 AI 研究工具輸出的是**一次性報告**，不會幫你累積資產。這一段要靠自己：軟體選擇（Zotero／EndNote、Obsidian／Notion）、文獻筆記該有哪些欄位、資料夾與備份規劃，整理在[文獻管理與知識庫](tools-knowledge.md)。

---

## 九、階段八：資料分析

| 類型 | 工具 | 備註 |
|---|---|---|
| 量化・SEM | **SmartPLS**（[smartpls.com](https://www.smartpls.com/)）（PLS-SEM）、**AMOS**（[ibm.com](https://www.ibm.com/products/structural-equation-modeling-sem)） / **LISREL**（[ssilive.com/lisrel](https://ssilive.com/lisrel)） / **Mplus**（[statmodel.com](https://www.statmodel.com/)）（CB-SEM） | 選哪個要有[方法論依據](method-survey.md)，不是因為好操作 |
| 量化・一般統計 | **SPSS**（[ibm.com](https://www.ibm.com/products/spss-statistics)）、**JASP**（[jasp-stats.org](https://jasp-stats.org/)）、**jamovi**（[jamovi.org](https://www.jamovi.org/)）、**R**（[r-project.org](https://www.r-project.org/)）、**Python**（[python.org](https://www.python.org/)）**(statsmodels / scipy)** | JASP 與 jamovi 免費且介面友善，適合碩論 |
| 質性 | **NVivo**（[lumivero.com/products/nvivo](https://lumivero.com/products/nvivo/)）、**ATLAS.ti**（[atlasti.com](https://atlasti.com/)）、**MAXQDA**（[maxqda.com](https://www.maxqda.com/)）、**Taguette**（[taguette.org](https://www.taguette.org/)）（開源免費） | 編碼架構仍須研究者建立 |
| 機器學習 | **scikit-learn**（[scikit-learn.org](https://scikit-learn.org/)）、**PyTorch**（[pytorch.org](https://pytorch.org/)）、**Weka**（[ml.cms.waikato.ac.nz/weka](https://ml.cms.waikato.ac.nz/weka/)） | 見[演算法與資料分析](method-data.md) |
| 檢力分析 | **G\*Power**（[gpower.hhu.de](https://www.gpower.hhu.de/)） | 免費；實驗法應事前使用 |
| 程式環境・筆記本 | **Jupyter**（[jupyter.org](https://jupyter.org/)）（JupyterLab／Jupyter Notebook） | 開源免費。同一份筆記本保存程式碼、說明文字與執行結果，官網說明支援 Python、R 等 40 多種語言。筆記本會連同輸出一起存檔，分享或上傳前先清掉含受訪者資料的輸出 |
| 程式環境・R | **RStudio**（[posit.co](https://posit.co/products/open-source/rstudio/)） | R 的整合開發環境，由 Posit（前身為 RStudio, PBC）開發。開源版免費；付費的 RStudio Desktop Pro 差在商業授權與技術支援。另可付費加購 Posit AI，它會讀取你載入的變數與資料框，處理研究資料前先對照[資料治理核對框](#13-通用資料治理核對框) |
| 資料視覺化 | **Tableau Public**（[public.tableau.com](https://public.tableau.com/)） | 免費，但**發布到 Tableau Public 的作品與資料不是私人的，任何人都能檢視，也能下載活頁簿與資料來源**。未公開的研究資料、受訪者資料不能發布到這裡。官方說明另有免費的 Tableau Desktop Public Edition 可把活頁簿存在本機，但它僅限非商業用途；要連線 Tableau Cloud／Server 發布與分享內容，則需付費授權 |

*程式環境與資料視覺化三列於 2026-09-25 查證官方網站。*

!!! tip "AI 在這一段最實際的用途是寫程式碼"
    AI 可以協助起草 R 或 Python 分析程式碼，**但你必須看得懂每一行，而且能解釋分析邏輯**。
    看不懂就跑，等於把整章結果建立在你無法防守的基礎上。

---

## 十、階段九：寫作與語言

| 工具 | 用途 | 界線 |
|---|---|---|
| **Writefull**（[writefull.com](https://www.writefull.com/)） / **Paperpal**（[paperpal.com](https://paperpal.com/)） / **Trinka**（[trinka.ai](https://www.trinka.ai/)） | 學術英文的文法與用語修飾 | 屬語言協助；是否允許及如何揭露依投稿單位政策確認 |
| **Grammarly**（[grammarly.com](https://www.grammarly.com/)） | 一般英文文法檢查 | 同上 |
| **DeepL**（[deepl.com](https://www.deepl.com/)） | 翻譯 | 翻完必須自己逐句校對，術語尤其危險 |
| **QuillBot**（[quillbot.com](https://quillbot.com/)） | 英文改寫（paraphrasing） | 免費版每次可改寫的字數與可用模式有限，付費版放寬字數並開放更多模式（依[官方說明中心](https://help.quillbot.com/hc/en-us/articles/35855733045143-What-is-the-difference-between-free-and-Premium-in-the-Quillbot-Paraphraser)，2026-09-25 查證）。**用它改寫自己的文字，多數學校與期刊要求揭露 AI 使用；拿它改寫別人的文字，即使換了措辭仍然算抄襲。** 揭露寫法見[學術倫理與 AI 揭露](ethics.md#四怎麼寫-ai-揭露聲明)；未公開的研究資料不要貼上 |
| **Overleaf**（[overleaf.com](https://www.overleaf.com/)） / **LaTeX**（[latex-project.org](https://www.latex-project.org/)） | 排版（理工與部分期刊要求） | — |
| **Word 樣式與交互參照** | 中文碩論的主流 | 目次、圖表編號、交互參照都用內建功能做，不要手打 |

**中文寫作的關鍵風險**在別的地方：AI 生成的繁體中文極易混入大陸用語，而這是口試委員與審稿人最容易挑出來的。對照表與 grep 指令在[學術中文寫作紀律](style.md)。

---

## 十一、階段十：投稿與誠信

| 工具 | 用途 |
|---|---|
| **Turnitin**（[turnitin.com](https://www.turnitin.com/)） / **iThenticate**（[ithenticate.com](https://www.ithenticate.com/)） | 原創性比對；多數學校有校園授權 |
| **期刊選擇工具**（各出版社的 journal finder） | 用摘要比對合適的投稿標的 |
| **ORCID**（[orcid.org](https://orcid.org/)） | 研究者唯一識別碼，投稿與升等都會用到 |
| **各期刊的作者須知** | **最終權威**，包括 AI 使用政策 |

見[學術倫理與 AI 揭露](ethics.md)。

---

## 十二、工具幻覺的三步查核

不管用哪一個工具，只要它產出了引用，就跑這三步：

| 步驟 | 做什麼 |
|---|---|
| ① 資料提取 | 從產出文字中抽出所有引用（作者、年份、標題、期刊、DOI） |
| ② 存在性查核 | 用 Google Scholar／Semantic Scholar／DOI 解析確認它**真的存在**，並標示 ✅ 通過 / ⚠️ 資訊有誤 / ❌ 查無此文 |
| ③ 內容查核 | **開原文**，確認它真的說了那句話，而且條件與範圍一致 |

第二步可以自動化，**第三步不行**。

---

## 十三、一個最小可行組合

如果你不想一次學十個工具，這是負擔最小又足夠用的一組：

```
檢索      Google Scholar + Semantic Scholar + 華藝 + 臺灣博碩士論文網
補漏      Connected Papers 或 ResearchRabbit（挑一個就好）
品質      scite（只用在你的核心理論文獻上）
閱讀      Gemini Notebook（只餵自己下載的 PDF）
管理      Zotero + Obsidian
分析      JASP 或 SmartPLS（依方法）
寫作      系所規定的 Word 模板 + 本站的檢查清單
```

**先把這套跑順，再考慮加東西。** 工具數量與研究品質沒有正相關。

---

## 十四、Claude Code、Codex 這類代理型工具本身怎麼用

本頁只列研究用得到的工具。Claude Code、Codex 本身怎麼運作、怎麼設定，寫在另一個網站 [ai-agent-notes](https://wayhong0928.github.io/ai-agent-notes/)。那個站不再定期更新，最後一次查證是 2026-10-24，各頁頁首有查證日期。

| 想知道什麼 | 看這頁 |
|---|---|
| Claude 和 ChatGPT 各種介面差在哪、要不要付費 | [AI 介面比較總表](https://wayhong0928.github.io/ai-agent-notes/pages/tools-compare.html)、[免付費區](https://wayhong0928.github.io/ai-agent-notes/pages/free-tier.html)、[付費區](https://wayhong0928.github.io/ai-agent-notes/pages/paid-tier.html) |
| 代理型工具跟聊天機器人差在哪 | [AI Agent 怎麼運作](https://wayhong0928.github.io/ai-agent-notes/pages/agent-basics.html) |
| SKILL、Plugin、MCP、Subagent 各自做什麼 | [SKILL、Plugin、MCP 與 Subagent](https://wayhong0928.github.io/ai-agent-notes/pages/extensions.html) |
| 把常用的提示詞做成自己的 SKILL | [把教材做成 SKILL](https://wayhong0928.github.io/ai-agent-notes/pages/skill-build.html) |
| 工作交給 AI 之後，產出怎麼驗 | [把 AI 代理的工作環境設計得可靠](https://wayhong0928.github.io/ai-agent-notes/pages/harness.html) |
| Claude Code 和 Codex 怎麼分工 | [Claude Code + Codex 協作](https://wayhong0928.github.io/ai-agent-notes/pages/claude-codex.html) |

網路上有人說 Claude Code 只有 Team、Enterprise 方案能用，這是錯的，Pro 和 Max 方案就包含 Claude Code。

---

## 十五、本頁重點回顧

- 工具分三層：索引層（找得到）、理解層（讀得懂）、判斷層（用得對）。第三層工具做不到。
- 凡是要寫進論文的引用，**都必須自己開過原文**。
- Elicit 最有價值的用法是**資料萃取成表**，不是找文獻。
- Consensus 的最大誤用風險是把「多數研究支持」當成「成立」。
- scite 的 Supporting／Contrasting 分類，是找研究矛盾最快的入口。
- 摘要工具最危險的不是講錯，是**講對但丟掉條件**。
- SLR 工具（Rayyan、ASReview）加速的是排序與流程，不是納入排除的判斷。
- 文獻筆記一定要有一欄寫「對我的研究的用處」，一欄記錄查核過沒有。
- 工具數量與研究品質沒有正相關；先把最小組合跑順。

---

**來源說明**：本頁功能描述取自各工具官方網站，查詢時間為 2026 年 9 月。功能、涵蓋範圍與收費方案都會變動，使用前請自行確認。

**延伸**：[AI 輔助研究工作流](ai-workflow.md)｜[論文各階段用什麼](ai-thesis-stages.md)｜[學術倫理與 AI 揭露](ethics.md)
