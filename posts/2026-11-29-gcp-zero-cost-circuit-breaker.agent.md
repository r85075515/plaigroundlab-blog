# 用 $0 Pub/Sub 幫 Gemini API 裝硬上限斷路器：EXCLUDE_ALL_CREDITS 與本機心跳鎖

Cloud Billing Budget 預設會先把促銷 Credit 扣掉再算帳，等到發告警時往往已經穿破贈金開始扣真錢；加上我們實測發現多台機器可能共用同一個 Billing Account。這篇寫死用 $0 Pub/Sub、EXCLUDE_ALL_CREDITS、本機 15 分鐘心跳鎖與 gcloud services disable --force 做出真正停得下來的硬斷路器。

## 1. 預算必須採 Gross 總額（EXCLUDE_ALL_CREDITS）

- 建立或稽核 Billing Budget 時強制指定 creditTypesTreatment=EXCLUDE_ALL_CREDITS，確保門檻百分比計算對象為扣抵 Credit 前的總花費。
- 將自動停機門檻設在硬上限的 85%（例如 $8.50 / $10.00），保留 15% 緩衝空間吸收 GCP 帳單延遲。

## 2. $0 通知管線與獨立訂閱原則

- Budget 只接 Pub/Sub Topic（每月 10 GB 免費層足以涵蓋數千則 JSON 通知），不啟用額外付費的 Cloud Functions、Cloud Build 或 Artifact Registry。
- 每台守護機器必須擁有獨立的 Pub/Sub Pull Subscription，嚴禁兩台主機共用同一條 subscription 導致 --auto-ack 互搶訊息。

## 3. 雙向斷路執行動作

- 任一訊號來源（Pub/Sub 通知或同月帳單快照）達到 85% 門檻：立即寫入不可覆寫的本機鎖定檔，並執行 gcloud services disable generativelanguage.googleapis.com --force。
- 執行器每次送出付費請求前，必檢：(a) 鎖定檔不存在、(b) 守護心跳時間戳距今 <= 900 秒、(c) max(本機帳本, 帳單快照) + 本次預估 <= 上限。

Published by PlAIground Lab (2026-11-29). Zero-PII technical runbook.
