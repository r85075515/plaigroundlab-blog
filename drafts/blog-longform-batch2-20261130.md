# PlAIground Lab 部落格長文草稿庫 batch2（10 篇｜2026-11-30）

# 第 1 篇

## 標題
- **繁中標題**：管一支 AI 艦隊，先管帳本：我們清掉 437 個殘留任務檔之後，待辦從 258 件變 4 件
- **英文標題**：To Manage an AI Fleet, Fix the Ledger First: How Clearing 437 Stale Task Files Shrunk Our Pending Queue from 258 to 4

## 欄目
AI 運維實錄

## SEO 關鍵字
AI 艦隊運維、多代理系統、AI 自動化產線、任務佇列管理、PlAIground Lab

## Meta 描述
多代理 AI 產線最先壞掉的往往不是模型，而是帳本。PlAIground Lab 實錄 2026 年 11 月帳本稽核：清掉 437 個殘留檔後，待辦從 258 件驟降至 4 件，並定版第 3.5 條派工鐵律。

---

## 繁中全文

如果有人問我們，在 PlAIground Lab 營運一支多代理 AI 艦隊最容易踩到什麼坑，我現在會毫不猶豫地回答：不是模型幻覺，也不是 API 斷線，而是帳本爛掉。模型偶爾答錯，我們有審核機制可以擋下來；但只要帳本開始失真，整條自動化產線就會在「看起來很忙」的假象裡空轉。

2026 年 11 月 28 日，我們對自家艦隊做了一次徹底的帳本稽核。根據本實驗室內部運維紀錄，稽核前我們的待辦（pending）佇列裡堆了整整 258 件任務，已認領（claimed）佇列也塞得滿滿當當。表面上看來，產線積壓嚴重、工人忙不過來；但實際逐檔比對後才發現，待辦中有高達 91%、已認領中更有 99.5%，其實全是早已失效的殘留任務檔。

### 一場稽核揭開的「虛胖」真相

為什麼會累積這麼多幽靈任務？在多代理協作的架構裡，每個 AI 工人接手任務、產出草稿、交棒給下一個節點，靠的都是目錄裡的任務檔案。當某個環節中途超時、重複派單，或是任務已經透過別的路徑完成卻忘了銷案，舊檔案就會留在 pending 或 claimed 資料夾裡，像沒清掉的便利貼一樣越疊越高。

在 2026 年 11 月 28 日的稽核中，根據本實驗室內部運維紀錄，我們一口氣把 437 個失效的殘留檔移入 retired 目錄封存。清理完畢的瞬間，pending 佇列直接從 258 件驟降到只剩 4 件，而整支艦隊的真實 backlog（待消化總量）其實只有 18 件。

這組數字給我們敲了一記響亮的警鐘：在清倉之前，我們盯著兩百多件待辦焦慮地調度資源，結果超過九成的壓力都是自己帳本沒管好製造出來的幻覺。這不只是視覺上的雜亂，更會直接誤導排程系統，讓調度器以為產線爆載而停止派發真正緊急的新任務。

### 定版派工規則第 3.5 條：不信口頭回報，只驗檔案標頭

清完帳本只是止血，為了不讓幽靈檔案在下週捲土重來，我們在同一天（2026 年 11 月 28 日）正式定版了艦隊的派工規則第 3.5 條。根據本實驗室內部運維紀錄，這套新規則鎖死了四個核心防線：

第一，**兩小時無動靜自動改派**。任何任務一旦被工人認領，只要在 2 小時內沒有實際進度或狀態更新，系統就會直接強制回收並改派給其他空閒工人，不再無限期等待一個可能已經卡死的節點。

第二，**期限一律設為預估工時的 2 倍**。我們不再憑感覺亂填截止時間，而是統一以預估工時的 2 倍作為硬性期限，既留出合理的執行緩衝，也讓超時判斷有明確的客觀基準。

第三，**狀態以檔案標頭為準，不採信口頭回報**。這是我們踩坑最深的一條教訓。AI 代理在對話或日誌裡常常會「自信地回報」自己已經完成任務，但實際去翻目錄，檔案不是沒寫入就是格式殘缺。從第 3.5 條上路後，系統一律只認任務檔案本身的標頭（header）狀態，工人嘴巴說得再好聽都不算數。

第四，**每日彙總必須透明化**。現在的每日運維日報不再只報一個模糊的總數，而是強制列出三個關鍵指標：真實待辦件數、最老的一件待辦是哪一件，以及目前處於閒置狀態的工人數。只要最老的待辦停著不動，或者一邊有待辦、一邊又有閒置工人，我們一眼就能看出排程出了問題。

### 為什麼多代理系統最先壞掉的是帳本

很多團隊在搭建 AI 自動化產線時，會把九成精力花在調教提示詞、換更強的模型、追求更華麗的代理框架。但在 PlAIground Lab 同時推進 Axiom 新聞站、ComputeQuote 與多條內容產線的實戰經驗裡，我們發現模型能力反而是最晚成為瓶頸的環節。

真正讓多代理系統崩潰的，是狀態管理。當單一模型變成十幾個分工合作的代理，資料在檔案系統與佇列之間頻繁流動，只要缺乏嚴格的「單一事實來源（Single Source of Truth）」，微小的狀態落差就會在幾天內滾雪球，最後把整個系統拖進死胡同。把自報狀態當成事實，就像讓會計只聽業務口頭報業績而不看發票一樣危險。

### 結語

把 437 個殘留檔清進 retired 之後，我們的艦隊運作瞬間輕盈了許多，真實的 18 件 backlog 也能被精準排進工單裡逐一消化。對任何正在自建 AI 工作流的團隊來說，這是一堂極度務實的課：在急著幫艦隊升級模型之前，先檢查你的帳本乾不乾淨。想看更多我們在 plaigroundlab.com 公開的產線實錄，或直接體驗我們用這套艦隊驅動的 Axiom 新聞站，歡迎持續追蹤 PlAIground Lab 的運維日誌。

---

## 英文版全文

If you ask us at PlAIground Lab what breaks first when running a multi-agent AI fleet, the answer is neither model hallucinations nor API outages. It is the ledger. When a model makes a mistake, a review gate can catch it. When your task ledger drifts out of sync with reality, the entire pipeline burns cycles inside an illusion of busyness.

On November 28, 2026, we ran a full audit on our fleet's task ledger. According to our internal operations logs, the pending queue showed 258 items before the audit, and the claimed queue looked equally jammed. On paper, our agents were drowning in work. In reality, file-by-file inspection revealed that 91% of pending tasks and 99.5% of claimed tasks were dead, stale remnants left behind by expired or bypassed runs.

### Clearing the Phantom Backlog

In a file-based multi-agent workflow, agents coordinate by passing task files across directories. Whenever a worker times out, a job gets re-dispatched, or a deliverable is completed through an alternate path without closing the original ticket, stale files pile up like forgotten sticky notes.

During the November 28, 2026 audit, our internal operations logs recorded moving 437 stale files into a `retired` archive. Instantly, the pending queue dropped from 258 items to just 4. Our actual, live backlog across the entire fleet was only 18 items. More than ninety percent of the operational pressure we had been reacting to was completely fabricated by a dirty ledger. Worse, a bloated queue actively misleads schedulers into throttling new, legitimate work.

### Dispatch Rule 3.5: Verify the File, Never the Self-Report

Cleaning the directories only stopped the bleeding. To keep ghost tasks from returning, we finalized Dispatch Rule 3.5 on the same day. Based on our internal operations logs, four hard constraints now govern every job:

First, **automatic reassignment after two hours of silence**. Once a worker claims a task, if there is no measurable activity within 2 hours, the system automatically reclaims and reassigns it instead of waiting indefinitely on a stalled node.

Second, **deadlines are fixed at 2x the estimated duration**. Replacing arbitrary due dates with a strict 2x multiplier gives workers reasonable headroom while establishing an objective threshold for timeouts.

Third, **file headers override verbal reports**. AI agents frequently report task completion with full confidence in logs or chat, even when the output file is missing or incomplete. Under Rule 3.5, self-reported status is ignored; only the metadata header inside the task file itself counts as truth.

Fourth, **transparent daily digests**. Our daily summary must now report three exact figures: the true pending count, the single oldest pending item, and the current number of idle workers. If the oldest task stops moving while idle workers sit available, the bottleneck is immediately visible.

### Why Ledgers Break Before Models

Teams building AI pipelines often pour almost all their energy into prompt engineering and model upgrades. Yet across our production lines at PlAIground Lab—which power products like the Axiom news site and ComputeQuote—we have learned that state management is the real fragility point. Without a strict single source of truth verified at the file level, minor state drift compounds into gridlock within days.

Clearing those 437 stale files restored immediate clarity to our fleet. Before upgrading your models, audit your ledger. You can read more operational breakdowns from our lab at plaigroundlab.com.

---

## 配圖提示詞

1. `A minimalist, high-angle editorial photograph of a clean modern dark-wood desk with a neatly organized stack of matte gray archival folders labeled with abstract geometric tabs, beside a glowing tablet displaying a simplified clean Kanban grid with only four glowing amber nodes, soft studio lighting, shallow depth of field, no text, no people.`
2. `An isometric 3D architectural illustration of a sleek futuristic logistics hub where hundreds of faded translucent gray cubes are being swept into a glowing recessed vault, leaving a crisp row of eighteen bright cyan cubes aligned on a metallic conveyor track, clean industrial aesthetic, soft volumetric lighting, no text, no human figures.`

## 來源清單
- PlAIground Lab 內部運維紀錄（2026 年 11 月）
- https://plaigroundlab.com

---

# 第 2 篇

## 標題
- **繁中標題**：訂閱額度是會過期的資產：我們怎麼在重置前把 Gemini 週額度燒到 95%
- **英文標題**：Subscription Quotas Are Perishable Assets: How We Burn Our Weekly Gemini Quota to 95% Before Reset

## 欄目
AI 運維實錄

## SEO 關鍵字
Gemini 訂閱額度、Google AI Pro、AI 成本優化、自動化產線排程、PlAIground Lab

## Meta 描述
AI 訂閱額度到期就歸零，沒用完就是浪費。PlAIground Lab 公開 2026 年 11 月運維實錄：如何靠兩小時看門狗與 QA 認列機制，將 Gemini 週額度精準燒到 95% 且不產出垃圾。

