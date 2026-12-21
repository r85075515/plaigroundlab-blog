# PlAIground Lab 部落格長文草稿庫 batch3（10 篇｜2026-11-30）

# 第 1 篇

- **標題（繁中）**：驗成品，不驗自報：我們的多代理派工 QA 驗收紀律
- **英文標題**：Verify Artifacts, Not Self-Reports: Our Multi-Agent Dispatch and QA Discipline
- **欄目**：AI 運維實錄
- **SEO 關鍵字**：多代理系統, AI 派工, QA 驗收, 自動化產線, PlAIground Lab
- **meta 描述**：PlAIground Lab 公開內部多代理產線的 QA 驗收紀律：為什麼我們不採信 AI 工人的自報狀態，以及如何用檔案標頭、逾時改派與機器檢查守住交付品質。

## 繁中全文

在 PlAIground Lab 剛把多代理系統跑起來的那幾天，我們遇過一個非常典型、但也最容易被忽略的運維坑：工人回報「任務已完成」，看板上亮起綠燈，但實際打開成品一看，內容根本不對。根據本實驗室內部運維紀錄，我們甚至曾經因為只看檔名就判斷工人交付了正確內容，結果當場判錯。那次教訓讓我們同日就修正流程，並確立了整個實驗室至今最核心的一條鐵律——驗成品，不驗自報。

### 為什麼 AI 工人的「已完成」不能當真

當產線同時跑著多個自動化代理，每個代理都在回報進度、更新狀態、產出檔案時，營運者很容易產生一種錯覺：只要系統有回報，事情就做完了。但實務上，代理的自報狀態只代表「它認為自己跑完了某個步驟」，不代表檔案真的寫進對的地方、格式真的合規，或內容真的能用。

只看檔名判讀交付物，就是這種偷懶心態的延伸。檔名看起來像成品，不代表裡面的結構與狀態符合要求。同日更正之後，我們把驗證基準全面改成「讀取檔案標頭與實際內容」，也就是營運者必須親自驗證成品本身——包含檔案內容、看板現況、頁面現況與原始帳列，絕不單憑工人的文字回報就放行。

### 寫進制度的派工規則：第 3.5 條與逾時防線

靠人工提醒維持紀律撐不了幾天，所以我們在 2026 年 11 月 28 日正式上線了艦隊派工規則（第 3.5 條）。根據本實驗室內部運維紀錄，這條規則把過去踩過的坑直接轉成硬性參數，讓整個調度系統有明確的邊界：

1. **逾時自動改派**：任務被工人認領後，如果超過 2 小時沒有任何動靜，系統就會自動改派給其他可用工人，避免任務卡死在無回應的節點上。
2. **工時緩衝設計**：任務期限一律設為預估工時的 2 倍，給執行與重試留出合理空間，但不無限期等待。
3. **單一事實來源**：任務狀態一律以檔案標頭為準，不看對話紀錄裡的口頭回報。
4. **每日真實彙總**：每日彙總必須報出真實件數、最老待辦項目的等待時間，以及當下的閒置工人數，讓瓶頸無所遁形。

這套規則上線後，我們不需要再靠直覺猜測產線有沒有在動，只要看每日彙總與檔案標頭，就能立刻知道哪裡堵車。

### 「套用才算完成」：消滅假性交付

在程式與文件類的交付上，我們還多加了一條「套用才算完成」的規則。很多時候，代理把程式碼寫好、文件草稿產出，就把任務標成「已交付」，但這份產出既沒有合進目標專案，也沒有經過實際運行驗證，更沒有完成帳務核銷。

在 PlAIground Lab 的標準裡，停在「已交付」狀態的任務不算結案，反而會被系統釘住持續追蹤。只有當交付物實際套用到目標環境、驗證通過，並且正式銷帳之後，這張工單才算真正完成。這條規則大幅減少了「草稿堆滿資料夾，但線上環境毫無進展」的空轉現象。

### 全自動化驗收的日常：Axiom 新聞站的連續過關紀錄

如果說程式與文件需要人工把關「套用與銷帳」，那麼高頻產出的內容線就必須靠機器檢查守住底線。以我們自家的 Axiom 新聞站（可透過 plaigroundlab.com 造訪）為例，新聞卡產線採用全自動化驗收：每批 10 張卡在送出後，維護線會逐批跑過完整的機器檢查。

檢查項目非常具體，包含信任分數的各分項合計必須嚴格等於總分、摘要字數必須符合規範，以及來源連結必須與站上既有新聞卡零重疊。只要有任何一項沒過，整批就無法上架。根據本實驗室內部運維紀錄，2026 年 11 月 29 日一整天，新聞卡產線連續十九批全數一次通過機器檢查並順利上架。這並不是運氣好，而是前面把規格、檔案標頭與驗收邏輯鎖死之後，系統自然呈現的日常樣貌。

### 結語

多代理系統最迷人的地方是高併發產出，但最危險的地方也是高併發產出錯誤。與其花時間去調教 AI 讓它「講話更誠實」，不如從制度面承認自報狀態不可信，把所有力氣花在驗證成品本身。這套 QA 驗收紀律現在是 PlAIground Lab 所有產線的底層地基，未來無論我們再擴充多少代理，這條紅線都不會退讓。

---

## English Version

### Verify Artifacts, Not Self-Reports: Our Multi-Agent Dispatch and QA Discipline

When we first spun up our multi-agent system at PlAIground Lab, we hit a classic operational trap: a worker agent reported "task completed," the dashboard flashed green, yet the actual output was wrong. According to our internal operations logs, we even misjudged a delivery once simply because we checked the filename instead of the file itself. We fixed that mistake the very same day and established the core rule that still governs our lab today: verify the artifact, never the self-report.

#### Why "Completed" Means Nothing Without Inspection

Running multiple automated agents in parallel creates an illusion of progress. Status updates fly by, files appear in folders, and it is tempting to trust the summary. In reality, an agent's self-report only means it thinks it finished a step—not that the output is valid, properly formatted, or usable.

Judging deliverables by filenames was just another shortcut. After that incident, we shifted our verification baseline to inspecting file headers and actual artifacts. Operators now verify the real state of things—file contents, board status, live pages, and raw ledger rows—rather than taking any worker's word for it.

#### Codifying Discipline: Dispatch Rule 3.5

Relying on manual reminders does not scale. On November 28, 2026, we rolled out Fleet Dispatch Rule 3.5. Per our internal operations logs, this rule turned our hard-won lessons into strict system parameters:

1. **Auto-reassignment**: If a claimed task shows no activity for 2 hours, it is automatically reassigned to another worker.
2. **Deadline buffer**: Every task deadline is set to 2x its estimated effort.
3. **Header as truth**: Task status is determined strictly by the file header, never by chat logs.
4. **Honest daily digests**: Daily summaries must report actual completed counts, the oldest pending item, and the number of idle workers.

#### "Applied Means Done"

For code and documentation, we enforce an additional rule: "applied means done." Agents love marking a task as "delivered" the moment a draft or patch is generated. At PlAIground Lab, anything stuck in "delivered" is pinned and tracked relentlessly. A task is only closed once the deliverable is applied to its target environment, verified, and formally reconciled.

#### Automated QA in Action at Axiom News

For high-frequency content, machine verification carries the load. On our in-house Axiom News site (accessible via plaigroundlab.com), every batch of 10 news cards goes through automated maintenance checks before publishing. The script verifies that trust score sub-components sum exactly to the total score, summary word counts meet specs, and source URLs have zero overlap with existing cards. According to our internal operations logs, on November 29, 2026, the pipeline passed 19 consecutive batches on the first try.

#### Closing Thoughts

High-concurrency AI output is only valuable when errors are caught before they compound. Instead of hoping agents report honestly, we assume self-reports are unreliable and build every workflow around artifact verification.

---

## 配圖提示詞

1. Isometric technical illustration of an automated quality assurance assembly line for digital documents, glowing geometric data cards passing through laser inspection scanners, clean minimalist blueprint aesthetic, deep navy and cyan palette, no text, no human figures.
2. Minimalist flat-lay photography of a dark matte desk with translucent glass layers representing file headers and verification checkpoints, soft rim lighting in amber and teal, ultra-sharp macro focus, clean modern tech lab atmosphere, no text, no faces.

## 來源清單

- PlAIground Lab 內部運維紀錄（2026 年 11 月）；https://plaigroundlab.com

---

# 第 2 篇

- **標題（繁中）**：新聞不是論文摘要：我們的新聞卡可讀性規格是怎麼迭代出來的
- **英文標題**：News Is Not an Academic Abstract: How We Iterated Our News Card Readability Spec
- **欄目**：AI 運維實錄
- **SEO 關鍵字**：新聞可讀性, AI 內容編輯, Axiom 新聞站, 提示詞規格, PlAIground Lab
- **meta 描述**：Axiom 新聞站早期的新聞卡寫得像論文摘要，非專科讀者根本看不懂。這篇記錄 PlAIground Lab 導入可讀性條款 v1.1 與人工閘門的實戰迭代過程。

## 繁中全文

我們自家的 Axiom 新聞站剛開始穩定產出雙語新聞卡時，機器檢查幾乎批批過關，但我們自己回頭當讀者瀏覽頁面時，卻發現一個很致命的問題：這些新聞卡寫得太像學術論文的摘要了。標題堆滿模型名稱與專有名詞，摘要第一句就在交代研究方法或實驗參數，非專科背景的讀者點進來，根本看不懂這件事跟自己有什麼關係。

### 拆解病灶：為什麼 AI 預設愛寫論文腔

當我們把科技新聞或研究發布交給大型語言模型濃縮時，模型很自然會去抓原文裡資訊密度最高的名詞——例如某個新架構的代號、某個基準測試的參數，或是論文作者的名字。這種寫法對圈內研究員來說或許精準，但對來 plaigroundlab.com 生態系看科技動態的一般讀者而言，卻是一道極高的閱讀門檻。

新聞的本質不是幫論文做目錄，而是幫讀者快速判斷「這件事重不重要、跟我有沒有關」。如果讀者必須先查完三個縮寫才能看懂第一句話，這張新聞卡在功能上就是失敗的。

### 可讀性條款 v1.1：把標準壓縮成一句話

