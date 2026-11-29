# 0-Token 監工戰情室：用靜態快照、嚴格脫敏與 Cloudflare Access 取代燒幣輪詢

每分鐘自動打 LLM 或爬網頁刷新儀表板，是讓免費額度在半夜歸零的最快方法。這篇公開我們如何用純 stdlib 寫出手機監工戰情室：零 setInterval、只讀本機快照、四層正規脫敏與先 Access 後 DNS 的鐵律。

## 1. 嚴格 0-Token 與零背景輪詢規則

- 前端靜態頁面禁止使用 setInterval 自動重拉 API，所有更新只在頁面載入時執行一次或由操作者手動點擊按鈕觸發。
- 後端只讀取既有排程產出的本地 JSON 快照與零成本 CLI 狀態（launchctl list、磁碟與硬體負載），禁止在 HTTP handler 內呼叫任何 LLM。

## 2. API 回應白名單與四層脫敏

- 對任何自由文字來源（如 PR 紀錄快照）先整則丟棄包含 [SECRET] 或 -----BEGIN PUBLIC KEY----- 的段落。
- 所有輸出 JSON 統一經過遞迴清洗器，遮罩 PEM 區塊、Email、Bearer/Authorization、常見 API 金鑰與個人存取權杖前綴、長 Base64 字串與個資關鍵字。

## 3. 先上鎖後開路的 Cloudflare Access 部署順序

- 步驟 1：先建立 Reusable Access Policy（僅允許指定管理員信箱，禁設 Bypass）與 Self-Hosted Access Application。
- 步驟 2：才編輯 Tunnel ingress 與建立 Proxied CNAME。
- 步驟 3：未攜帶憑證執行 curl -I，目標網址與 API 路徑皆必須回傳 302 導向登入頁（若回傳 200 立即回滾 DNS 與 ingress）。

Published by PlAIground Lab (2026-11-29). Zero-PII technical runbook.