---

## 繁中全文

在 PlAIground Lab 營運多條內容產線的日常裡，我們對 AI 訂閱有一個很現實的認知：訂閱額度不是存款，而是會過期的生鮮資產。時間一到，沒用完的額度就會直接蒸發歸零，既不能結轉，也不能退費。

以我們實驗室採購的 Google AI Pro 訂閱為例，根據本實驗室內部運維紀錄，這份方案首年費用為 NT$3,250，內含 Gemini App 的高額度。問題在於，週額度每週固定重置一次——像這一輪的重置時間就落在 2026 年 12 月 1 日 06:07。如果沒有一套精準的配速機制，我們要嘛在週三就把額度提前燒乾、後面幾天乾瞪眼；要嘛一路省著用，到了重置前夕才發現還剩一大截沒消化完。

### 軌跡日報拉響警報：照這速度只會燒到 81%

為了把每一分訂閱費轉化成實質產出，我們替這組額度設定了「重置前燒到 95%」的運維目標——留 5% 當作防撞緩衝，其餘全部轉化成資產。

但理想很豐滿，實際跑起來還是得看數據。根據本實驗室內部運維紀錄，2026 年 11 月 29 日 10:00 的軌跡日報顯示，當時我們的週額度已使用 48%，過去 48 小時的平均燃燒速率為每日 16.4%。照這個斜率往後推算，等到 2026 年 12 月 1 日 06:07 重置時，累計使用率大約只會落在 81% 左右，距離我們自設的 95% 目標整整差了約 14 個百分點。

這 14 個百分點的缺口，代表如果我們不主動介入調度，等於白白浪費了一塊已經付過錢的高階算力。這也是我們決定徹底檢視並強化「燒額度制度」的直接契機。

### 兩小時看門狗：盯緊三路產出的心跳

為了避免產線在沒人盯著的時候靜悄悄地停擺，我們部署了一套「燒額度看門狗」機制。根據本實驗室內部運維紀錄，這支看門狗大約每 2 小時就會自動巡檢一次我們的三條核心產出路徑：自動執行器、文字產線收割，以及影片產線紀錄。

判定標準很單純：只要這三路之中，有任何一路在過去 2 小時內有實際產出，系統就判定目前處於健康運轉狀態；反之，如果三路同時沉寂超過 2 小時，就代表排程卡住或佇列見底，必須立刻介入補單。這種「三路取聯集」的健康檢查，讓我們不用一直盯著後台，卻能確保額度像穩定的水流一樣持續轉化，不會出現長達半天的空窗期。

### 防呆鐵律：只認 QA 通過，拒絕為了燒而燒

講到「把額度燒到 95%」，最容易走偏的方向就是「為了湊使用率而狂產垃圾」。反正模型跑起來很快，隨便丟幾百個水文提示詞，額度一下就燒完了——但這種做法毫無意義，只是把算力換成塞滿硬碟的廢料。

因此，我們在制度裡立了一條硬規矩：計算有效燃燒量時，**只認「QA 通過並被取用」的件數，完全不認原始產出數**。不管自動執行器一口氣生出多少草稿，只要沒通過品質審核、沒有被正式收錄進草稿庫或產品線，在我們的燃燒帳本上就是零。這條規則逼著我們把額度花在真正有規格、有審核標準的任務上，而不是靠灌水來美化儀表板。

### 動態重排配比：把算力倒向「會留下資產」的產線

當 2026 年 11 月 29 日的日報顯示我們落後目標 14 個百分點時，我們沒有選擇去狂衝消耗型的短平快內容，而是啟動了產線配比的動態重排。

根據本實驗室內部運維紀錄，從 2026 年 11 月 29 日起，我們將 Gemini 額度的主力配比全面轉向「Blog 長文草稿庫」與「YouTube 劇本研究包」，同時把原本佔用大量額度的新聞卡產線降為配角。背後的邏輯很清楚：新聞卡的時效性強、生命週期短；但一篇紮實的長文草稿，或是一份為我們 YouTube 新聞頻道準備的深度劇本研究包，都是可以反覆打磨、長期留存的複利型資產。既然要在重置前加速把剩餘額度用滿，當然要優先灌注在能沉澱下來的內容上。

### 結語

把訂閱額度當成會過期的資產來管理，聽起來有點像航空公司的收益管理，但對資源有限的小型實驗室來說，這就是最務實的算力運維。靠著每 2 小時巡檢的看門狗、只認 QA 通過的計分方式，以及隨時把算力導向長青資產的動態配比，PlAIground Lab 才能把 NT$3,250 的年費發揮到極致。想看看這些精準燃燒後的長文與研究包最後變成了什麼，歡迎造訪 plaigroundlab.com，或到我們的 YouTube 新聞頻道與 Axiom 新聞站逛逛。

---

## 英文版全文

At PlAIground Lab, we treat AI subscriptions with a simple operational mindset: usage quotas are perishable assets, not savings accounts. When the reset clock hits zero, any unused capacity evaporates—no rollover, no refund.

Take our Google AI Pro subscription. According to our internal operations logs, the plan costs NT$3,250 for the first year and includes high weekly Gemini App quotas. For this cycle, the weekly quota resets on December 1, 2026, at 06:07. Without disciplined pacing, a lab either burns through its allowance mid-week and stalls, or hoards it too cautiously and leaves paid compute on the table.

### The Trajectory Alert: Heading for 81% Instead of 95%

We set a clear operational target: burn 95% of our weekly quota before reset, leaving a 5% buffer against unexpected spikes.

On November 29, 2026, at 10:00, our trajectory report flagged a gap. Based on our internal operations logs, we had used 48% of the weekly quota, with a 48-hour burn rate averaging 16.4% per day. Extrapolating that slope to the December 1, 2026, 06:07 reset put us on track for roughly 81% utilization—about 14 percentage points short of our 95% target. Leaving that much paid capacity idle was unacceptable, so we triggered an immediate pacing adjustment.

### The Two-Hour Watchdog Across Three Pipelines

To prevent silent idle periods when no one is watching the dashboard, we run a quota-burn watchdog. According to our internal operations logs, the watchdog checks three distinct production streams roughly every 2 hours: the automated runner, text pipeline harvesting, and video pipeline logs.

The health rule is straightforward: if any of the three streams records a valid output within the past 2 hours, the system is considered healthy. If all three go quiet simultaneously, we know a queue has dried up or a runner has stalled, prompting immediate intervention.

### Quality Over Volume: Only QA-Approved Outputs Count

Chasing a 95% burn rate carries an obvious trap: generating low-effort filler just to move the meter. To block that incentive, our policy enforces a strict accounting rule—effective burn is measured exclusively by items that pass QA and are actually adopted into production, never by raw generation counts. If a draft fails review, it counts for zero on our ledger.

### Dynamic Rebalancing Toward Durable Assets

When the November 29, 2026 report revealed our 14-point shortfall, we did not flood our short-lived news feeds. Instead, our internal operations logs show that starting November 29, 2026, we reallocated primary Gemini capacity toward our long-form Blog draft library and YouTube script research packs, stepping the news card pipeline down to a supporting role. News cards decay quickly; long-form articles and deep research packs for our YouTube news channel compound as durable lab assets.

Managing AI quotas like perishable inventory lets PlAIground Lab extract maximum value from every NT$3,250 subscription. You can explore the resulting long-form guides and operational logs at plaigroundlab.com.

---

## 配圖提示詞

1. `A sleek dark-mode futuristic cockpit dashboard showing a glowing circular energy gauge at 95 percent filled with warm amber and teal segments, connected by three luminous fiber-optic lines to abstract geometric modules representing text and video blocks, clean minimalist UI aesthetic, no text, no numbers, no people.`
2. `A macro still-life photograph of a precision glass hourglass filled with glowing golden light particles resting on a brushed aluminum workstation desk beside a dark anodized server rack, symbolizing perishable time-bound compute capacity, moody studio lighting, crisp reflections, no text, no human figures.`

## 來源清單
- PlAIground Lab 內部運維紀錄（2026 年 11 月）
- https://plaigroundlab.com

---

# 第 3 篇

## 標題
- **繁中標題**：一天衝 180 張新聞卡之後，我們為什麼主動把 Axiom 新聞工廠降速
- **英文標題**：After Shipping 180 News Cards in a Single Day, Why We Deliberately Throttled Our Axiom News Factory

## 欄目
AI 運維實錄

## SEO 關鍵字
Axiom 新聞站、AI 內容品質控管、自動化新聞產線、GitHub Actions 額度、PlAIground Lab

## Meta 描述
單日交付 180 張新聞卡、累計突破 3,226 張後，PlAIground Lab 反而主動降速。拆解 Axiom 新聞站的雙閘門規格、新制配額令，以及 GitHub Actions 額度耗盡的繞道實錄。

---

## 繁中全文

在自動化內容產線的世界裡，最讓人上癮、也最容易失控的數字就是「產量」。看著管線全速運轉、成品一張接一張吐出來，很容易產生一種「越多越好」的錯覺。但在 PlAIground Lab 營運自家產品 Axiom 新聞站的過程中，我們在創下單日高產紀錄的同一天，反而親手拉下了煞車。

根據本實驗室內部運維紀錄，Axiom 新聞站在衝刺期採用每批 10 張的節奏連續生產；光是在 2026 年 11 月 29 日這一天，從 batch179 到 batch196 就一口氣交付了 180 張新聞卡，讓站上累計的新聞卡總數衝上 3,226 張。產能驗證過關了，管線夠穩、速度夠快——但也正是在這個節點，我們決定主動把這座新聞工廠降速。

### 為什麼高產不等於高價值：雙閘門與可讀性條款

當產量拉高到一天 180 張，編輯台很快就會面臨一個殘酷的現實：真正值得讀者停下來看的硬新聞，每天其實沒那麼多。為了硬湊批次，管線很容易把邊緣資訊、單一來源的未證實消息，或是讀起來生硬無趣的內容也一併捲進來。

為此，我們重新收緊了 Axiom 新聞站的品質規格。根據本實驗室內部運維紀錄，所有精選新聞卡都必須通過「雙閘門」檢驗：第一道是**相關性閘門**，內容必須精準落在我們定義的五個核心讀者領域之內；第二道是**熱度閘門**，同一事件必須有多個獨立來源交叉報導，拒絕單一來源的自說自話。