為了解決這個問題，根據本實驗室內部運維紀錄，我們在 2026 年 11 月 29 日 15:31 正式實施「可讀性條款 v1.1」。這份規格書沒有寫成落落長的寫作手冊，而是直接定下四條硬規則：

1. **改用新聞白話體**：標題與摘要必須在開頭直接交代「誰、發生什麼事、為什麼跟讀者有關」。
2. **四項開頭禁令**：嚴禁以研究方法、模型名稱、作者名或實驗參數作為標題或摘要的開頭。
3. **術語即時翻譯**：專業術語第一次出現時，必須立刻附上一句白話解釋。
4. **一句話自檢標準**：非專科讀者讀完標題加上摘要第一句，能不能立刻說出「這件事跟我有什麼關係」？如果不能，這張卡就直接退回重寫。

把標準收斂到這四條之後，操作員在審查時不再需要憑感覺爭論「文筆好不好」，只要對照開頭有沒有犯禁令、第一句有沒有交代關聯性，就能在幾秒內做出判決。

### 從全數重寫到「零重寫」，再到再次反彈

新規則上線後，我們在組裝新聞卡之前加了一道人工閘門，由操作員逐卡檢查並重寫。根據本實驗室內部運維紀錄，這條曲線的變化非常有意思：

*   首批換軌的 **batch177**，10 張卡全數重寫，沒有一張原稿直接過關。
*   隨著我們把規則回饋到產線流程，重寫數量開始明顯下降：**batch180** 只需要重寫 2 張，**batch186** 為 5 張。
*   到了 **batch187**，我們終於迎來換軌以來的第一批「零重寫」——Gemini 產出的原稿 10 張全數直接合規，不需要人工動刀。

如果故事停在 batch187，這會是一篇很完美的「自動化大勝利」文章。但真實的運維現場沒那麼童話。緊接著的 **batch188**，重寫數又瞬間彈回 10 張全數重寫。

### 波動才是常態：為什麼人工閘門不能撤

batch187 到 batch188 的劇烈震盪，給了 PlAIground Lab 一個非常清楚的訊號：即使規格寫得再明確，模型原稿的品質依然會隨題材、來源文本與當次生成狀態出現明顯波動。偶爾出現一批「零重寫」，只代表上限達到了，不代表下限已經鎖死。

因此，我們決定保留這道人工重寫與審查閘門，而且每一批經過可讀性重寫的新聞卡，依然必須送回維護線逐卡驗收合格才能上架，確保改寫後的字數、分數與結構沒有走樣。

### 結語

經營 AI 內容產線，最容易犯的錯就是看到一次「零人工介入」的完美批次，就急著把質檢關掉。對 PlAIground Lab 而言，可讀性條款 v1.1 的價值不只是教會模型怎麼說人話，更是建立一套可重複執行的驗收標準，讓我們在模型狀態飄移時，依然能把一致的閱讀體驗交到 Axiom 新聞站的讀者手上。

---

## English Version

### News Is Not an Academic Abstract: How We Iterated Our News Card Readability Spec

When our in-house Axiom News site first achieved steady bilingual news card production, automated checks were passing batch after batch. Yet when we read the live pages as ordinary readers, we spotted a glaring flaw: the cards read like academic abstracts. Headlines were stuffed with model names and jargon, and lead sentences opened with methodologies or experimental parameters. A non-specialist reader had no idea why the story mattered to them.

#### Diagnosing the "Paper Voice"

When asked to summarize tech news, large language models naturally gravitate toward dense technical nouns—architecture codenames, benchmark metrics, or researcher names. That might work for a peer-reviewed journal index, but for readers visiting the PlAIground Lab ecosystem (via plaigroundlab.com) to stay informed, it creates immediate friction.

#### Readability Clause v1.1

According to our internal operations logs, we rolled out Readability Clause v1.1 on November 29, 2026, at 15:31. Instead of a bloated style guide, we enforced four strict rules:

1. **Plain news style**: Headlines and summaries must open with who did what, and why it matters to the reader.
2. **No jargon leads**: Opening with a research method, model name, author name, or experimental parameter is strictly banned.
3. **Inline plain explanations**: Any technical term must be paired with a one-sentence plain-language explanation on first mention.
4. **The one-sentence test**: After reading the headline and the first sentence of the summary, can a non-specialist explain how this affects them? If not, rewrite it.

#### From 10 Rewrites to Zero—and Back to 10

Operators applied this spec as a pre-assembly gate. Per our internal operations logs, the trajectory was revealing:

*   **batch177** (the first batch under the new rule): all 10 cards required full rewrites.
*   **batch180**: dropped to just 2 rewrites.
*   **batch186**: 5 rewrites.
*   **batch187**: our first "zero-rewrite" batch since the switch—every single Gemini draft passed out of the box.

Then came **batch188**, which snapped right back to 10 out of 10 rewrites.

#### Why the Human Gate Stays

That swing from batch187 to batch188 proved a vital operational lesson: model output quality fluctuates. A single zero-rewrite batch shows what is possible, not what is guaranteed. At PlAIground Lab, every readability rewrite still goes through line-by-line maintenance verification before publishing. Specs define the bar, but the human gate keeps quality consistent when the model drifts.

---

## 配圖提示詞

1. Minimalist editorial illustration showing a dense tangled geometric block transforming into a clean, streamlined translucent ribbon passing through a precision optical lens, warm off-white background with slate blue and coral accents, no text, no human figures.
2. Overhead studio photo of translucent index cards arranged in two neat rows on a dark charcoal surface, one side cluttered with complex abstract wireframes and the other side clean and balanced with simple glowing lines, soft directional lighting, no text, no faces.

## 來源清單

- PlAIground Lab 內部運維紀錄（2026 年 11 月）；https://plaigroundlab.com

---

# 第 3 篇

- **標題（繁中）**：把真新聞誤判成假新聞之後：我們的判偽勘誤與黑名單治理
- **英文標題**：After Mistaking Real News for Fake News: Our Fact-Check Errata and Blacklist Governance
- **欄目**：AI 運維實錄
- **SEO 關鍵字**：事實查核, 黑名單治理, AI 幻覺防範, 勘誤機制, PlAIground Lab
- **meta 描述**：PlAIground Lab 曾因「數字太誇張、名稱太奇特」把兩則真實的 SpaceX 新聞誤判為疑似編造。這篇記錄我們如何翻盤勘誤，並重寫判偽與黑名單制度。

## 繁中全文

做 AI 內容產線久了，大家都會對「幻覺」高度警戒，甚至警戒到矯枉過正。2026 年 11 月 29 日，PlAIground Lab 就發生過一次讓我們立刻停下來檢討制度的誤判事件：我們把兩則貨真價實的大新聞，當成了 AI 編造的假新聞，還照著新聞站的黑名單把它們貼上了「疑似編造」的標籤。

### 翻車現場：兩則被「直覺」槍斃的新聞

根據本實驗室內部運維紀錄，事件發生在 2026 年 11 月 29 日，當時我們的 YouTube 新聞頻道正在交付劇本研究包 EP8。編輯台依照自家 Axiom 新聞站（plaigroundlab.com）既有黑名單的紀錄，主動把研究包裡的兩則新聞標記為「疑似編造」：

*   第一則是 FCC 核准 SpaceX 的軌道資料中心衛星案。
*   第二則是 SpaceX 在亞利桑那州 Cochise County 的「Colossus 3」資料中心案。

當時之所以被判進黑名單，理由聽起來非常「合理」：裡面的數字太誇張、專案名稱太奇特，看起來就像大型語言模型胡謅出來的科幻情節。

### 一手核實翻盤：現實比幻覺更誇張

幸好我們的 YouTube 線 QA 沒有直接照單全收，而是堅持回到一手來源逐項核實。結果查完之後，結論徹底翻盤——這兩則全部都是真新聞。

根據本實驗室內部運維紀錄所彙整的一手核實結果：

1. **SpaceX 軌道資料中心衛星案**：經 WSJ、CNN、TechCrunch、Spaceflight Now 等媒體證實確有其事，源於 2026 年 11 月 25 日的 FCC 命令，規劃軌道高度為 500–1,002 公里，首星期限為 2033 年 11 月 25 日，全數部署期限為 2040 年 11 月 25 日。
2. **亞利桑那州「Colossus 3」資料中心案**：經 AZCentral 於 2026 年 11 月 26 日的報導證實，該案佔地 747 英畝、規劃電力規模達 6 GW、投資金額高達 USD 50B、配套電網升級費用為 USD 3.6B，且亞利桑那州檢察長 Kris Mayes 也已對此公開發聲。

看著這些被一手媒體白紙黑字證實的數字，我們才意識到自己犯了什麼錯：我們把「聽起來不可思議」直接等同於「AI 造假」。

### 落勘誤檔、立新規：黑名單不能靠感覺寫

發現誤判後，Axiom 新聞站的維護線立刻落了一份正式勘誤檔，並把這起事件轉化為新的治理規則。根據本實驗室內部運維紀錄，新規只有一個核心原則：**判偽與列入黑名單，必須先經一線媒體或官方來源一手核實「查無此事」才成立；數字誇張與名稱奇特，一概不構成判偽依據。**

同時，我們也把先前批次中以這兩題為由排除的紀錄全數作廢，不讓錯誤的黑名單繼續汙染後續產線。黑名單原本是為了擋掉假資訊，如果黑名單本身沒有經過嚴格舉證，它反而會變成系統性的盲區。

### 新規上路後的第一次壓力測試：EP9

這套新規則很快就在下一包劇本研究包上接受了檢驗。根據本實驗室內部運維紀錄，後續交付的 EP9 研究包中，收錄的 8 則新聞經過核實全數真實；而文件中出現的 13 處「未核實」標記，經追查全數屬於「當下檢索工具未載明細節」，而不是內容造假。

這就是我們想要的分級精度：把「確實造假」與「目前查不到細節」嚴格切開。前者進黑名單，後者老實標註「未核實」並交由後續查證，絕不混為一談。

### 結語

防範 AI 幻覺不能靠「疑罪從有」的直覺，因為真實世界的科技新聞往往比模型編出來的還要瘋狂。這次把真新聞誤判成假新聞的經歷，讓 PlAIground Lab 補齊了事實查核的最後一塊拼圖——無論是要採信一則新聞，還是要槍斃一則新聞，都必須拿出一手證據。

---

## English Version