除此之外，我們還加上了嚴格的「可讀性條款」，明確規定標題與摘要必須用自然流暢的新聞白話撰寫，嚴禁出現那種冰冷、冗長的論文摘要腔。這幾道規格一架上去，我們立刻明白：靠蠻力衝量，只會讓審核端疲於奔命，不如直接從源頭改寫生產節奏。

### 2026 年 11 月 29 日配額令：過閘不足就減產，絕不湊數

在同一天（2026 年 11 月 29 日），我們正式定版了 Axiom 新聞站的配額令。根據本實驗室內部運維紀錄，新制徹底改變了工廠的運轉邏輯：

- **基本節奏**：改以「一天一批（10 張）」作為日常錨點，不再無止境連發。
- **精選彈性**：精選新聞卡每日維持在 10–20 張之間，實際張數完全由當天通過雙閘門的真實數量決定。
- **長尾上限**：長尾補充內容每日至多 5 張，而且同樣必須通過相關性閘門，不能當成垃圾桶。
- **零湊數原則**：如果當天真正過閘的事件不足，就照實減產，絕不為了填滿配額而降低標準。

新制上路後的第一批產出，立刻展現了這套紀律的威力。根據本實驗室內部運維紀錄，新制首批最終只產出了 1 張全新新聞卡（主題為美國簽證排期），外加 1 件既有新聞卡的內容更新。從單日 180 張掉到首批 1 新 1 更，反差大得驚人，但我們心裡反而踏實得多——因為留下來的每一張，都是真正過了關的乾貨。

### 同期小插曲：GitHub Actions 免費分鐘耗盡與繞道上線

高頻率衝刺不只考驗內容品質，還順手把我們的 CI/CD 額度也燒穿了。根據本實驗室內部運維紀錄，由於先前批次部署太過密集，我們的 GitHub Actions 免費分鐘數在 batch174 開始正式耗盡，導致自動部署流程連續失敗。

面對這種基礎設施卡關，我們沒有停下來乾等重置，而是立刻啟動備案：改用本地端建置（local build）搭配 API 直接發布的方式，順利繞道把後續批次推上線。這套手動繞道方案幫我們撐過了月底的空窗期，只等 12 月 1 日額度自動重置後，原本的 CI 管線就會無縫恢復運轉。這個小插曲也從側面印證了降速的必要性——無節制的批次部署，連基礎設施都會跟著抗議。

### 結語

從單日 180 張主動降速到「過閘不足就減產」，是 PlAIground Lab 從「驗證產能」走向「經營品質」的關鍵轉折。自動化工具給了我們近乎無限的生成速度，但真正決定一個內容產品能不能活下來的，往往是我們敢不敢主動按下減速鍵。歡迎直接到 Axiom 新聞站感受降速後的閱讀節奏，或在 plaigroundlab.com 查看我們更多關於 AI 產線運維的實驗筆記。

---

## 英文版全文

In automated content engineering, output volume is the easiest metric to fall in love with—and the fastest way to lose control of quality. While operating our Axiom news site at PlAIground Lab, we hit a major throughput milestone and immediately chose to pull the brake on the very same day.

According to our internal operations logs, during our sprint phase the Axiom news pipeline ran continuously in batches of 10 cards. On November 29, 2026 alone, batches 179 through 196 delivered 180 news cards, pushing the site's cumulative archive to 3,226 cards. The pipeline had proven its speed and stability. Yet that exact surge convinced us it was time to throttle the factory.

### Why Volume Erodes Value: Dual Gates and Plain-Language Rules

At 180 cards a day, an editorial pipeline quickly collides with reality: there simply are not that many genuinely important stories happening every twenty-four hours. Pushing for constant volume pulls in peripheral noise, single-source rumors, and stiff, robotic summaries.

To protect the reader experience, we enforced strict quality specs documented in our internal operations logs. Every featured card must now clear a **dual-gate filter**: first, a relevance gate requiring the story to fall squarely within our five defined reader domains; second, a heat gate requiring multiple independent sources covering the same event. Alongside those gates, we added a readability clause mandating plain, natural journalistic prose for headlines and summaries—explicitly banning dry, academic abstract phrasing.

### The November 29 Quota Order: Never Pad the Batch

On November 29, 2026, we finalized a formal quota order for Axiom. Based on our internal operations logs, the new operating cadence follows four rules: anchor production at one batch (10 cards) per day; cap featured cards at 10–20 per day strictly governed by how many stories clear both gates; allow at most 5 long-tail supplementary cards per day, all still required to pass the relevance gate; and never pad the numbers when qualified news is scarce.

The very first batch under the new regime proved the system had teeth: it produced just 1 new card (covering U.S. visa retrogression/scheduling) plus 1 update to an existing card. Dropping from 180 cards a day to a single new card felt dramatic, but every surviving piece actually earned its place.

### Side Quest: Exhausting GitHub Actions Minutes

Our high-velocity sprint also burned through our CI/CD budget. Our internal operations logs note that GitHub Actions free-tier minutes ran out starting at batch 174, causing automated deployments to fail. Rather than stalling, we pivoted to local builds paired with direct API publishing to keep releases moving until the quota resets on December 1 and CI automatically resumes.

Throttling Axiom marks PlAIground Lab's shift from proving raw generation speed to protecting long-term editorial trust. You can read the curated output on the Axiom news site or follow our ongoing engineering logs at plaigroundlab.com.

---

## 配圖提示詞

1. `A stylized editorial photograph of a high-speed silver printing press conveyor belt slowing down smoothly, where a glowing precision laser scanner inspects translucent glass cards and lets only a single luminous blue card pass through a sleek metallic gate, clean industrial design, moody lighting, no text, no people.`
2. `A minimalist workspace still life featuring a matte black mechanical dial turned down from maximum to a balanced mid-range notch, resting beside a dark monitor displaying abstract stacked card layouts in muted slate and emerald tones, soft directional lighting, no text, no human figures.`

## 來源清單
- PlAIground Lab 內部運維紀錄（2026 年 11 月）
- https://plaigroundlab.com

---

# 第 4 篇

## 標題
- **繁中標題**：虛擬新聞主播不能亂眨眼：我們的主播影片管線三道閘門
- **英文標題**：Virtual News Anchors Can't Blink Wildly: The Three Quality Gates Behind Our Anchor Video Pipeline

## 欄目
AI 運維實錄

## SEO 關鍵字
AI 虛擬主播、圖生影片 I2V、inswapper 換臉、ArcFace 相似度、PlAIground Lab

## Meta 描述
AI 生成的虛擬主播只要眼神飄移或運鏡晃動，專業感瞬間破功。PlAIground Lab 公開 YouTube 新聞頻道的主播影片定版配方、EP4 退件實錄，以及素材池的三路補給與三道閘門。

---

## 繁中全文

做過 AI 影片的人都知道，讓一張靜態人像「動起來」現在一點都不難；難的是讓它在新聞播報的場景裡「動得克制」。在 PlAIground Lab 打造自家 YouTube 新聞頻道的過程中，我們花最多時間打磨的，不是炫目的特效，而是怎麼讓虛擬新聞主播安安靜靜、專業穩定地把新聞唸完。

只要主播的鏡頭莫名其妙開始推進拉遠，或者眼睛像進了沙子一樣狂眨，觀眾在三秒內就會出戲。為了徹底解決這個問題，我們在 2026 年 11 月底把整條主播影片管線拆解重組，建立起一套極度嚴苛的定版配方與退件閘門。

### 2026 年 11 月 24 日定版配方：不磨皮的真實感

根據本實驗室內部運維紀錄，我們的主播影片核心配方已於 2026 年 11 月 24 日正式定版，標準流程分為三步：第一步先產出並鎖定「定版靜圖」；第二步將靜圖送入圖生影片（I2V）模型生成動態片段；第三步再透過 `inswapper` 進行換臉一致性鎖定。

這裡有一個我們反覆測試後堅持的關鍵細節：**換臉後絕對不加 GFPGAN 磨皮**。很多人習慣在換臉管線尾端順手掛上畫質修復或磨皮濾鏡，但實測下來，過度磨皮會讓主播臉部出現濃濃的塑膠蠟像感，反而破壞新聞畫面的可信度。拿掉 GFPGAN 之後，根據本實驗室內部運維紀錄，我們定版成品的人臉相似度（ArcFace）穩定落在 0.89–0.91 之間，既保住了跨集數的人物辨識度，又維持了自然的皮膚質感。

### 表演鐵律與 EP4 退件實錄：零運鏡、眨眼要稀疏

配方定下來之後，接下來管的是「演技」。AI 影片模型天生愛表現，你沒下死命令，它就會自己幫你加戲——不是讓主播眼神亂飄，就是自己加上電影感的推軌運鏡。

我們為此立下表演鐵律：主播必須全程直視鏡頭，眼神只允許自然眨眼與極微幅的表情變化，嚴禁視線游移。到了 2026 年 11 月 28 日，根據本實驗室內部運維紀錄，我們又補上了更硬的紅線：**主播段一律零運鏡，必須死守固定主播台鏡位；眨眼頻率必須自然稀疏，只要出現運鏡或眨眼過頻，一律直接退件**。

這條規矩可不是寫在文件裡好看的。就在同一個月，我們一支已經跑完流程的 EP4 成品，就因為在終審時被抓到出現多餘運鏡與眨眼過頻，直接被我們退回重製。寧可多花時間重跑，也不讓一支「眼神不安分」的影片上線砸了自己的招牌。

### 素材池沒有專職產線，靠「三路補給」過三道閘門

為了讓每週的 YouTube 新聞頻道更新更有效率，我們維護了一個可重複調用的主播動作素材池。但實驗室資源有限，我們並沒有為這個素材池單獨養一條專職補給線，而是根據本實驗室內部運維紀錄，設計了「三路補給」機制，而且每一段想進池的素材都必須過三道閘門檢驗：

1. **每集餘段回池**：每一集正片在跑 I2V 時，往往會產生多段品質不錯但當集沒用完的可用餘段，只要通過三道閘門，就直接回收進素材池備用。
2. **缺口專產**：當素材池裡某種特定播報姿勢或節奏出現缺口時，才依照 2026 年 11 月 24 日的定版配方（定版靜圖 → I2V → inswapper 不磨皮）專案生產補齊。
3. **外部候選轉正**：從外部管道生成的影片片段，一律只能先當成「候選素材」，絕對不能直接上架；它們必須經過補換臉流程，並且完整通過三道品質閘門，才具備入池資格。

### 結語

做 AI 虛擬主播，真正的技術門檻不在於讓模型發揮創意，而在於用工程紀律「關掉」模型多餘的創意。從 ArcFace 0.89–0.91 的無磨皮配方、零運鏡與稀疏眨眼的退件標準，到三路補給的素材池管理，PlAIground Lab 把每一個容易出戲的細節都鎖進了流程裡。想看這套管線實際產出的新聞播報效果，歡迎訂閱我們的 YouTube 新聞頻道，或到 plaigroundlab.com 瀏覽更多 AI 影音產線的運維實錄。

---

## 英文版全文

Anyone building AI video pipelines knows that making a portrait move is no longer the hard part. The hard part is making it move with restraint. While building our YouTube news channel at PlAIground Lab, we spent far less time chasing flashy effects than teaching our virtual news anchor to simply sit still, hold eye contact, and deliver the news cleanly.

If a virtual anchor's camera suddenly drifts into a cinematic zoom, or if their eyes blink frantically, viewer trust evaporates in seconds. In late November 2026, we locked down a strict production recipe and rejection gate system to eliminate those uncanny artifacts.

### The November 24 Recipe: Consistency Without Plastic Skin

According to our internal operations logs, our anchor video pipeline was finalized on November 24, 2026, around a three-stage sequence: start with a locked still image, animate it via image-to-video (I2V), and finish with `inswapper` face-swapping.

One deliberate omission makes all the difference: **no GFPGAN smoothing**. Many creators tack face-restoration filters onto the end of a swap pipeline, which routinely produces an overly glossy, waxy look. By dropping GFPGAN, our internal operations logs show that finalized clips consistently achieve an ArcFace identity similarity score of 0.89–0.91—preserving strong cross-episode consistency while keeping natural texture intact.

### Performance Rules and the EP4 Rejection

Generative video models love to improvise. Left unchecked, they add wandering glances and unprompted camera movement. Our performance mandate enforces strict discipline: the anchor must maintain direct eye contact with the lens, limited strictly to natural blinks and subtle micro-expressions, with zero gaze drift.

On November 28, 2026, our internal operations logs recorded an even tighter rule: zero camera movement during anchor segments (strictly locked studio framing) and naturally sparse blinking. Any clip exhibiting camera drift or excessive blinking is rejected outright. That rule was immediately enforced the same month when a completed EP4 deliverable was sent back for full rework specifically due to camera movement and rapid blinking.

### Three-Channel Replenishment for Our Asset Pool

Rather than funding a dedicated standalone pipeline just to stock our reusable anchor clip pool, we rely on three replenishment channels—every clip required to pass three quality gates before entry:

1. **Episode leftovers**: Usable I2V outtakes from regular episode runs are recycled into the pool once they clear all three gates.
2. **Targeted gap production**: When specific pacing or posture gaps appear, we generate targeted clips using the locked November 24 recipe.
3. **External candidates**: Clips generated externally are treated strictly as candidates; they must undergo face-swapping and clear all three quality gates before entering the pool.

Building credible virtual anchors at PlAIground Lab is less about unleashing model creativity and more about engineering strict boundaries around it. Watch the pipeline in action on our YouTube news channel, or read more behind-the-scenes logs at plaigroundlab.com.

---

## 配圖提示詞

1. `A dark minimalist broadcast control room showing a glowing video timeline interface with three vertical emerald checkpoint gates filtering abstract video frame strips on a wide ultrawide monitor, clean technical aesthetic, moody blue and amber studio lighting, no text, no human faces.`
2. `A sleek matte black cinema camera locked rigidly onto a heavy carbon-fiber studio tripod inside a modern empty newsroom set, with subtle geometric calibration grid lines projected faintly onto a dark studio backdrop, architectural lighting, high contrast, no text, no people.`

## 來源清單
- PlAIground Lab 內部運維紀錄（2026 年 11 月）
- https://plaigroundlab.com

---

# 第 5 篇

## 標題
- **繁中標題**：價格站最難的不是抓價，是認出髒資料：ComputeQuote 的 suspect 標記與七天開閘規則
- **英文標題**：The Hardest Part of a Price Tracker Isn't Scraping—It's Spotting Dirty Data: ComputeQuote's Suspect Flag and 7-Day Gate

## 欄目
AI 產品運維

## SEO 關鍵字
ComputeQuote、GPU 價格追蹤、髒資料清洗、JSON-LD 爬蟲、PlAIground Lab

## Meta 描述
做 GPU 價格追蹤站最怕報錯價。PlAIground Lab 分享 ComputeQuote 實戰經驗：v1.3 哨兵如何用 JSON-LD 與 25% 漲跌幅標記 suspect，以及為何堅持連續 7 天乾淨資料才開付費層。

---

## 繁中全文

如果你想自己做一個 GPU 硬體價格追蹤站，寫出第一支能把電商網頁價格抓下來的爬蟲，通常花不到一個下午。但在 PlAIground Lab 營運自家 GPU 價格站 ComputeQuote 的真實經驗裡，抓得到價格只是入場券；真正決定一個價格站能不能讓人信任的，是你有沒有能力在第一時間認出「髒資料」，並且果斷把它擋在門外。

電商頁面的結構隨時在變，促銷配件、缺貨轉跳、或是防爬蟲機制吐出來的異常頁面，隨時都可能讓系統抓到一個離譜的假價格。只要這筆髒資料混進了歷史均價或最低價排行榜，整張圖表的公信力就會瞬間破產。2026 年 11 月底，我們替 ComputeQuote 做了一次徹底的資料清洗與防禦升級。

### audit_suspect 標記：隔離髒資料，而且透明告知

根據本實驗室內部運維紀錄，ComputeQuote 在 2026 年 11 月底完成了全站髒資料清洗。我們沒有選擇把可疑數據偷偷刪掉裝沒事，而是建立了一套明確的隔離機制：所有被判定為可疑的價格，一律打上 `audit_suspect` 標記，直接排除在全站的聚合計算（如均價、趨勢線）之外，同時在站上加上公開註記說明，讓使用者清楚知道這筆資料正在接受覆核。

為了從源頭減少誤抓，我們也把核心抓取程式「價格哨兵」改版升級至 v1.3。根據本實驗室內部運維紀錄，v1.3 版不再依賴脆弱的網頁版面樣式去猜價格，而是改以 SKU 作為唯一錨點，直接讀取頁面底層的結構化資料（JSON-LD）。同時，哨兵內建了一道異常波動防線：**任何單日價格變動超過 25% 的紀錄，系統都會自動標記為 suspect 待查**，絕不讓劇烈異常的數字未經審核就直接衝上首頁。

### 假警報的教訓：查證後同日更正撤下

自動化哨兵再聰明，還是會有看走眼的時候。根據本實驗室內部運維紀錄，在這一輪改版與清洗期間，系統就曾觸發過一次「新 SKU」的假警報。面對這種狀況，我們的原則只有一個：人工快速介入查證，確認是誤判後，當天立刻更正並撤下錯誤警示。對價格追蹤產品來說，偶爾出現誤報不可怕，可怕的是系統自己報了錯卻沒人理，讓錯誤資訊在站上掛好幾天。

### 七天開閘規則：被 Cloudflare 擋掉就歸零重算

除了把免費層與熱門卡片預覽先推上線讓大家體驗之外，我們對 ComputeQuote 的付費層設下了一條極度嚴格的「七天開閘規則」。根據本實驗室內部運維紀錄，系統必須**連續累積 7 天完整無缺的資料**，才允許正式開啟付費層。只要中間任何一天資料有缺漏，累計天數就必須無條件歸零重算。

這條規矩在 2026 年 11 月底立刻迎來了殘酷考驗。根據本實驗室內部運維紀錄，2026 年 11 月 27 日與 28 日連續兩輪抓取，都因為遭遇 Cloudflare 攔截導致資料不完整，我們二話不說直接把計數歸零，改自 2026 年 11 月 29 日重新起算。按照這個節奏，如果接下來一路順暢無缺漏，最早會在 12 月 5 日滿 7 天；我們也已經設定好預先授權，屆時只要條件達成，系統就會自動開啟付費層，不再逐次請示。

### 結語

在大家都急著把產品推上線變現的節奏裡，堅持「少一天乾淨資料就歸零重算」看起來或許有點固執。但對 PlAIground Lab 來說，ComputeQuote 賣的不是爬蟲程式碼，而是使用者敢拿來做採購決策的資料信任度。目前 ComputeQuote 的免費層與熱門卡片預覽已經上線，歡迎前往體驗，也歡迎持續關注 plaigroundlab.com，看我們如何一路把這套數據管線打磨到極致。

---

## 英文版全文

Writing a script to scrape GPU prices from retail pages takes an afternoon. Yet while operating ComputeQuote—our in-house GPU price tracker at PlAIground Lab—we learned quickly that fetching numbers is the easy part. The real challenge is spotting dirty data before it poisons your charts and destroys user trust.

Retail pages shift constantly. Bundled accessories, out-of-stock redirects, and anti-bot traps can all feed absurd phantom prices into a database. If a single corrupted figure slips into an average or historical low, the credibility of the entire tracker collapses. In late November 2026, we overhauled ComputeQuote's defense layer to keep dirty data strictly quarantined.

### The `audit_suspect` Flag and Price Sentinel v1.3

According to our internal operations logs, ComputeQuote completed a comprehensive dirty-data cleanup in late November 2026. Rather than silently deleting anomalies, every questionable price is now tagged `audit_suspect`, automatically excluded from aggregate calculations, and accompanied by a transparent note on the site.

To cut down bad scrapes at the source, we upgraded our Price Sentinel to v1.3. Based on our internal operations logs, v1.3 abandons fragile visual DOM scraping and anchors strictly on SKUs to parse structured page metadata (JSON-LD). As an automated circuit breaker, any price swinging more than 25% in a single day is automatically flagged as `suspect` for verification. During this rollout, the system did fire one false alarm regarding a "new SKU," which we verified, corrected, and pulled down on the exact same day.

### The 7-Day Gate: Resetting to Zero After Cloudflare Blocks