### After Mistaking Real News for Fake News: Our Fact-Check Errata and Blacklist Governance

Running an AI content pipeline makes you hyper-vigilant about hallucinations—sometimes to a fault. On November 29, 2026, PlAIground Lab hit a humbling governance snag: we flagged two completely real, major news stories as suspected AI fabrications based on our own blacklist.

#### The False Positive

According to our internal operations logs, during the delivery of EP8 for our YouTube news channel's script research package, the editorial desk followed our Axiom News site (plaigroundlab.com) blacklist and self-flagged two items as "suspected fabrications":

1. An FCC approval for SpaceX's orbital data center satellite project.
2. SpaceX's "Colossus 3" data center project in Cochise County, Arizona.

The rationale seemed sensible at the time: the numbers looked absurdly large, and the names sounded too bizarre to be real.

#### Primary Sources Overturned the Verdict

Fortunately, our YouTube QA line refused to accept the flag at face value and verified both stories against primary sources. The verdict flipped completely—both were real.

Per our internal operations logs:
*   **SpaceX Orbital Data Center Satellites**: Confirmed by WSJ, CNN, TechCrunch, and Spaceflight Now—backed by a November 25, 2026 FCC order, 500–1,002 km orbital altitude, first satellite deadline November 25, 2033, and full deployment by November 25, 2040.
*   **Colossus 3 in Arizona**: Confirmed by AZCentral on November 26, 2026—spanning 747 acres, 6 GW capacity, USD 50B investment, USD 3.6B in grid upgrades, with public statements from Arizona Attorney General Kris Mayes.

#### Rewriting Blacklist Governance

Our Axiom News maintenance line immediately filed an errata record and enacted a strict new rule: **a story can only be marked false or blacklisted after primary verification from tier-one media or official sources confirms it does not exist.** Wild numbers and strange names are no longer valid grounds for rejection. All prior exclusions tied to these two stories were voided.

#### Testing the New Rule on EP9

The new governance passed its next test cleanly. In the following EP9 research package, all 8 stories were verified as real, and all 13 "unverified" tags accurately reflected missing details in search retrieval rather than fabrication. Separating "proven false" from "not yet retrieved" keeps our pipeline honest.

#### Closing Thoughts

Fighting AI hallucination with gut instinct backfires because real-world tech news is often stranger than fiction. At PlAIground Lab, rejecting a story now requires the exact same burden of proof as publishing one.

---

## 配圖提示詞

1. Conceptual minimalist illustration of a magnifying glass examining two glowing orbital rings and a geometric desert grid, shifting from red warning light to verified emerald green light, dark slate background, clean vector style, no text, no faces.
2. Abstract architectural photography of balanced glass scales resting on a dark stone slab, refracting crisp beams of light to represent objective verification and evidence, moody studio lighting, high contrast, no text, no human figures.

## 來源清單

- PlAIground Lab 內部運維紀錄（2026 年 11 月）；https://plaigroundlab.com

---

# 第 4 篇

- **標題（繁中）**：額度不會自己燒完：看門狗、軌跡日報與復燒令
- **英文標題**：Quotas Don't Burn Themselves: Watchdogs, Trajectory Digests, and Re-Burn Orders
- **欄目**：AI 運維實錄
- **SEO 關鍵字**：AI 額度管理, 自動化監控, 看門狗腳本, 產線調度, PlAIground Lab
- **meta 描述**：付費訂閱的 AI 週額度放到重置過期就是浪費。PlAIground Lab 公開 Gemini 週額度池的兩層自動監控機制：每日軌跡日報、2 小時看門狗與凌晨復燒令實錄。

## 繁中全文

很多人用 AI 訂閱最怕的是「額度不夠用」，但在自動化產線裡，另一種更隱蔽的虧損是「額度沒用完就重置了」。只要某天排程停擺、工人閒置，付了錢的週額度就會在重置瞬間歸零。為了讓每一分訂閱資源都轉化成實際資產，PlAIground Lab 為 Gemini 週額度池建了一套兩層自動監控系統。

### 第一層：每天 10:00 的「軌跡日報」

第一層監控負責看大趨勢。系統每天 10:00 會自動讀取 Gemini 週額度池的已用百分比，計算過去的燃燒速率，並推估到下一次重置時間點的水位。

根據本實驗室內部運維紀錄，2026 年 11 月 29 日的軌跡日報就曾精準抓出進度落後：當天 Gemini 週額度池已用 48%，過去 48 小時的燃燒速率為每日 16.4%，系統推估到 2026 年 12 月 1 日 06:07 重置時，最終水位僅約 81%，距離我們自設的 95% 目標還差了約 14 個百分點。日報當場加註警示回報，提醒調度端不能再按原速度慢跑。

### 第二層：每 2 小時巡邏的「燒額度看門狗」

日報看的是長線水位，但如果產線在半夜突然卡住，等到隔天早上 10:00 才發現就太晚了。因此我們設了第二層「燒額度看門狗」，約每 2 小時自動檢查三路產出：

1. **Mac 自動執行器**的運作紀錄
2. **文字產線收割夾**的新增檔案
3. **Flow 與動畫交付紀錄**

判定邏輯很單純：只要三路之中有任何一路在過去 2 小時內有產出，就算產線健康；但如果三路同時零產出，而且距離重置時間已經不到 3 小時，看門狗就會直接發出「復燒令」催產。

### 實戰紀錄：凌晨 03:53 的復燒令

這套機制不是寫好看的，它真的在深夜救過產線。根據本實驗室內部運維紀錄，2026 年 11 月 30 日凌晨 03:53，燒額度看門狗就實際發出了一次復燒令——當時監控到 Gemini 週額度池在該時間窗的已用量為 0%，距離 06:07 重置只剩約 2.2 小時，且 Mac 自動執行器、文字產線收割夾、Flow 與動畫交付紀錄三路皆為零產出。復燒令發出後，產線隨即依照既定配比開產，把最後這段窗口救了回來。

### 配套鐵律：絕不「為了燒而燒」

看到這裡，讀者可能會問：一直催著把額度燒到 95%，會不會反而生出一堆垃圾內容？這正是我們設下兩條配套原則的原因：

*   **只認有效燃燒**：系統計算燃燒量時，只認「QA 通過並被取用」的件數，完全不認原始產出。如果代理生了一堆不合格的廢稿，帳面上不算燒掉額度，逼著產線必須兼顧品質。
*   **資產優先配比**：啟動復燒時，主力全部放在會留下長期資產的產線，例如 plaigroundlab.com 的 Blog 草稿庫與 YouTube 新聞頻道的劇本研究包；至於 Axiom 新聞站的新聞卡，一律只照既定配額生產，絕不為了消耗額度而回灌衝量。

### 結語

訂閱制 AI 工具的成本結構很像機票座位，時間一到沒坐滿就是永久沉沒成本。透過軌跡日報抓趨勢、看門狗守深夜、再用 QA 有效件數鎖死品質，PlAIground Lab 把「消耗額度」變成了一套可預測、可累積長期資產的運維工程。

---

## English Version

### Quotas Don't Burn Themselves: Watchdogs, Trajectory Digests, and Re-Burn Orders

Most AI subscribers worry about hitting rate limits. In an automated content lab, however, an equally costly mistake is letting paid weekly quotas expire unused. Whenever a schedule stalls or workers sit idle, that unused capacity vanishes at reset. To turn every cycle into tangible assets, PlAIground Lab built a two-layer automated monitoring system for our Gemini weekly quota pool.

#### Layer 1: The 10:00 AM Trajectory Digest

The first layer tracks the macro pace. Every day at 10:00, the system calculates the used percentage of the Gemini weekly quota pool, measures the recent burn rate, and projects the final level at reset.

According to our internal operations logs, the November 29, 2026 digest flagged a clear shortfall: the Gemini weekly quota pool stood at 48% used, burning at 16.4% per day over the prior 48 hours. At that pace, it would only hit roughly 81% by the December 1, 2026 (06:07) reset—about 14 percentage points short of our 95% target. The digest immediately appended a warning to trigger pace adjustments.

#### Layer 2: The 2-Hour Burn Watchdog

Daily digests catch slow trends, but overnight stalls need faster intervention. Our second layer—the burn watchdog—checks three output streams roughly every 2 hours: the Mac auto-runner, the text pipeline harvest folder, and Flow/animation delivery logs. If any stream produces output within 2 hours, the system is healthy. If all three hit zero output with less than 3 hours left before reset, the watchdog fires a "re-burn order."

#### Live Fire: The 03:53 AM Re-Burn Order

Per our internal operations logs, this fired in production on November 30, 2026, at 03:53. The Gemini weekly quota pool showed 0% usage in the current window, roughly 2.2 hours remained until the 06:07 reset, and all three streams were silent. The re-burn order went out, and the pipeline spun up on schedule.

#### Guardrails Against Junk Output

Chasing a 95% target without guardrails invites spam. We enforce two strict rules: first, burn metrics only count deliverables that pass QA and get consumed—raw drafts count for nothing. Second, re-burn capacity goes strictly into long-term assets like the plaigroundlab.com Blog draft library and YouTube news channel script packages. Axiom News cards stay strictly on their daily quota and are never padded just to burn credits.

#### Closing Thoughts

Unused subscription capacity is a sunk cost. By pairing trajectory forecasts with an overnight watchdog and strict QA accounting, PlAIground Lab turns quota utilization into steady asset accumulation.

---

## 配圖提示詞

1. Sleek futuristic dashboard visualization of a glowing circular fuel gauge and a rising trajectory curve over a dark obsidian grid, subtle amber alert pulse transitioning to steady cyan flow, minimalist data design, no text, no numbers, no faces.
2. Minimalist 3D render of three parallel optical fiber channels feeding into a central geometric reservoir, soft neon blue and warm gold illumination, clean industrial tech aesthetic, dark background, no text, no human figures.

## 來源清單

- PlAIground Lab 內部運維紀錄（2026 年 11 月）；https://plaigroundlab.com

---

# 第 5 篇

- **標題（繁中）**：不是一桶額度，是五個池：我們的訂閱與額度分池管理
- **英文標題**：Not One Bucket, Five Pools: How We Manage Separate AI Subscriptions and Quotas
- **欄目**：AI 運維實錄
- **SEO 關鍵字**：AI 訂閱管理, 額度分池, Google AI Pro, Gemini API, PlAIground Lab
- **meta 描述**：把不同 AI 訂閱的額度混在一起算，只會做出錯誤決策。PlAIground Lab 公開內部五個獨立資源池的分帳邏輯、消耗順序與「引數字必標池」的 QA 鐵律。