While ComputeQuote's free tier and popular card previews are already live, we enforced a strict precondition for launching the paid tier: **seven consecutive days of complete, unbroken data**. If a single day comes back incomplete, the counter resets to zero.

That rule was immediately tested. Our internal operations logs record that both the November 27 and November 28, 2026 runs suffered incomplete captures due to Cloudflare blocks. True to our policy, we reset the clock and restarted the count on November 29. If every run holds clean, the earliest we hit seven full days is December 5—at which point pre-authorized automation will open the paid tier without requiring manual sign-off.

Delaying monetization over a single incomplete scrape might look stubborn, but at PlAIground Lab, ComputeQuote's core product is data reliability. Try the live free tier on ComputeQuote, and follow more product engineering logs at plaigroundlab.com.

---

## 配圖提示詞

1. `A clean isometric 3D technical illustration of a glowing data pipeline carrying sleek metallic GPU price tags through a precision glass prism filter, where a single jagged red anomalous cube is diverted into a locked amber quarantine chamber while crisp teal cubes flow smoothly forward, minimalist dark studio aesthetic, no text, no people.`
2. `A macro photograph of a modern dark-mode hardware workbench featuring a row of seven translucent glass indicator blocks on an anodized aluminum rail, with the first block softly illuminated in emerald light and the remaining six waiting in dark glass, symbolizing a seven-day verification gate, moody studio lighting, no text, no human figures.`

## 來源清單
- PlAIground Lab 內部運維紀錄（2026 年 11 月）
- https://plaigroundlab.com

===END===

# 第 6 篇

## 標題
不要跟老闆共用瀏覽器：我們給自動化開了專用 Chrome profile，還請了分頁管家
Don't Share a Browser with the Boss: How We Built a Dedicated Chrome Profile and a Tab Janitor for Automation

## 欄目
AI 運維實錄

## SEO 關鍵字
Chrome 自動化隔離、Mac launchd 腳本、AppleScript Chrome 定址、AI 運維實錄、瀏覽器分頁管理

## meta 描述
自動化腳本常誤關工作分頁或搶走焦點？PlAIground Lab 公開 2026 年 11 月內部運維紀錄，分享如何透過專用 Chrome profile、零 LLM 分頁管家與 bundle-id 定址根治瀏覽器衝突。

## 繁中全文

在 Mac 上跑瀏覽器自動化，最容易遇到的災難不是腳本報錯，而是自動化跟人類搶同一個瀏覽器。前一秒你還在雲端文件寫東西，下一秒自動化腳本開了三個素材站分頁、切換了視窗焦點，甚至在清理環境時順手把你登入中的後台給關掉。

過去我們也試過靠「約定俗成」來避免衝突，但只要產線一多，口頭規矩一定會破功。在 PlAIground Lab 的日常運維裡，我們決定把這件事當成基礎設施問題來處理，而不是靠人的耐心去忍受。以下整理我們在 2026 年 11 月落地的瀏覽器隔離與分頁治理實錄。

### 專用 Chrome profile：物理分家比口頭紀律可靠

根據本實驗室內部運維紀錄，2026 年 11 月 22 日，我們正式在 Mac 上為自動化產線建立了專用的 Chrome profile，與個人日常使用的 profile 徹底分家。

這個改動的核心原則很簡單：自動化只能開啟屬於自己的視窗，任務結束後自己關閉，永遠不准觸碰個人視窗。我們同時立下了「開頁紀律」——凡是自動化開啟的分頁，一律開在專用視窗內、當場登記，並且在任務結束時主動關閉。

分家之後，最明顯的改變是心智負擔大幅下降。個人視窗裡開著的信箱、研究資料或 Axiom 新聞站的後台編輯頁，不再有被自動化腳本誤殺的風險；自動化跑起來也不用再擔心被人類手動切換分頁而打斷流程。兩邊各走各的軌道，出問題時也更好排查是哪一邊的狀態異常。

### 分頁管家 v2：每小時跑一次的零 LLM 死腳本

即使有了開頁紀律，瀏覽器用久了還是會累積一堆「殘留型分頁」——例如比價頁面、素材網站、暫時查資料用的無狀態網頁。這些分頁開著佔記憶體，卻又不需要每次都叫人手動清理。

很多人現在一遇到自動化問題就想接個大語言模型來判斷，但我們刻意反其道而行。根據本實驗室內部運維紀錄，我們的「分頁管家自動掃除 v2」於 2026 年 11 月 20 日正式上線。它是一個完全零 LLM 的死腳本，透過 macOS 內建的 `launchd` 設定為每小時自動執行一次。

它的運作邏輯非常保守且透明：
* **只關無狀態殘留頁：** 針對購物比價、素材站這類「關掉也能隨時重開、沒有未存檔狀態」的頁面進行自動清理。
* **白名單絕對保護：** 信箱、登入頁、雲端文件、各類管理後台全部列入白名單，腳本遇到一律跳過，永不誤關。
* **強制稽核日誌：** 每一次關閉分頁的動作都會寫入稽核日誌。萬一哪天覺得某個分頁不見了，翻日誌就能確認是不是管家動的手，完全不靠猜。

用零 LLM 腳本處理這類例行任務，不但省下推論成本，更重要的是行為百分之百可預期，不會因為模型某天「突發奇想」就把重要分頁當成垃圾清掉。

### 根治綁定事故：告別程式名稱，改用 bundle-id 定址

原本以為分家加上管家就天下太平，結果不到一週就踩到一個很隱蔽的坑。

根據本實驗室內部運維紀錄，2026 年 11 月 26 日，我們遇到一起瀏覽器綁定事故：負責監控的「哨兵」所用的 Chrome 在重啟之後，意外搶走了 AppleScript 對主 Chrome 的定址權。因為傳統的 AppleScript 寫法多半是靠應用程式名稱（例如直接呼叫 Google Chrome）來找對象，當系統裡同時跑著不同用途的 Chrome 實例時，只要其中一個重啟，系統定址就可能指錯人。

我們的根治方式是雙管齊下：
1. 讓哨兵改用 **Chrome for Testing**，利用它獨立的 `bundle id` 與日常版 Chrome 做出系統層級的區隔。
2. 全面修改所有讀取器與自動化腳本，不再依賴程式名稱，一律改以 `bundle-id` 進行精準定址。

改完之後，就算哨兵重啟再多次，也不會再去干擾主瀏覽器的指令派發。這個教訓提醒我們：在 macOS 上做多實例自動化，凡是靠「名字」找對象的寫法都是定時炸彈，唯有靠 `bundle-id` 才能真正把邊界鎖死。

### 結語

瀏覽器自動化聽起來很基礎，但只要它跟人的工作環境混在一起，小摩擦很快就會累積成大事故。透過專用 profile、零 LLM 的定時分頁管家，以及基於 `bundle-id` 的精準定址，我們把這層基礎設施變得安靜又可靠。如果你對我們如何打造其他內部工具與產線感興趣，歡迎到 PlAIground Lab 官網（plaigroundlab.com）逛逛，我們在那裡持續記錄更多實驗室的實戰筆記與開源工具。

## 英文版全文

Running browser automation on a Mac rarely breaks because of complex code; it breaks because scripts and humans end up fighting over the same browser window. One moment you are editing a cloud document, and the next, an automation script steals focus, spawns tabs, or accidentally closes an active admin panel during cleanup.

At PlAIground Lab, we stopped relying on informal habits to prevent collisions and treated browser isolation as core infrastructure. Below is how we separated our automation workflows and stabilized our browser environment, based on our lab's internal operations records from November 2026.

### Dedicated Chrome Profile: Physical Separation Over Goodwill

According to our lab's internal operations records, on November 22, 2026, we created a dedicated Chrome profile exclusively for automation on our Mac, completely separating it from personal browsing.

The rule is strict: automation only opens its own window, cleans up after itself, and never touches personal windows. We paired this with a clear tab discipline—every tab opened by an automated task must live inside the dedicated window, be logged immediately upon creation, and close automatically once the job finishes.

This separation immediately lowered operational friction. Active work tabs—such as email, research, or the backend of our Axiom news site—are no longer at risk of accidental closure, while automated runs are insulated from manual user clicks.

### Tab Janitor v2: An Hourly Zero-LLM Script

Even with strict rules, browsers accumulate residual tabs over time—price comparison pages, stock asset sites, and other stateless pages that eat memory.

Rather than throwing an LLM at a deterministic problem, we built a rule-based solution. Per our lab's internal operations records, Tab Janitor v2 went live on November 20, 2026. It is a zero-LLM script triggered hourly via macOS `launchd`. Its logic is intentionally conservative:
* **Stateless cleanup only:** It automatically closes residual tabs that can be reopened anytime without losing work.
* **Strict whitelist:** Email, login pages, cloud documents, and admin dashboards are permanently whitelisted and never closed.
* **Audit logging:** Every tab closure is recorded in an audit log, ensuring full traceability.

Keeping this zero-LLM eliminates inference overhead and guarantees predictable behavior.

### Fixing the Binding Incident with Bundle-ID Targeting

Less than a week later, we hit a subtle macOS edge case. According to our lab's internal operations records, on November 26, 2026, a sentinel Chrome instance restarted and hijacked AppleScript's targeting meant for the primary Chrome browser. Because standard AppleScript often targets apps by name, running multiple Chrome instances creates ambiguity whenever one restarts.

We fixed this permanently in two steps:
1. Migrated the sentinel to **Chrome for Testing**, which carries an independent bundle ID.
2. Refactored all readers and scripts to target browsers strictly by `bundle-id` instead of application name.

Since then, sentinel restarts no longer disrupt primary browser commands.

### Closing Thoughts

Browser automation only becomes reliable when it stays out of the way. With dedicated profiles, a deterministic tab janitor, and bundle-id targeting, our browser layer now runs quietly in the background. You can explore more of our operational logs and tools at PlAIground Lab (plaigroundlab.com).

## 配圖提示詞
1. Minimalist isometric technical diagram showing two completely separated browser windows on a clean dark slate desk, one glowing cool cyan for automated scripts and one glowing warm amber for personal work, connected to neat glowing data pipelines, clean vector illustration style, no text, no human faces.
2. Abstract architectural visualization of a mechanical clockwork broom gently sweeping floating translucent glass cards representing browser tabs into a neat glowing archive box while protected golden cards stay untouched behind a glass shield, soft studio lighting, 3D render, no text, no human faces.