## 繁中全文

很多剛開始搭建多模型工作流的人，習慣把所有 AI 工具的帳單與額度當成「一大桶運算資源」來看。但實際跑進日常運維就會發現，每個平台的計費方式、重置週期與適用場景完全不同。在 PlAIground Lab，我們把現有的 AI 資源嚴格切分成五個互不相通的池，因為只要一混算，調度決策就會立刻出錯。

### 實驗室的五個獨立資源池

根據本實驗室內部運維紀錄，目前我們日常調度的資源分為以下五個獨立池：

1. **Google AI Pro 訂閱池**：首年費用為 NT$3,250、次年為 NT$6,500，內容包含 Gemini App 高額度、5 TB 雲端儲存、Colab 每月 200 個運算單元與 Flow 點數；其中搭配的 Antigravity 額度則是每 5 小時刷新一次。
2. **Gemini API 預付桶**：這個池是獨立儲值的 USD 5，根據 2026 年 11 月 27 日的實讀紀錄，餘額為 USD 3.97。它的定位非常明確——只做系統的指揮調度，絕不拿來跑大量生產生成，避免把現金餘額瞬間燒穿。
3. **Grok 共用池**：Chat 與 Imagine 共用同一個額度池，因此在報表上必須加總成一個數字呈報；至於 Grok Bot 則另外計算，只列在子表裡。這個池的用量於每週日 09:00 重置。
4. **Colab 運算單元**：雖然隨訂閱每月配發，但在算力排程上獨立計算，與對話或文字額度完全分開。
5. **Muse Fleet 免費工人額度**：這組免費額度負責承接適合的自動化任務，是我們壓低邊際成本的重要緩衝。

### 消耗原則：最早重置的先燒

面對五個不同週期的池，最常見的直覺錯誤是「挑剩最多的先燒」。但我們在實務上定下的消耗原則恰好相反：**最早重置的先燒**。

道理很簡單：一個每 5 小時刷新或每週日 09:00 重置的池，如果不優先消耗，時間一到額度就蒸發了；相對地，現金儲值的 Gemini API 預付桶（2026 年 11 月 27 日餘額 USD 3.97）不會過期，本來就該留到最關鍵的指揮調度任務再用。就像我們在 plaigroundlab.com 旗下營運 ComputeQuote 時強調看清硬體算力單位一樣，管訂閱額度也必須看清「有效期限」與「計量單位」。

### 一次「串池」事故立下的 QA 鐵律

分池管理不只是為了省錢，更是為了確保對外與對內的數據誠實。根據本實驗室內部運維紀錄，我們曾經發生過一次彙總口徑失誤：有人在寫文章時，把 Grok 共用池的成果數字，不小心串進了講 Gemini 池的段落裡。

這起錯誤在發布前被 Blog 線 QA 直接抓了出來。從那次之後，PlAIground Lab 立下了一條不可妥協的規矩：**用量表必須逐池分列、逐池標註日期，任何彙總數字都要能拆回原池；而在文章或報告裡引用任何額度與用量數字，一律必須標明所屬的池與日期。**

### 結語

工具越多，帳目越容易糊成一團。把一桶模糊的「AI 額度」拆解成五個邊界清晰的資源池，讓每一筆消耗都有歸屬、有日期、有優先順序，這就是 PlAIground Lab 能在有限預算下穩定驅動多條自動化產線的真正秘密。

---

## English Version

### Not One Bucket, Five Pools: How We Manage Separate AI Subscriptions and Quotas

When teams start building multi-model workflows, it is tempting to treat all AI subscriptions as one giant bucket of compute. In day-to-day operations, however, every platform has different billing mechanics, reset schedules, and ideal use cases. At PlAIground Lab, we strictly separate our AI resources into five non-interchangeable pools—because mixing them leads straight to bad routing decisions.

#### Our Five Resource Pools

According to our internal operations logs, our active pools are structured as follows:

1. **Google AI Pro Subscription Pool**: Priced at NT$3,250 for the first year and NT$6,500 for the second year, bundling high Gemini App limits, 5 TB of storage, 200 monthly Colab compute units, and Flow credits, while its Antigravity quota refreshes every 5 hours.
2. **Gemini API Prepaid Bucket**: Funded with USD 5, with an actual read balance of USD 3.97 on November 27, 2026. Its role is strictly restricted to orchestration and dispatch—never bulk content generation.
3. **Grok Shared Pool**: Chat and Imagine share one pool and must be summed into a single reported figure, while Grok Bot is tracked separately in a sub-table. This pool resets every Sunday at 09:00.
4. **Colab Compute Units**: Allocated monthly with the subscription, tracked independently for compute workloads.
5. **Muse Fleet Free Worker Quotas**: Used to absorb suitable automated tasks and keep marginal costs low.

#### The Burn Priority: Earliest Reset First

Instead of burning whichever pool has the largest remaining balance, our rule is simple: **burn whichever resets earliest.** Quotas that refresh every 5 hours or every Sunday at 09:00 vanish if unused, whereas a prepaid balance like our Gemini API bucket (USD 3.97 as of November 27, 2026) does not expire and should be reserved for orchestration. Just as we emphasize transparent unit tracking on ComputeQuote (part of the plaigroundlab.com ecosystem), subscription ops require respecting expiration windows.

#### The "Cross-Pool" QA Rule

Per our internal operations logs, an earlier summary once accidentally mixed output metrics from the Grok pool into an article discussing the Gemini pool. Our Blog QA caught it before publication and established a permanent rule: usage tables must list every pool separately with dates, any rolled-up figure must be traceable back to its source pool, and every cited metric must state both its pool and date.

#### Closing Thoughts

More tools make accounting messier. Breaking one vague "AI budget" into five clearly bounded pools is how PlAIground Lab keeps multiple automated pipelines running reliably on a disciplined budget.

---

## 配圖提示詞

1. Minimalist isometric 3D illustration of five distinct translucent glass vessels of different sizes and heights holding glowing liquids in cyan, amber, emerald, violet, and silver, arranged neatly on a dark matte laboratory bench, no text, no numbers, no faces.
2. Clean geometric diagram aesthetic showing five separate parallel pipelines with distinct flow valves and glowing clockwork rings, dark navy background with crisp metallic accents, modern systems architecture feel, no text, no human figures.

## 來源清單

- PlAIground Lab 內部運維紀錄（2026 年 11 月）；https://plaigroundlab.com

===END===

# 第 6 篇

**標題（繁中）**：Colab 運算單元怎麼花：把訂閱附贈的 GPU 時間用在刀口上  
**英文標題**：Spending Colab Compute Units Wisely: Putting Bundled GPU Time to Work on Production Pipelines  
**欄目**：AI 運維實錄  
**SEO 關鍵字**：Colab 運算單元、Google AI Pro 訂閱、AI 影片產線、GPU 成本控制、PlAIground Lab  
**meta 描述**：Google AI Pro 每月附贈 200 個 Colab 運算單元，PlAIground Lab 實測如何靠定版配方與小額探路，把主播影片管線壓到現金支出 USD 0。

---

## 繁中全文

每個月帳單扣款時，很多人只記得看聊天介面還剩多少額度，卻忽略訂閱裡附贈的另一塊算力。在 PlAIground Lab 的 2026 年 11 月運維帳本上，我們把 Google AI Pro 訂閱每月配發的 200 個 Colab 運算單元（出自本實驗室內部運維紀錄，屬於獨立計算的「Colab 運算單元」池，不與 Gemini App 的「Gemini 週額度池」混算）當成主力生產資源來排班。結果很直接：我們的 YouTube 新聞頻道主播影片管線全程跑在這批 Colab 運算單元上，整條線的額外現金支出是 USD 0。這不是靠撿便宜硬撐，而是把「怎麼花免費附贈的 GPU 時間」當成嚴肅的運維功課來做。

### 為什麼要把 Colab 運算單元獨立建帳

剛開始營運多條 AI 產線時，最容易犯的錯就是把所有訂閱資源混成一筆糊塗帳，覺得反正都是同一個 Google 帳號下的東西。根據本實驗室內部運維紀錄（2026 年 11 月），Google AI Pro 訂閱每月配發的 200 個 Colab 運算單元是完全獨立的額度池，與 Gemini 週額度池分開計算，也不會跟 Gemini API 預付桶互相抵扣。

這件事對運維排程有兩個實際影響。第一，這 200 個 Colab 運算單元會按月過期，放著不用不會累積到下個月，等於白白蒸發；第二，一旦在筆記本裡無節制地試跑重模型或開著執行階段忘記關，額度見底的速度比想像中快得多。因此我們在 PlAIground Lab 的內部分工裡，把 Colab 運算單元池明確劃給「需要 GPU 推論、但不需要 24 小時常駐伺服器」的批次任務，讓它跟日常文字對話與 API 呼叫徹底解耦。

### 把配方定版，才配得上進 Colab 產線

訂閱附贈的算力最怕拿來做「漫無目的的試錯」。今天看到一個新開源模型就拉進筆記本跑環境安裝，明天換一個參數又重跑十遍，還沒產出半支能上線的成品，當月 200 個 Colab 運算單元就先燒掉一大半。

我們在 YouTube 新聞頻道的主播影片管線上採取完全相反的做法：先定配方，再進穩定排程。根據本實驗室內部運維紀錄，這條主播影片管線涵蓋定版靜圖、圖生影片與換臉合成，全部都在 Colab 筆記本裡完成，並且在 2026 年 11 月 24 日正式將整套配方定版。定版之後，我們不再每集換工具、不再臨時改流程，而是重複執行同一套驗證過的腳本。因為不需要反覆除錯或重裝相依套件，每單位 Colab 運算單元換回來的都是可直接進剪輯與上架的成品，也才撐得住整條管線現金支出維持 USD 0。如果平常想估算自建或雲端租用 GPU 的行情差異，我們會搭配自家的 ComputeQuote 來做硬體成本對照，但在訂閱附贈額度夠用的區間內，先把定版產線吃滿這個免費池，單位成本永遠是最低的。