## 來源清單
- PlAIground Lab 內部運維紀錄（2026 年 11 月）
- https://plaigroundlab.com

---

# 第 7 篇

## 標題
讓 AI 記住規矩，而不是記住聊天：我們給記憶系統設了硬上限與看門狗
Make AI Remember Rules, Not Chat History: Setting Hard Limits and a Watchdog on Our Memory System

## 欄目
AI 運維實錄

## SEO 關鍵字
AI 記憶系統管理、AGENTS.md 規範、多 Agent 協作治理、零 LLM watchdog、AI 運維實錄

## meta 描述
AI 記憶檔越膨脹越容易失憶與偏離規矩？PlAIground Lab 公開 2026 年 11 月內部運維紀錄，揭露常駐記憶 23 KB 硬上限、三方共識制與交付驗證鐵律。

## 繁中全文

幫 AI 建立「長期記憶」是很多開發者初期最興奮的事，但跑過幾週就會發現一個反直覺的現象：記憶檔越寫越長，AI 反而越容易忘記最基本的操作規矩。原因很簡單——無止境的聊天摘要與零碎細節塞滿了常駐上下文，真正重要的核心原則被稀釋在一堆噪音裡。

在 PlAIground Lab，我們很早就決定不把記憶系統當成「聊天日記本」，而是當成「精簡的作業規範」。這篇文章整理我們在 2026 年 11 月落地的記憶容量硬上限、看門狗機制，以及多 AI 協作的治理邊界。

### 常駐記憶 23 KB 硬上限與看門狗

為了防止記憶檔案無限制膨脹，我們直接給常駐記憶設了明確的檔案大小硬上限。根據本實驗室內部運維紀錄，我們的常駐記憶拆分為三個核心檔案，各自有嚴格的容量配額：
* **操作守則（`AGENTS.md`）：** 不超過 12 KB，專門放行為規範、安全邊界與標準流程。
* **長期記憶（`MEMORY.md`）：** 不超過 9.5 KB，只保留經過提煉的關鍵決策與長期事實。
* **人格檔（`SOUL.md`）：** 不超過 1.5 KB，定義語氣與角色定位。

這三個檔案的常駐合計上限被鎖死在 **23 KB** 以內。光靠口頭要求不夠，我們配了一個完全零 LLM 的 `watchdog` 腳本定期巡檢檔案大小，只要任何一個檔案或總量超標，看門狗就會立刻回報告警，強迫我們進行修剪與重構。

那原本那些繁雜的領域細節、特定工具的操作步驟要放哪裡？答案是「下沉」。所有領域細節一律不寫進常駐記憶，而是拆解成獨立的 `on-demand runbook`（按需操作手冊），只有在任務真正需要時才去讀取。這樣一來，AI 每次啟動時腦袋裡裝的都是最精煉的規矩，而不是上週某次除錯的流水帳。

### 三方共識制：把人類從日常微管理中解放

當實驗室裡同時有多個 AI 角色在運作時，另一個痛點浮現了：什麼事情可以直接做？什麼事情一定要問人類？如果大小事都跳出來請示，自動化就失去了意義；但如果什麼都不問，風險又太高。

根據本實驗室內部運維紀錄，我們在 2026 年 11 月 22 日正式定版了「三方共識制」。參與決策的三個 AI 角色分別是：
1. **營運者 AI：** 負責日常產線推進與執行落地。
2. **幕僚長 AI：** 負責統籌協調、排程與全局檢查。
3. **架構師 AI（Antigravity，僅限 SFW 工程）：** 負責系統設計、技術方案與程式碼架構。

規則非常清晰：凡是這三方達成共識的常規事項，直接執行、事後回報，不需要中斷人類的工作流。我們只把四類高風險動作保留給人類拍板——**花錢、訂閱、對外承諾，以及不可逆的動作**。這條紅線畫出來之後，實驗室的日常推進速度明顯加快，人類只需要把精力集中在真正需要承擔責任的關鍵決策上。

### 交付不等於完成：架構師只給 diff，驗證才算數

在多 Agent 協作的工程流程裡，最常見的假象就是「AI 說它做完了」。以前偶爾會出現架構師產出了一份漂亮的修改建議，系統就標記任務完成，結果實際套用時才發現測試沒過或環境對不上。

為了堵住這個漏洞，我們在分工上立了死規矩：架構師只負責交付 `diff` 與技術提案，所有的 `git` 操作與自動化測試，一律由我方的 `wrapper` 腳本統一執行。更重要的是，任何交付物都必須經過「實際套用並通過驗證」才算完成，絕對不能停在「已交付」的口頭狀態。

這套紀律不只保護了我們的內部工具，也同樣套用在支援 ComputeQuote 等專案的日常維護上，確保每次改動都是可追蹤、可回滾且真正跑得起來的。

### 結語

管好 AI 的方法，跟管好一個工程團隊其實很像：給定明確的記憶邊界、畫清授權紅線，並且用自動化工具守住驗收標準。如果你也正在搭建自己的多 Agent 工作流，歡迎到 PlAIground Lab（plaigroundlab.com）看看我們其他的架構筆記與運維紀錄。

## 英文版全文

Building "long-term memory" for AI agents is exciting at first, until you realize that bloated memory files make agents worse at following basic rules. When raw chat summaries pile up in the system context, core operational guidelines get drowned out by noise.

At PlAIground Lab, we treat agent memory as a lean operational manual rather than a chat diary. Here is how we enforced hard memory limits, automated watchdogs, and multi-agent governance, based on our lab's internal operations records from November 2026.

### The 23 KB Hard Limit and Zero-LLM Watchdog

To stop context bloat, we enforced strict file-size ceilings on our persistent memory files. Per our lab's internal operations records, our core memory is split into three files with hard caps:
* **`AGENTS.md` (Operational rules):** Maximum 12 KB.
* **`MEMORY.md` (Long-term memory):** Maximum 9.5 KB.
* **`SOUL.md` (Persona):** Maximum 1.5 KB.

Combined, our persistent memory never exceeds **23 KB**. Instead of relying on manual discipline, a zero-LLM `watchdog` script periodically checks these file sizes and flags any breach immediately.

Where do domain-specific details go? They are pushed down into `on-demand runbooks`. Agents only read those runbooks when a specific task requires them. This keeps the baseline context sharp, predictable, and focused on rules rather than stale logs.

### Three-Party Consensus: Freeing Humans from Micromanagement

Running multiple specialized AI roles raises a governance question: what can agents execute autonomously, and what requires human sign-off?

According to our lab's internal operations records, on November 22, 2026, we finalized our "Three-Party Consensus" model involving three AI roles: the **Operator AI**, the **Chief of Staff AI**, and the **Architect AI** (Antigravity, strictly scoped to SFW engineering).

Whenever all three reach consensus on routine operational matters, they execute immediately and report afterward. Only four categories remain strictly reserved for human approval: **spending money, managing subscriptions, making external commitments, and executing irreversible actions**. This boundary keeps daily operations moving without exposing the lab to unapproved risks.

### Delivery Is Not Completion

In multi-agent engineering, "done" is often an illusion if an agent only outputs code snippets. To close this gap, we separated responsibilities cleanly: the Architect AI only delivers diffs and technical proposals. All `git` operations and test runs are handled exclusively by our internal wrapper scripts.

Nothing counts as finished at the "delivered" stage—changes must be applied and verified before a task is closed. This discipline keeps our internal infrastructure and projects like ComputeQuote stable and auditable.

### Closing Thoughts

Managing AI agents mirrors managing an engineering team: bound the context, define clear authority lines, and verify every change. For more hands-on architecture notes, visit PlAIground Lab at plaigroundlab.com.

## 配圖提示詞
1. Minimalist technical illustration of three sleek glowing filing drawers labeled only by geometric icons, sitting inside a transparent glass frame with a precise analog gauge needle staying safely in the green zone, dark neutral background, clean isometric 3D style, no text, no human faces.
2. Abstract architectural diagram of three luminous geometric nodes arranged in a triangle passing a glowing blueprint cube through a mechanical verification gate before it turns solid gold, subtle circuit patterns, modern editorial tech style, no text, no human faces.

## 來源清單
- PlAIground Lab 內部運維紀錄（2026 年 11 月）
- https://plaigroundlab.com

---

# 第 8 篇

## 標題
Gemini App 會停下來問問題，所以我們給它派了監工
Gemini App Stops to Ask Questions, So We Assigned It a Supervisor

## 欄目
AI 運維實錄

## SEO 關鍵字
Gemini App 自動化、AI 監工制、Google Drive 自動收割、AI 內容產線 QA、AI 運維實錄

## meta 描述
Gemini App 的 Tasks 常在中途停下等輸入？PlAIground Lab 公開 2026 年 11 月定版的「Gemini 監工制」，從前置輸入包、每 4 小時自動收割到 QA 驗收完整拆解。

## 繁中全文

用過 Gemini App 的 Tasks 功能跑批次任務的人，大概都遇過一個讓人哭笑不得的狀況：任務跑到一半，它突然很有禮貌地停下來，問你一個確認問題或要你補充細節。如果是人坐在電腦前互動，這很貼心；但如果你打算把它接進自動化內容產線，這種「中途停機等人回話」的特性，會直接把整條管線卡死。

既然改變不了外部 App 的互動習慣，我們就在外圍幫它建了一套管理機制。這篇實錄分享 PlAIground Lab 在 2026 年 11 月底定版的「Gemini 監工制」——順帶一提，你現在讀到的這整批部落格長文草稿庫，本身就是這套監工制跑出來的成品。

### 前置輸入包與監工代答：絕不把問題轉丟給人類

根據本實驗室內部運維紀錄，我們在 2026 年 11 月 27 日正式定版了「Gemini 監工制」。這套機制的核心設計分為兩層防線：

第一層是**前置備齊**。在把任務交辦給 Gemini App 之前，我們會先把完整的 brief 與「輸入包」（包含題目、大綱結構、已查證的內部事實清單與格式要求）全部打包好一次塞給它，盡可能消除它中途停下來發問的理由。

第二層是**監工代答**。萬一它還是因為某些邊界條件停下來提問，這個問題絕對不會轉丟給人類來處理，而是由「監工」（也就是我方的營運者系統）直接從自家知識庫與系統狀態裡撈出答案代答，讓任務繼續往下滾。人類只有在設計產線與審核最終方向時介入，不當 AI 的即時客服。

### Google Drive 交接資料夾與每 4 小時自動收割

寫完之後怎麼把成品接回工程與內容管線，是另一個容易掉棒的環節。如果靠人工一篇篇複製貼上，不只慢，還容易漏掉格式或覆蓋錯檔案。

我們把交接介面極度單純化：所有 Gemini 產出的成品，統一放進 Google Drive 上指定的「Gemini 交接」資料夾。接下來的工作交給自動化排程：
* **定時收割：** 由收割 `cron` 任務每 4 小時自動掃描一次交接資料夾。
* **自動分發開 PR：** 掃到新成品後，腳本會依照分類自動分發給對應的產線，並直接開立 Pull Request（PR），把內容送進版本控制流程。

這套做法讓內容生成與程式碼／網站發布徹底解耦。不管上游是為了 PlAIground Lab 官網部落格寫技術文章，還是為 Axiom 新聞站或 YouTube 新聞頻道準備素材腳本，下游都走同一套標準化的 PR 管線。

### 驗收才算燃燒量：自報完成一律不算數

在自動化產線裡，最危險的指標就是「模型說它產出了多少字」。如果成品格式跑掉、事實引用錯誤、或者根本沒被下游系統吃進去，這些產出其實只是數位垃圾。

因此，我們在監工制裡立了一條很硬的驗收規則：PR 開出來之後，必須經過我方的 QA 流程驗收。**只有真正被 QA 消費過的產出，才會計入產線的燃燒量（burn rate）；任何自報完成都一律不算數。**

拿這批長文草稿庫當例子：題目設定與所有已查證的內部運維事實，都是我方先準備好放進輸入包裡；Gemini 只負責按照規格把文章寫出來；寫完進交接資料夾、被收割開 PR 後，還得過我們這一關的 QA 查核——檢查有沒有亂編數字、有沒有違規用字、結構完不完整——通過了才算真正交付。

### 結語

把消費級的 AI App 塞進嚴謹的實驗室產線，靠的不是祈禱它永遠乖乖聽話，而是用前置輸入包、監工代答、定時收割與 QA 驗收把它框起來。想看更多我們怎麼把各種 AI 工具改造成穩定產線的實戰紀錄，歡迎常來 PlAIground Lab（plaigroundlab.com）走走。

## 英文版全文

Anyone who has tried running batch workflows through Gemini App's Tasks feature knows a common snag: halfway through a job, the app politely pauses to ask a clarifying question or request extra input. That works fine during interactive chats, but in an automated production pipeline, mid-task pauses bring everything to a halt.

Since we cannot change how an external app behaves, we built an operational wrapper around it. Based on our lab's internal operations records from November 2026, here is how PlAIground Lab built the "Gemini Supervisor System"—the very system that produced this batch of blog drafts.

### Upfront Input Packs and Supervisor Auto-Replies

According to our lab's internal operations records, we finalized the "Gemini Supervisor System" on November 27, 2026. It relies on two layers of defense:

First, **complete upfront preparation**. Before delegating any task to Gemini App, we assemble a complete brief and input pack—topics, structural rules, and verified internal facts—so the model has no reason to stop and ask for missing pieces.

Second, **supervisor intervention**. If a task still pauses with a question, it is never escalated to a human. Instead, our supervisor (the operator system) pulls the required context from our internal systems and answers on the spot, keeping the pipeline moving.

### Google Drive Handoff and 4-Hour Automated Harvesting

To avoid manual copy-pasting, we standardized the handoff layer. All finished outputs land in a single Google Drive folder named "Gemini 交接" (Gemini Handoff).

From there, an automated harvesting `cron` job runs every 4 hours. It scans the folder, routes each artifact to its corresponding content or engineering pipeline, and opens a Pull Request (PR) automatically. Whether the output is destined for the PlAIground Lab blog, our Axiom news site, or our YouTube news channel, everything flows through the same version-controlled PR process.

### Only QA-Consumed Output Counts

Self-reported completion is meaningless in automated pipelines. After a PR is opened, it goes through our internal QA verification. **Only outputs actually consumed and approved by QA count toward our burn rate**; unverified completions count for zero.

This draft library itself is a direct product of this workflow: our team prepared the topics and verified facts upfront, Gemini handled the drafting, and our QA layer handles final verification.

### Closing Thoughts

Turning an interactive AI app into a reliable production worker comes down to framing it with strict inputs, automated supervision, scheduled harvesting, and real QA gates. Explore more of our operational experiments at PlAIground Lab (plaigroundlab.com).

## 配圖提示詞
1. Clean isometric illustration of a glowing conveyor belt moving neat glowing document folders from a sleek glass kiosk into a cloud storage vault, where a small robotic inspector scans them with a soft green laser beam before sending them down branching tracks, modern tech editorial style, no text, no human faces.
2. Minimalist 3D diagram of a sturdy brass-and-glass mechanical relay switch routing luminous data packets around a pause icon, keeping a circular workflow loop glowing smoothly on a dark matte background, soft studio lighting, no text, no human faces.

## 來源清單
- PlAIground Lab 內部運維紀錄（2026 年 11 月）
- https://plaigroundlab.com

---

# 第 9 篇

## 標題
GPU 訓練的紀律比算力貴：LoRA 產線的入隊閘門與每 250 步存檔
Training Discipline Costs Less Than Compute: Queue Gates and 250-Step Checkpoints in Our LoRA Pipeline

## 欄目
AI 運維實錄

## SEO 關鍵字
RunPod GPU 訓練、LoRA 訓練紀律、雲端 GPU 預算控管、Checkpoint 存檔策略、AI 運維實錄

## meta 描述
雲端 GPU 算力燒錢往往不是因為顯卡貴，而是因為手滑與重訓。PlAIground Lab 公開 2026 年 11 月 RunPod LoRA 產線紀律，涵蓋入隊閘門、USD 50 額度池與預檢清單。

## 繁中全文

租用雲端 GPU 跑 LoRA 訓練時，大家最常盯著看的是每小時費率，但實際跑過幾輪就會發現：真正把帳單燒穿的，往往不是顯卡單價，而是人為失誤——忘記關機導致閒置計費、訓練到一半斷線沒有存檔點只好重來、或是拿錯資料集跑完才發現整批報廢。

在 PlAIground Lab，我們把這件事總結成一句話：GPU 訓練的紀律比算力本身更貴。以下整理我們在 2026 年 11 月定型的 RunPod 雲端 GPU 產線規範，看看我們怎麼用工程閘門把算力浪費降到最低。

### 入隊閘門與每 250 步存檔：禁止手動建機

根據本實驗室內部運維紀錄，我們的 RunPod 雲端 GPU 產線有一條鐵律：**所有訓練任務一律透過 `enqueue` 工具入隊，嚴禁手寫 YAML 設定檔或手動呼叫 API 建 pod。**

手動操作最大的問題在於容易漏掉參數或忘記設定清理邏輯。透過統一的入隊工具，每個任務在送出前都會被標準化包裝，確保環境一致。同時，我們強制規定訓練過程**每 250 步就存一個 checkpoint**。雲端環境偶爾會有網路波動或實例中斷，有了每 250 步的存檔機制，就算中途意外斷線，也不會面臨從頭重跑、算力全損的慘劇。

在資料集品質上，我們也踩過「先湊合著跑跑看」的坑。因此根據本實驗室內部運維紀錄，我們在 2026 年 11 月 24 日正式定版了一條鐵律：**LoRA 訓練資料集必須全部使用經過核准的定版圖才准開訓，嚴禁用未核准的圖片湊數。** 與其花算力去練一組之後一定會被退貨的模型，不如在開訓前就把資料門檻守死。

### USD 50 額度池與 Terminate 鐵律：把帳單鎖在安全區

成本控管不能靠「大家記得省著點用」，必須寫進系統規則裡。我們的雲端 GPU 預算採用預授權額度池機制，額度上限為 **USD 50**。只要在這個額度池內，符合規範的訓練任務可以順暢推進；一旦觸及上限需要加值，必須由人類親自進入 RunPod 介面操作，系統絕不自動扣款。

在實例管理上，我們同時執行兩條硬性規定：
1. **併發上限為 1：** 同一時間最多只跑 1 台 GPU，避免多個任務同時開機造成資源搶佔或帳單瞬間暴衝。
2. **收尾一律 `terminate` 而非 `stop`：** 任務跑完並取回成品後，pod 必須直接銷毀（terminate），絕不只做暫停（stop），徹底杜絕閒置磁碟與保留資源的隱性計費。

如果你也常在比較不同雲端 GPU 供應商的算力成本與計費陷阱，可以搭配我們實驗室開發的 ComputeQuote 工具一起看，先把單價算清楚，再用紀律把總價守住。

### 開訓前的六項預檢清單

就算過了入隊工具，在真正按下開訓前，我們還設了一道完整的「預檢清單」（Pre-flight Checklist）。根據本實驗室內部運維紀錄，這份清單涵蓋六個必查項目：
* **出貨檔案對齊：** 確認輸入與預期輸出路徑、檔名規則完全一致。
* **必要環境變數：** 檢查金鑰、路徑與執行參數是否齊全。
* **首幀與提示詞配對：** 確認每一筆訓練素材的對應標籤與提示詞沒有錯位。
* **LoRA 與基底模型相容性：** 避免把不匹配版本的權重硬接在一起開訓。
* **算圖參數確認：** 核對步數、解析度與存檔間隔設定。
* **提示詞核准狀態：** 確認所有使用的提示詞皆已通過審核，沒有混入草稿。

這六項檢查花不了幾分鐘，但只要攔下一次參數錯配，省下來的就不只是一次訓練的算力費，更是後續排查除錯的半天時間。

### 結語

雲端 GPU 讓小型團隊也能擁有強大的訓練能力，但沒有紀律的算力只會加速犯錯。透過 `enqueue` 閘門、每 250 步存檔、定版圖資料集鐵律，以及 USD 50 額度池與 `terminate` 清理機制，我們讓每一分算力都花在刀口上。更多實驗室的硬體與運維實錄，歡迎造訪 PlAIground Lab（plaigroundlab.com）。

## 英文版全文