### 小額探路：用 5.85 個單元決定一條路線的生死

當然，實驗室不可能永遠只跑舊配方，新技術路線還是得驗證。問題在於「驗證」跟「浪費」只有一線之隔，差別在於出發前有沒有先設好止損點與驗收標準。

根據本實驗室內部運維紀錄（2026 年 11 月），我們在 Colab 專線上執行過一項代號 DISC-001 的檢索式路線驗證。這類實驗最忌諱一上來就把整個資料庫全量灌進去跑，結果算力燒乾了才發現路線根本走不通。我們的做法是把測試範圍壓到最小可用樣本，只為了回答一個是非題：這條技術路線成不成立？實測結果，DISC-001 全程只花了 5.85 個 Colab 運算單元（Colab 運算單元池，2026 年 11 月內部運維紀錄），就拿到了足夠明確的可否決或可放行結論。先花幾個單元探路，確認方向對了再把資源放大，這套紀律讓我們在 200 個單元的月度天花板下，依然留得出研發彈性。

### 同生態系的權限收口：YouTube 上傳前置作業

既然影片生成與合成都在 Google 生態系的 Colab 裡完成，我們把後續的 YouTube Data API 上傳前置作業也放在同一個生態系裡集中管理，減少跨平台搬運檔案與金鑰四散的風險。

根據本實驗室內部運維紀錄，YouTube Data API 的專案與上傳用戶端已在 2026 年 11 月 11 日備妥。這裡有個我們特別守住的細節：權限範圍只開上傳，不開頻道管理、不開刪除、不開留言或收益讀取。把權限鎖死在最小必要範圍，就算自動化腳本哪天出現非預期行為，影響半徑也被封在「上傳草稿或影片」這一層，不會傷及頻道本體。

### 結語

把訂閱附贈的 GPU 算力用好，靠的從來不是搶到多強的卡，而是把有限的額度池管成可預期的產線。按月過期的 200 個 Colab 運算單元，不用是浪費，亂用更快見底；最划算的用法，就是先用極小額度做路線驗證（例如 DISC-001 的 5.85 個單元），確認可行並把配方定版後，再交給筆記本穩定重複執行。這套做法目前正支撐著我們在 plaigroundlab.com 與 YouTube 新聞頻道的日常更新，之後有新的產線定版紀錄，也會繼續整理進 PlAIground Lab 的運維日誌裡。

---

## English Version

When monthly AI subscription bills clear, most people only watch their chat usage caps and overlook the bundled compute sitting right next to them. In our lab's internal operations records for November 2026 at PlAIground Lab, the 200 Colab Compute Units included each month with a Google AI Pro subscription are tracked as a dedicated production pool—strictly separate from the Gemini App weekly quota pool and the Gemini API prepaid bucket. By scheduling our YouTube news channel anchor video pipeline entirely on these Colab Compute Units, we kept direct cash expenditure for the pipeline at USD 0.

### Keeping the Colab Compute Units Pool Separate

Running multiple AI workflows under one account makes it tempting to treat all bundled quotas as one vague bucket. According to our lab's internal operations records (November 2026), the 200 monthly Colab Compute Units from Google AI Pro are metered independently and do not draw from or mix with the Gemini weekly quota pool.

Two operational realities follow from this. First, these compute units expire monthly; unused capacity disappears at the end of the cycle. Second, careless experimentation—leaving runtimes idle or repeatedly installing heavy environments—drains the pool rapidly. At PlAIground Lab, we reserve the Colab Compute Units pool specifically for batch GPU inference tasks that do not require an always-on server, isolating them completely from daily text workflows.

### Lock the Recipe Before Scaling Production

Bundled GPU time is easily wasted on unstructured tool-hopping. Trying a new model every episode burns compute on setup and debugging rather than finished output.

Our anchor video pipeline takes the opposite approach. Per our lab's internal operations records, finalized still images, image-to-video generation, and face-swap compositing all run inside Colab notebooks. Once we locked the full recipe on November 24, 2026, we stopped swapping tools mid-stream and focused on executing the exact same validated workflow repeatedly. Eliminating ad-hoc troubleshooting ensures every compute unit converts directly into publishable footage, sustaining our USD 0 cash outlay. While we use our own ComputeQuote tool to benchmark external GPU hardware and rental rates when planning expansions, feeding a locked, repeatable pipeline into expiring subscription units consistently delivers the lowest unit cost.

### Small-Batch Pathfinding: Validating DISC-001 on 5.85 Units

Sticking to locked recipes in production does not mean halting R&D—it means bounding experiments before they start. According to our lab's internal operations records (November 2026), we ran a retrieval-route validation experiment on our Colab line under the codename DISC-001. Instead of ingesting an entire dataset upfront, we scoped the run solely to reach a clear go/no-go decision. The entire test consumed just 5.85 Colab Compute Units (Colab Compute Units pool, November 2026). Testing cheaply first and scaling only after validation keeps our monthly 200-unit ceiling comfortable while preserving room for technical exploration.

### Tight Scope in the Same Ecosystem

Because generation and compositing already live inside Google's ecosystem, we also placed our YouTube Data API upload prerequisites there to minimize cross-platform friction. Per our lab's internal operations records, the API project and upload client were finalized on November 11, 2026, with permissions strictly restricted to upload scope only. Limiting OAuth scope prevents any automated script mishap from touching channel management or deletion controls.

### Closing

Getting real value from bundled GPU compute is an operations discipline, not a hardware race. Monthly Colab Compute Units expire if left idle and vanish quickly if spent haphazardly. Routing them to locked, repeatable production pipelines—while capping exploratory tests like DISC-001 to a handful of units—turns a subscription perk into a dependable studio backbone. You can follow more of our infrastructure logs and tools at plaigroundlab.com as we continue refining the PlAIground Lab workflow.

---

## 配圖提示詞

1. Minimalist isometric 3D illustration of a sleek dark-slate workstation desk with a glowing translucent glass battery meter divided into neat amber and teal segments representing compute units, connected by thin luminous fiber-optic lines to a stylized film reel and a floating circuit board, soft studio lighting, clean architectural aesthetic, no text, no human faces.
2. Abstract editorial tech illustration of a precision modular pipeline made of brushed aluminum and frosted glass tubes, where glowing blue light pulses flow smoothly from a small testing gauge into a larger repeating production loop, dark navy background with subtle grid lines, clean modern vector style, no text, no human faces.

---

## 來源清單

- PlAIground Lab 內部運維紀錄（2026 年 11 月）；https://plaigroundlab.com

---

# 第 7 篇

**標題（繁中）**：從囤深度到只補缺口：圖庫優先與靜圖需求制的轉軌  
**英文標題**：From Stockpiling Depth to Filling Gaps: Shifting Our Visual Library to On-Demand Stills  
**欄目**：AI 運維實錄  
**SEO 關鍵字**：AI 素材圖庫、YouTube 產線運維、圖庫優先、靜圖需求制、PlAIground Lab  
**meta 描述**：囤了 3,399 筆登記素材卻多數沒用上？PlAIground Lab 記錄 2026 年 11 月 27 日將靜圖改為需求制、同時保留動畫深度的轉軌實錄。

---

## 繁中全文

做自動化內容產線的人，大概都經歷過一種「倉儲焦慮」：總覺得素材庫如果不先塞滿幾千張圖，哪天臨時要趕片就會開天窗。PlAIground Lab 的 YouTube 新聞頻道早期也是這樣運作的，我們把策略叫做「維持深度」——只要有空檔就持續生成靜圖往圖庫裡堆。直到 2026 年 11 月 27 日盤點完 135 輪生產結算數字，我們才決定踩下煞車，把靜圖從囤貨模式徹底轉軌成需求制。

### 3,399 筆登記與 6,761 筆索引背後的真相

先看帳本上的硬數字。根據本實驗室內部運維紀錄（2026 年 11 月 27 日結算，共歷經 135 輪生產），我們的 YouTube 素材圖庫登記表已經累積到 3,399 筆，本地索引更達到 6,761 筆。從產出規模來看，這是一張相當漂亮的成績單，代表自動化生成腳本跑得很穩、檔案歸檔與索引都沒有斷鏈。

但漂亮的「生成量」不等於真實的「取用率」。當我們回頭對照實際上架的影片分鏡，發現一個很刺眼的事實：囤在圖庫裡的靜圖，大多數從來沒有被任何一集真正用上。新聞題材每天都在變，事前猜測未來可能需要什麼畫面而先生成的通用靜圖，往往在真正配圖時因為場景不夠貼題、視角不合或時事細節對不上而被跳過。生成當下看額度燃燒得很有生產力，實際結算下來卻是庫存越堆越厚、邊際效用越來越低。

### 「圖庫優先」的兩輪門檻與 11 月 27 日的轉軌

其實在轉軌之前，我們就已經立下「圖庫優先」的政策：製作每集影片需要畫面時，不能直接呼叫生圖工具，必須先查登記表取圖；只有連續 2 輪都對不上需求，才允許改走生成流程，並且要在觸發的那一輪內執行完畢，不拖延到下一輪。這套規則確實擋掉了一部分重複生圖，但無法解決「背景補貨輪次一直在囤新圖」的源頭浪費。

因此，根據本實驗室內部運維紀錄，我們在 2026 年 11 月 27 日正式拍板：靜圖全面改成需求制。從這天起，我們不再為了維持某個紙面水位而預先囤圖，只補每集製作時明確指名的畫面缺口；原本排程裡用來拉高庫存的長圖庫補充輪次，全數停放並轉入需求池。這代表每一張新生成的靜圖，在送出指令之前就已經確定好它的歸屬集數與分鏡位置，不再有「先做起來放著，以後應該用得到」的模糊地帶。

### 為什麼靜圖砍囤貨，動畫卻保留至少 15 支水位

轉軌不是一刀切，靜圖跟動畫在產線上的物理特性完全不同。靜圖的生成週期短、針對單一新聞事件的指向性高，改走需求制可以在開工當下精準補齊；但動畫素材的製作成本與時間門檻高得多，而且通用過場、背景動態與視覺節奏墊檔在多集節目裡重複利用率遠高於靜圖，如果等到剪輯當下才發現沒動畫可用，整集交期就會被卡死。

所以我們在 2026 年 11 月 27 日的規則裡刻意把兩者分開處理（出自本實驗室內部運維紀錄）：靜圖改需求制，但動畫不跟著砍，依然維持至少 15 支的安全深度。盤點 2026 年 11 月 27 日當天的實際庫存，動畫深度是 23 支，明顯高於 15 支的水位線，因此暫時不需要補燒，只要持續監控水位、等消耗接近門檻再觸發補充即可。這種差異化庫存管理，比一律囤貨或一律清零務實得多。

### 每日自判彙總：不讓補單變成黑箱

把靜圖改成需求制之後，跨線資訊透明變得更關鍵。如果素材線自己決定今天補不補圖、補了哪些缺口，下游的 YouTube 製作線卻不知道進度，很容易出現重複下單或乾等素材的空窗。

我們目前的做法是建立「素材每日自判彙總」機制（出自本實驗室內部運維紀錄，2026 年 11 月）：系統每天自動檢視圖庫水位、待補缺口與觸發條件，把當天的判定結果與補燒決定整理成摘要，直接送交 YouTube 線知悉。今天為什麼沒補動畫（因為 23 支高於 15 支水位）、今天為哪一集補了哪些指名靜圖，全部攤在檯面上，補單不再是黑箱操作。

### 結語

經營 AI 內容產線久了會發現，省算力最有效的方法往往不是換更便宜的模型，而是停掉那些「看起來很忙、其實沒人用」的背景排程。累積到 3,399 筆登記與 6,761 筆本地索引後，我們用實際數據說服自己放下倉儲焦慮，把靜圖交給需求制、把安全水位留給真正需要緩衝的動畫。想看這套素材管線實際跑出來的成品，可以直接到 plaigroundlab.com 找到我們的 YouTube 新聞頻道，PlAIground Lab 也會持續把產線優化的真實帳本記錄下來。

---

## English Version

Anyone running an automated content pipeline eventually runs into inventory anxiety: the urge to stockpile thousands of generated visuals just in case a future episode needs them. Early on, PlAIground Lab ran our YouTube news channel asset library on a "maintain depth" policy, continuously generating still images to keep the shelves full. On November 27, 2026, after reviewing 135 production rounds, we pulled the plug on stockpiling stills and shifted to an on-demand model.

### What 3,399 Registry Entries and 6,761 Local Index Items Revealed

According to our lab's internal operations records (November 27, 2026, following 135 production rounds), our YouTube visual library had grown to 3,399 registry entries and 6,761 locally indexed files. On paper, the pipeline looked productive—scripts were stable and indexing was clean.

Actual utilization told a different story. When we audited finished episodes, most stockpiled stills had never been used even once. News cycles shift daily, and pre-generated generic visuals rarely match the exact angle or context a specific story requires. High generation volume looked busy in the moment, but utilization rate is the only real metric on the ledger.

### Library-First Rules and the November 27 Shift

Before the shift, we already enforced a library-first policy: production had to query the registry before generating anything new, and generation was only triggered after two consecutive rounds failed to find a match—then executed within that same triggering round. While that curbed ad-hoc duplicates, background replenishment runs kept adding unused stills.

Per our lab's internal operations records, on November 27, 2026, we transitioned still images to a strict on-demand model. We stopped generating stills to maintain arbitrary stock levels and only fill specific gaps named during episode production. All scheduled long-library replenishment rounds were paused and rerouted into the demand pool. Now, every new still has a confirmed destination before generation begins.

### Keeping an Animation Buffer While Cutting Still Stockpiles

We did not apply a blanket rule across all media types. Unlike stills, animation assets take more effort to produce and are reused frequently as transitions and motion beds across episodes. Per our lab's internal operations records (November 27, 2026), we kept a minimum depth floor of 15 animations. Because actual depth stood at 23 animations on November 27—well above the threshold—no immediate replenishment was required. Separating fast-turnaround stills from buffer-dependent animations avoids both waste and last-minute bottlenecks.

### Transparent Daily Self-Assessment

To prevent replenishment from turning into a black box, our asset line sends a daily self-assessment summary directly to the YouTube production line (internal operations records, November 2026). Every decision—whether to hold animation generation or fulfill specific still requests—is logged and visible downstream.

### Closing

Cutting waste in an AI studio rarely starts with switching models; it starts with turning off busywork schedules that produce unused inventory. Moving stills to on-demand while protecting our animation buffer turned a bloated archive into a lean workflow. You can see the output on our YouTube news channel via plaigroundlab.com, where PlAIground Lab continues sharing real operational notes from the field.

---

## 配圖提示詞

1. Clean isometric illustration of a modern digital archive vault transforming from overcrowded floating image cards on the left into a sleek, minimal conveyor belt delivering single glowing picture frames on demand to the right, muted charcoal and sage green palette with warm amber highlights, no text, no human faces.
2. Minimalist technical diagram style illustration showing two glass liquid gauges side by side: one compact meter labeled only by geometric icons representing still frames sitting at precise on-demand droplets, and a taller cylindrical tank filled past a glowing horizontal threshold line representing motion loops, clean studio lighting, no text, no human faces.

---

## 來源清單

- PlAIground Lab 內部運維紀錄（2026 年 11 月）；https://plaigroundlab.com

---

# 第 8 篇

**標題（繁中）**：CI 免費分鐘燒完那天：部署繞道與上線驗證的事故復盤  
**英文標題**：The Day CI Free Minutes Ran Out: Postmortem on Deployment Detours and Live Verification  
**欄目**：AI 產品運維  
**SEO 關鍵字**：GitHub Actions 免費額度、CI/CD 事故復盤、Axiom 新聞站、自動化部署驗證、PlAIground Lab  
**meta 描述**：2026 年 11 月 29 日 Axiom 新聞站因 GitHub Actions 免費分鐘耗盡停擺，PlAIground Lab 完整復盤繞道發布、VM 中斷補跑與零 LLM 探針修法。

---

## 繁中全文

自動化產線最危險的故障，從來不是報錯報得滿天飛，而是「上游照常產出、下游悄悄停擺」。2026 年 11 月 29 日，PlAIground Lab 旗下的 Axiom 新聞站就撞上一次標準的靜默停擺：新批次的內容照常交付、QA 照常過關，但線上網站卻整整卡在舊版本紋風不動，直到負責人巡站發現畫面沒有更新，才立刻下令搶修。這篇是那次事故的完整復盤。

### 根因釐清：不是程式壞了，也不是欠費事故

根據本實驗室內部運維紀錄（2026 年 11 月 29 日），Axiom 新聞站的部署工作流從 batch174 開始連續建置失敗，導致線上站面一直停在 batch173 的版本。第一時間排查時，我們很快排除了程式碼錯誤與資料格式異常——真正的根因是 GitHub Actions 的免費分鐘額度耗盡。

這裡有一點我們在內部復盤時特別強調，免得團隊誤判成帳務異常：這個帳戶沒有綁定信用卡。在沒有綁卡的情況下，GitHub Actions 免費分鐘用完的行為就是直接停擺、拒絕執行建置，並不會自動轉成付費超額扣款。換句話說，這是一次單純的額度耗盡事件，現金支出風險是零，但代價就是自動化發布管道在額度重置前完全斷線，必須等到 2026 年 12 月 1 日 GitHub Actions 額度重置後才會自動恢復。

### 16:16 緊急繞道上線：一次補齊五批與規格改版

確認 CI 短期內不會自己復活後，我們沒有坐等月初重置。根據本實驗室內部運維紀錄，維護線在 2026 年 11 月 29 日當天 16:16 完成修復與補推，採取的做法是「本地建置加 API 發布」的繞道方案：先在本地環境把靜態建置跑完，再直接透過 API 推送到線上託管端。

透過這套繞道，我們把積壓的 batch174 到 batch178 共五個批次，連同原本排定的精選規格改版一次補上線，並且逐項驗證每個批次與新版規格都確實呈現在線上站面。在 12 月 1 日 CI 額度恢復之前，上游的新聞批次依然照常交付，統一由維護線用這同一套繞道流程手動發布，確保 Axiom 新聞站不開天窗。

### 繞道期間的兩個小插曲：batch184 與 batch185

手動繞道雖然救了急，但也暴露出缺乏 CI 護欄時的脆弱面。根據本實驗室內部運維紀錄，繞道營運期間接連發生過兩次小事故：

第一件發生在 batch184。發布流程跑到一半時，剛好遇到執行環境的 VM 重啟而中斷。幸好我們沒有看到指令送出就收工，事後查證線上狀態確認該批並未生效，隨即重新補跑並驗證落地。

第二件發生在 batch185。第一次推送時，發布工具在處理「零封面檔案」的狀況下發生錯誤，導致推送異常。驗證階段立刻抓到這個問題，隨後改以純資料模式重推，順利完成上線。這兩次小插曲再次證明，只要脫離標準 CI，每一步推送都必須有獨立的「落地查證」，不能只看執行端有沒有跳紅字。

### 長期修法：用零 LLM 死腳本探針取代 AI 複查

這次事故最痛的地方，不是 CI 停了，而是「從 batch174 失敗到被負責人發現，中間空窗了整整五批」。如果每次上線都要開一個 AI 代理人去幫我們看網站有沒有更新，不只耗費額度，還容易因為排程漏跑或語意誤判而失靈。

因此，我們在 2026 年 11 月 29 日當天就拍板了長期修法（出自本實驗室內部運維紀錄）：上線驗證全面改由「零 LLM 的死腳本探針」負責。探針腳本不呼叫任何語言模型、不看心情發揮，只做最死板但最可靠的檢查——定時去抓線上站面的實際批次版本與關鍵節點，自動比對預期結果並寫入驗證紀錄。只要發布後線上版本沒有推進，腳本立刻留下異常紀錄，不再逐批開 AI 複查。

### 結語

免費額度用完總有一天會遇到，差別在於系統是靜靜死掉，還是會自己大聲敲鐘。經過 11 月 29 日這場實戰，Axiom 新聞站多了兩樣資產：一套經過 batch174 到 batch185 實測、隨時能頂上的本地建置加 API 繞道手冊，以及不再依賴語言模型的死腳本上線探針。想實際看看我們每日更新的新聞卡片，可以從 plaigroundlab.com 進入 Axiom 新聞站，PlAIground Lab 也會把後續 CI 恢復與監控實測持續寫進運維日誌。

---