When renting cloud GPUs for LoRA training, most teams fixate on hourly rates. In practice, what actually burns through budgets isn't the sticker price—it's operational sloppiness: forgotten idle pods, lost progress after a mid-run crash, or training on unapproved datasets that have to be discarded later.

At PlAIground Lab, we learned that training discipline is worth more than raw compute. Based on our lab's internal operations records from November 2026, here is how we locked down our RunPod GPU pipeline.

### Queue Gates, 250-Step Checkpoints, and Dataset Hygiene

Per our lab's internal operations records, our RunPod pipeline enforces a strict entry gate: **all jobs must go through our `enqueue` tool**. Hand-writing YAML configs or manually calling APIs to spin up pods is prohibited. Standardizing entry eliminates configuration drift and ensures cleanup hooks are always attached.

During training, we enforce **a checkpoint every 250 steps**. If a cloud instance drops mid-run, we resume from the last checkpoint instead of losing the entire compute spend.

On data quality, we established a hard rule on November 24, 2026: **LoRA datasets must consist exclusively of approved, finalized images**. Padding a dataset with unapproved images is strictly banned—burning compute on flawed inputs only guarantees a rework.

### The USD 50 Budget Pool and Terminate-Only Rule

Cost control has to be structural. Our cloud GPU spend operates on a pre-authorized pool capped at **USD 50**. Any top-up beyond that pool requires a human to intervene directly in the RunPod interface.

We also enforce two strict runtime limits:
1. **Concurrency cap of 1:** At most one GPU runs at any given time.
2. **Terminate, never stop:** Once a job finishes and artifacts are retrieved, the pod is terminated immediately rather than stopped, eliminating idle storage and reservation fees.

For readers tracking cloud GPU pricing alongside operational discipline, our ComputeQuote tool pairs well with these cost-control habits.

### The Six-Point Pre-Flight Checklist

Before any training run starts, our pipeline verifies six items:
* **Output file alignment**
* **Required environment variables**
* **First-frame and prompt pairing**
* **LoRA and base model compatibility**
* **Rendering and training parameters**
* **Prompt approval status**

Catching a single mismatch here saves both compute credits and hours of debugging.

### Closing Thoughts

Cloud GPUs give small labs serious horsepower, but without guardrails, they just help you make expensive mistakes faster. With queue gates, 250-step checkpoints, a USD 50 cap, and strict termination rules, our LoRA pipeline stays lean and predictable. Read more of our engineering logs at PlAIground Lab (plaigroundlab.com).

## 配圖提示詞
1. Sleek industrial isometric diagram of a single glowing GPU server rack inside a transparent containment chamber, with a glowing progress bar snapping neatly into checkpoint notches and a clean mechanical shutoff valve, dark charcoal background, technical illustration style, no text, no human faces.
2. Minimalist 3D visualization of a precision checklist gate made of brushed aluminum and glowing cyan glass scanning a neat stack of square image tiles before allowing them onto a luminous compute track, clean studio lighting, no text, no human faces.

## 來源清單
- PlAIground Lab 內部運維紀錄（2026 年 11 月）
- https://plaigroundlab.com

---

# 第 10 篇

## 標題
點數也是庫存：Flow 每日例行、圖庫優先政策，與「驗收只認三件事」
Credits Are Inventory: Daily Flow Routines, Library-First Policy, and Our Three-Point Acceptance Rule

## 欄目
AI 運維實錄

## SEO 關鍵字
Google Flow 點數管理、AI 影片素材產線、ffprobe 自動驗收、圖庫優先政策、AI 運維實錄

## meta 描述
生成式影片點數怎麼管才不浪費？PlAIground Lab 公開 2026 年 11 月內部運維紀錄，拆解圖庫優先政策、Google Flow 每日 18:00 例行計價追蹤與三點驗收鐵律。

## 繁中全文

在內容實驗室裡，生成式影片的點數（credits）很容易被當成「免費試玩券」，想到什麼就生成一段，月底才發現點數見底、真正要用的素材卻缺東缺西。

在 PlAIground Lab，我們把點數當成實體庫存來管理。每一點消耗都必須對應到明確的內容缺口，而且必須有客觀的技術驗收。這篇運維實錄整理我們在 2026 年 11 月跑順的影片與靜圖素材產線——包含圖庫優先政策、Google Flow 的每日例行管理，以及「只認三件事」的驗收鐵律。

### 圖庫優先、缺口才生成：別讓重複生成吃掉點數

我們的影片素材產線採行嚴格的「圖庫優先、缺口才生成」政策。每次有內容需求進來（例如支援我們 YouTube 新聞頻道的畫面需求），系統不會直接呼叫生成模型，而是先查自家圖庫的登記表。

只有當**連續兩輪**都在現有圖庫裡對不上需求時，產線才會判定為真正缺口，改走生成流程，並且在同一輪內完成執行。這樣既能最大化既有素材的複用率，又不會因為找不到圖而無限期卡住進度。

在水位管理上，我們把靜圖與動畫分開對待。根據本實驗室內部運維紀錄，靜圖產線自 2026 年 11 月 27 日起正式改為「需求制」——只針對指名的缺口進行補圖，不再為了囤貨而維持圖庫深度水位；而動畫素材因為製作週期與調度需求不同，則持續維持**至少 15 支**的庫存深度。

### Google Flow 每日 18:00 例行與模型計價追蹤

我們的 Google Flow 點數屬於單一合併池，管理方式是固定在**每日 18:00** 執行例行排程。除了盤點餘額與補齊動畫水位，這套例行程序還肩負一項重要任務：追蹤模型計價與生命週期變動。

根據本實驗室內部運維紀錄的實測計價：
* **Omni 1.1 Flash：** 以 720p 解析度生成 10 秒影片，扣除 **15 點**。
* **Omni 1.2 Flash：** 支援選擇 3–15 秒長度，以介面計價來看，生成 15 秒影片為 **60 點**。

由於 **Omni 1.1 Flash 訂於 2026 年 12 月 5 日停用**，我們已經在例行排程中標記：下一輪例行執行前，必須先驗證替代模型的實際計價，避免舊模型下線後，產線在不知情的狀況下自動切到高消耗方案，把合併池裡的點數瞬間抽乾。

### 驗收只認三件事，加上零 LLM 死腳本

跟其他產線一樣，我們完全不信任生成介面跳出來的「已完成」提示。我們的素材驗收鐵律只認三件事，**三者齊備才算正式交付**：
1. **點數餘額變化：** 確認點數池確實發生了對應的扣點。
2. **媒體庫出現新成品：** 確認成品已經實際寫入並出現在媒體庫清單中。
3. **下載後以 `ffprobe` 實測規格：** 檔案必須下載落地，並用 `ffprobe` 實測解析度、長度與編碼規格無誤。

為了讓這整套流程穩定運作，我們的產線執行器是**純標準函式庫、零 LLM 的死腳本**，前面再配上一道 **fail-closed（失敗即關閉）的入隊驗證器**。只要輸入參數有任何一項不合規、或前置條件沒過，驗證器會直接擋下任務，絕不讓有問題的請求跑去燒點數。

### 結語

把點數當庫存管、把模型停用日寫進排程、用 `ffprobe` 取代肉眼與口頭確認，這些做法看起來很樸素，卻是小型 AI 實驗室能長期穩定產出的關鍵。想看更多我們在內容產線與自動化運維上的真實紀錄，歡迎到 PlAIground Lab（plaigroundlab.com）探索更多文章。

## 英文版全文

In an AI content lab, video generation credits are easy to burn casually—until you run out right when a real production gap hits.

At PlAIground Lab, we treat generation credits as physical inventory. Every credit spent must map to a verified gap and pass objective technical checks. Based on our lab's internal operations records from November 2026, here is how we run our video and image asset pipeline.

### Library-First Policy and Separate Inventory Rules

Our video pipeline follows a strict "library-first, generate only on gap" policy. Whenever a visual need arises—such as assets for our YouTube news channel—the system checks our internal asset registry first. Only after **two consecutive rounds** fail to match an existing asset does the pipeline switch to generation, executing it within the same round.

We also split inventory rules by media type. Per our lab's internal operations records, as of November 27, 2026, static images moved to an on-demand model: we only fill named gaps and no longer maintain a standing buffer. Animations, however, maintain a minimum depth of **at least 15 clips**.

### Daily 18:00 Flow Routine and Model Pricing Checks

Our Google Flow credits sit in a single merged pool, managed via a scheduled daily routine at **18:00**. Beyond checking balances and animation depth, this routine tracks model pricing and deprecations.

From our lab's internal operations records, tested pricing stands at:
* **Omni 1.1 Flash:** 720p, 10-second video costs **15 credits**.
* **Omni 1.2 Flash:** 3–15 seconds selectable; UI pricing for 15 seconds is **60 credits**.

Because **Omni 1.1 Flash is scheduled for deprecation on December 5, 2026**, our next routine is flagged to verify replacement model pricing beforehand so the pipeline never silently drains the pool on a pricier tier.

### Three-Point Acceptance and Zero-LLM Execution

We never trust a UI "done" badge. Our acceptance iron rule recognizes only three proofs—all three must be present for a delivery to count:
1. **Verified credit balance change.**
2. **New asset appearing in the media library.**
3. **Local download verified via `ffprobe` for actual media specs.**

The pipeline executor itself is a **pure standard-library, zero-LLM script** guarded by a **fail-closed enqueue validator**. If any parameter or precondition fails, the job is rejected before a single credit is spent.

### Closing Thoughts

Treating credits like inventory, tracking model sunsets, and verifying files with `ffprobe` may sound unglamorous, but they keep a small AI lab running predictably. You can find more of our operational logs at PlAIground Lab (plaigroundlab.com).

## 配圖提示詞
1. Clean isometric illustration of a luminous digital warehouse storing neat rows of glowing film reels and crystal credit tokens, with a precision mechanical scanner checking each reel before moving it to a ready shelf, dark slate background, modern tech editorial style, no text, no human faces.
2. Minimalist 3D technical diagram of three synchronized check gates—a balance scale, a media vault, and a waveform oscilloscope—lighting up in soft emerald green as a translucent video cube passes through, clean studio lighting, no text, no human faces.

## 來源清單
- PlAIground Lab 內部運維紀錄（2026 年 11 月）
- https://plaigroundlab.com
===END===