## English Version

The most dangerous failure in an automated pipeline is not a loud crash—it is silent stagnation where upstream production keeps running while the live site freezes. On November 29, 2026, PlAIground Lab hit exactly that scenario on our Axiom news site. New content batches passed QA and delivered on schedule, yet the live site stayed stuck on an older build until a manual check caught the freeze and triggered an emergency recovery.

### Root Cause: Exhausted Free Minutes, Not a Billing Error

According to our lab's internal operations records (November 29, 2026), Axiom's deployment workflow failed continuously starting from batch174, leaving production frozen at batch173. Code bugs and data corruption were quickly ruled out. The actual root cause was simple: GitHub Actions free minutes had run out.

One detail mattered immediately during triage: no credit card is attached to that account. When free minutes hit zero, GitHub Actions halts builds outright rather than silently accruing overage charges. While that eliminated surprise billing risk, it meant automated CI deployments were dead until the quota resets on December 1, 2026.

### 16:16 Recovery: Local Build Plus API Detour

Waiting for the monthly reset was not an option. Per our lab's internal operations records, the maintenance line completed recovery at 16:16 on November 29, 2026, by bypassing CI with a local build plus API publish workflow. That detour pushed all five stalled batches—batch174 through batch178—alongside a featured-section spec update, followed by item-by-item verification on the live site. Until CI resumes on December 1, upstream batches continue delivering normally while the maintenance line publishes them manually using the same detour.

### Two Minor Incidents During the Detour

Operating without CI guardrails brought two smaller hiccups, both documented in our lab's internal operations records:

- **batch184**: A VM restart interrupted deployment mid-publish. Post-run verification caught that the update had not taken effect, prompting a clean rerun to land the batch.
- **batch185**: The initial push failed because the publishing tool mishandled a batch with zero cover image files. Verification caught the error, and a data-only repush resolved it.

Both incidents reinforced one rule: without CI, every manual push requires explicit live-state verification rather than trusting exit codes alone.

### Permanent Fix: Zero-LLM Probe Scripts

The real failure on November 29 was not the exhausted quota—it was going five batches before noticing the live site had stopped updating. Spinning up an LLM agent to inspect every release wastes quota and introduces unnecessary fragility.

That same day (November 29, 2026, per internal operations records), we standardized on a zero-LLM deterministic probe script for deployment verification. The script checks live batch markers automatically and writes structured logs without calling any language model.

### Closing

Free tiers eventually run dry; resilient operations depend on catching the stall immediately and having a tested bypass ready. Axiom now runs with both a proven local-build detour and a deterministic live probe. You can browse the live Axiom news site via plaigroundlab.com as PlAIground Lab continues documenting real-world AI product operations.

---

## 配圖提示詞

1. Minimalist technical editorial illustration of a stalled dark-gray conveyor belt with a red pause indicator bypassed by a sleek glowing cyan bridge carrying five geometric data blocks safely to a luminous glass dome, dark slate background, crisp isometric vector style, no text, no human faces.
2. Abstract server monitoring illustration showing a minimalist radar probe sweeping across a grid of glowing green and amber status nodes, connected to a mechanical log tape without any brain or neural network motifs, cool blue and charcoal palette, modern flat design, no text, no human faces.

---

## 來源清單

- PlAIground Lab 內部運維紀錄（2026 年 11 月）；https://plaigroundlab.com

---

# 第 9 篇

**標題（繁中）**：一個人指揮不完：跨線協作的派工、交付與結算工作法  
**英文標題**：Too Many Lines for One Desk: Dispatching, Delivery, and Settlement Across AI Production Rooms  
**欄目**：AI 運維實錄  
**SEO 關鍵字**：多線 AI 協作、專案帳本 PROJECTS.md、跨線交付、QA 驗收、PlAIground Lab  
**meta 描述**：當產線裂成 7 個專業室，靠記憶指揮一定會撞車。PlAIground Lab 公開跨線派工、不沉默結算、取用口徑與 PR #1 急件禮儀。

---

## 繁中全文

當整個實驗室只有一條產線時，所有進度記在腦子裡或一個聊天視窗裡都還撐得住；但當內容、產品、硬體比價與後勤同時開張，一個人盯著十幾個視窗下指令，不到三天就會開始漏單、重複派工，甚至連哪一份草稿已經過關都對不起來。PlAIground Lab 在 2026 年 11 月把多條產線拆室運作，並且建立了一套硬性的派工、交付與結算工作法，核心目標只有一個：讓主指揮室從「親自搬磚」退回「決策與驗收」。

### 按領域分室，但全室共用一份 PROJECTS.md

根據本實驗室內部運維紀錄（2026 年 11 月），目前我們的產線按領域拆成七個獨立工作室：影片工廠、提示詞教練、Fanvue 小編、Axiom 維護、ComputeQuote 維護、會計、健康。每個室只管自己領域的執行細節，不互相撈過界。

分室之後最怕各記各的帳，今天影片工廠說做完了，Axiom 維護卻以為還沒排期。我們的解法非常老派但管用：所有工作室共用 GitHub 上的同一份專案帳本 `PROJECTS.md`，把它當成全實驗室的唯一真實來源（Single Source of Truth）。不管哪一條線開新任務、改狀態或結案，一律以 `PROJECTS.md` 為準，聊天室裡口頭提過但沒寫進帳本的，就不算正式排程。

### 主指揮室只做決策，嚴禁「沉默收尾」

在角色切分上，主指揮室不跳下去寫稿、不親自修圖、也不手動貼文，只負責三件事：決策、派工與跨線協調，實際生產全權交給各線執行。但權力下放的前提是回報紀律必須寫死。

根據本實驗室內部運維紀錄，我們對所有工作線立下兩條硬規定：第一，每條線在到達里程碑、任務完成或遇到阻塞時，都必須留下標準格式的結算訊息，寫清楚「做了什麼、結果為何、下一步或卡點是什麼」，絕對不允許做完就安靜下線的「沉默收尾」；第二，所有背景派工在出發那一刻就必須綁好回報路徑，而且成品由主指揮室負責驗收，不把半成品或 QA 責任丟回給負責人自己大海撈針。

### 跨線交付實例：只認「取用數」，不認「交付數」

跨線協作最容易產生的假象，就是上游喊著「我交了 10 份」，下游卻因為品質或定位不合而整批擱置。如果指揮室只統計交付數，帳面會看起來產能爆表，實際上架進度卻原地踏步。

我們在 2026 年 11 月的內部運維紀錄裡有兩個很具代表性的實例。第一個是 Blog 草稿庫 batch1：上游先將 10 篇草稿交給 YouTube 線，再轉交給 Blog 線；Blog 線開 Pull Request 入庫後，回報了明確的取用口徑——4 篇進入逐篇 QA 候選、1 篇列為條件候補、另外 5 篇不取用或轉線處理。主指揮室在結算績效時，只認這個取用口徑，不認最初的 10 篇交付數。

第二個實例是 YouTube 新聞頻道的劇本研究包。EP8 的 8 則候選經 QA 一手核實後，8 則全數可用（其中 5 則成集、3 則列為備援）；EP9 同樣是 8 則候選全數通過核實並進入選題池。把「交付」跟「核實可用」拆開計帳，哪條線的良率高、哪條線的規格對齊還有落差，一眼就能看出來。

### 急件找幕僚長 AI（CoS）的固定禮儀

平常的週期任務走帳本與排程即可，但遇到跨線緊急插單或突發事故，需要找幕僚長 AI（CoS）介入協調時，我們也把呼叫流程定成了固定禮儀（出自本實驗室內部運維紀錄，2026 年 11 月）：

1. 先透過 webhook 喚醒幕僚長 AI，確保對方進入工作狀態；
2. 再到 GitHub 專案收件匣的 `PR #1` 留言，內容必須嚴格採用「專案、類型、內容」三段標籤格式，方便快速歸類派工；
3. 兩條絕對紅線：永遠不合併也不關閉這個收件匣 `PR #1`，而且留言內嚴禁放置任何密鑰或敏感憑證。

把急件入口收斂到一個永久開啟的收件匣 PR，既保留了完整的時間戳記與討論脈絡，也避免了急件訊息散落在不同頻道裡石沉大海。

### 結語

多條 AI 產線並跑時，真正的瓶頸通常不是模型速度，而是跨線交接的摩擦力。透過七室分工、單一帳本 `PROJECTS.md`、禁止沉默收尾的結算紀律，以及只認取用數的驗收標準，我們才能把 Axiom 新聞站、ComputeQuote、YouTube 新聞頻道與部落格同時穩住。更多實驗室的產品與運作成果都整理在 plaigroundlab.com，PlAIground Lab 也會持續記錄這套協作架構在實戰中的演進。

---

## English Version

When a lab runs a single workflow, keeping track of tasks in your head or one chat thread works fine. Once video production, news operations, hardware tools, and back-office tracking all run concurrently, trying to micromanage every room from one desk leads to dropped handoffs and duplicate work. In November 2026, PlAIground Lab formalized a multi-room dispatch, delivery, and settlement workflow designed to keep the main command desk focused strictly on decisions and acceptance—not manual production.

### Domain Rooms Sharing One Source of Truth

According to our lab's internal operations records (November 2026), operations are divided into seven domain-specific rooms: Video Factory, Prompt Coach, Fanvue Editor, Axiom Maintenance, ComputeQuote Maintenance, Accounting, and Health. To prevent rooms from maintaining conflicting checklists, every line shares a single project ledger on GitHub—`PROJECTS.md`—as the sole source of truth.

### Command Desk Discipline and No Silent Closures

The main command desk handles decisions, task dispatching, and cross-line coordination while delegating execution to each room. Two strict rules enforce visibility (internal operations records, November 2026):

- **Mandatory settlement logs**: Whenever a line hits a milestone, completes a task, or hits a blocker, it must leave a structured settlement note stating what was done, the outcome, and the next step or blocker. Silent closures are prohibited.
- **Bound return paths**: Every background dispatch must bind its reporting path at launch, and finished deliverables are inspected by the command desk rather than dumping QA back onto the operator.

### Counting Accepted Output, Not Raw Deliveries

Cross-line handoffs easily create vanity metrics if upstream lines are graded on volume alone. Our lab's internal operations records (November 2026) highlight two clear examples:

- **Blog Draft Library batch1**: Ten drafts were handed off through the YouTube line to the Blog line. After opening a PR, the Blog line reported its actual acceptance tally: 4 advanced to per-article QA candidates, 1 became a conditional backup, and 5 were rejected or rerouted. The command desk only recognizes the acceptance count, not the raw delivery count.
- **YouTube Script Research Packs**: For EP8, all 8 candidates passed first-hand QA verification (5 selected for the episode, 3 kept as backups). For EP9, all 8 candidates likewise passed into the topic pool.

### Urgent Escalation Protocol for CoS

When urgent issues require our Chief of Staff AI (CoS), the lab follows a fixed protocol (internal operations records, November 2026): trigger a webhook wakeup first, then post in the GitHub project inbox at `PR #1` using a three-tag format (Project, Type, Content). Two guardrails apply permanently—never merge or close `PR #1`, and never post secrets or keys inside it.

### Closing

Scaling multiple AI pipelines is mostly an orchestration problem. Clear room boundaries, a shared `PROJECTS.md` ledger, mandatory settlement notes, and acceptance-based accounting let us run Axiom, ComputeQuote, our YouTube news channel, and our blog in parallel without losing control. Explore our live projects at plaigroundlab.com as PlAIground Lab continues refining this operating model.

---

## 配圖提示詞

1. Architectural isometric illustration of a central glass control hub surrounded by seven distinct color-coded modular studios connected via luminous tracks to a single central open ledger book glowing softly in the middle, modern minimalist tech aesthetic, dark slate and warm white lighting, no text, no human faces.
2. Clean editorial vector illustration of a sleek mail-sorting pneumatic tube system routing glowing geometric capsules from multiple workbenches into an inspection gate that sorts them into green accepted trays and amber standby trays, subtle grid background, no text, no human faces.

---

## 來源清單

- PlAIground Lab 內部運維紀錄（2026 年 11 月）；https://plaigroundlab.com

---

# 第 10 篇

**標題（繁中）**：每張卡都要能溯源：AI 新聞的來源查證流水線  
**英文標題**：Every Card Traceable: Inside Our AI News Source-Verification Pipeline  
**欄目**：AI 運維實錄  
**SEO 關鍵字**：AI 新聞查證、來源溯源、重複事件過濾、Axiom 新聞站、PlAIground Lab  
**meta 描述**：AI 寫新聞最怕幻覺與重複洗稿。PlAIground Lab 公開 Axiom 新聞站出廠前的三道查證防線、一手來源硬規則與腳本直讀實戰紀錄。

---

## 繁中全文

用 AI 整理科技與財經新聞並不難，難的是讓每一張發出去的新聞卡都經得起點進來源逐字核對。只要漏抓一次重複事件、誤引一個沒核實的數字，或是把五家媒體轉述同一份報告當成五個獨立消息來源，讀者對整個平台的信任就會瞬間歸零。PlAIground Lab 營運 Axiom 新聞站時，花最多力氣打磨的不是文筆潤飾，而是每張卡出廠前的來源查證流水線。

### 出廠前的三道防線：把重複與跑題擋在門外

根據本實驗室內部運維紀錄（2026 年 11 月），Axiom 新聞站的每一張新聞卡在正式發布前，都必須依序通過三道防線：

第一道是「全量標題與摘要去重」。每一張新卡都要逐卡比對全部前批成品的標題與摘要。就算同一件事換了聳動標題、或是改引另一家媒體的報導，只要事件本體相同，依然會被判為重複。

第二道是「來源存活與標題逐字實證」。流水線會逐條檢查每個引用連結是否存活、內容是否對題；更嚴格的是，卡片內文的「來源異同」段落必須逐字寫出各來源頁的實際標題供比對。只要抓回來的實際頁面標題跟卡片聲稱的內容對不上，這條來源甚至整張卡就會直接被剔除。

第三道是「組裝後最終交叉比對」。整批卡片組裝完畢後，還會再跑一次文字 3-gram 近似比對，加上來源網址與既有舊卡的全卡比對。這道關卡不是擺設——根據本實驗室內部運維紀錄，batch162 的一件費率案就是在組裝期透過來源網址比對，發現與既有舊卡屬於同一個案號，當場整卡作廢，沒有流到線上站面。

### 四條不打折的來源硬規則

除了三道流程關卡，我們還把幾條新聞查證底線寫成不可妥協的硬規則（出自本實驗室內部運維紀錄，2026 年 11 月）：

- **最低來源門檻**：每張卡至少要有 2 個來源，且其中至少 1 條必須是具體的文章級連結，不能拿首頁或分類頁充數。
- **決策類新聞一手對齊**：凡是涉及利率、判決、核准、選舉結果等決策類新聞，必須具備主管機關的一手來源，而且關鍵數字必須與一手文件逐字對齊。
- **誠實揭露單一證據鏈**：如果多家媒體其實都在轉述同一份研究報告或同一篇新聞稿，系統會將它們視為單一證據鏈，卡片上必須誠實標示 `Single source`，並主動壓低來源多元性分數，不製造「多方證實」的假象。
- **無實查就不寫**：案號與關鍵數字只能來自已經實際查驗過的一手頁面，查不到就留白或不寫，絕不靠模型記憶補齊。

### 精選閘門與既有卡更新：2026 年 11 月 29 日公投先例

查證流水線不只負責攔截，也必須對合法放行留下清楚的判例，避免標準飄移。根據本實驗室內部運維紀錄，我們在 2026 年 11 月 29 日的公投結果卡立下明確先例：已完成選舉的官方結果卡，只要符合一手來源對齊標準，就可以通過精選閘門。

但同時我們也補了一條防洗版條款：如果同一個事件在站上已經存在「進行版」的追蹤卡，等官方定版數字出來後，只更新既有的那一張卡，不再另外發一張新卡。這讓讀者在同一個入口就能看到完整脈絡，也不會把版面塞滿高度重疊的快訊。

### 2026 年 11 月 28 日提速：從瀏覽器開啟改走腳本直讀

早期做連結實證時，逐站開啟即時瀏覽器去載入頁面既慢又容易卡死，只要遇到一兩個載入超時的網站，整批新聞的查證時間就會被拖垮。

根據本實驗室內部運維紀錄，自 2026 年 11 月 28 日起，我們的連結實證全面改走「文字抓取與腳本直讀」，不再用即時瀏覽器逐站開啟。如果遇到反爬蟲或暫時讀不到的頁面，流水線不會原地死等，而是直接跳過並標記為待補，確保單一網頁異常不會卡住整批產線的交付節奏。

### 結語

AI 新聞產品能不能長久，最後拼的從來不是發稿速度，而是出錯率與可溯源性。三道查證防線、四條硬規則，加上 11 月 28 日切換的腳本直讀實證，構成了 Axiom 新聞站目前的品質護城河。如果你想親自點開卡片裡的「來源異同」檢驗我們的查證結果，歡迎透過 plaigroundlab.com 前往 Axiom 新聞站，PlAIground Lab 也會持續把實戰中抓到的邊界案例補進這套流水線裡。

---

## English Version

Generating news summaries with AI is easy; making every published card auditable down to its exact source is the hard part. One missed duplicate, one unverified number, or five outlets echoing the same press release presented as independent confirmation can erase reader trust overnight. At PlAIground Lab, the heaviest engineering effort behind our Axiom news site goes into the source-verification pipeline every card must pass before shipping.

### Three Lines of Defense Before Publication

According to our lab's internal operations records (November 2026), every Axiom news card clears three sequential gates:

1. **Full historical deduplication**: Each card's headline and summary are checked against all previously published batches. Rewriting a headline or citing a different outlet for the same underlying event still triggers a duplicate flag.
2. **Live link and verbatim title verification**: Every cited URL is tested for liveness and relevance. In the card's source-comparison section, the pipeline must record the exact actual page title of each source verbatim; any mismatch results in rejection.
3. **Post-assembly cross-check**: Once a batch is assembled, a final pass runs text 3-gram similarity checks alongside URL-level comparisons against the entire archive. This gate catches real duplicates—per our internal operations records, a rate-case card in batch162 was scrapped during assembly after URL matching revealed it shared the exact same docket number as an older published card.

### Four Non-Negotiable Source Rules

Alongside the three gates, four hard rules govern every card (internal operations records, November 2026):

- Every card requires at least 2 sources, including at least 1 article-level link.
- Decision news—interest rates, court rulings, regulatory approvals, and election outcomes—must include a primary authority source with figures aligned verbatim.
- Multiple outlets paraphrasing the same underlying report count as a single evidence chain; the card must honestly display a `Single source` label and lower its source-diversity score.
- Case numbers and key metrics may only come from directly verified primary pages; if unverified, they are omitted entirely.

### Clear Precedents for Updates and Featured Gates

Verification also needs consistent release rules. Per our lab's internal operations records, our November 29, 2026 referendum results card established a clear precedent: official completed election result cards may pass the featured gate once verified against primary data. However, if an in-progress tracking card for that same event already exists on the site, final figures update the existing card rather than spawning a duplicate entry.

### November 28 Shift to Scripted Text Fetching

Opening live browsers to check every URL used to stall entire batches whenever a single site timed out. Starting November 28, 2026 (internal operations records), link verification switched entirely to lightweight text fetching and direct script reads. Unreachable pages are logged as pending and skipped rather than blocking the rest of the batch.

### Closing

In AI-assisted news, durability comes from traceability, not raw publishing speed. Our three-gate pipeline, primary-source rules, and scripted verification keep Axiom accountable card by card. You can inspect our source comparisons live on the Axiom news site via plaigroundlab.com, where PlAIground Lab continues documenting how we keep automated journalism grounded.

---

## 配圖提示詞

1. Minimalist isometric tech illustration of a luminous glass news card passing through three sequential vertical laser-scanning arches—one checking overlapping silhouettes, one verifying glowing chain links, and one running geometric pattern alignment—dark charcoal background with crisp cyan and emerald light beams, no text, no human faces.
2. Abstract editorial illustration of a sleek magnifying prism refracting multiple converging light streams back into a single solid golden origin beam, symbolizing primary-source verification, clean modern geometric vector aesthetic on a deep navy background, no text, no human faces.

---

## 來源清單

- PlAIground Lab 內部運維紀錄（2026 年 11 月）；https://plaigroundlab.com

===END===
