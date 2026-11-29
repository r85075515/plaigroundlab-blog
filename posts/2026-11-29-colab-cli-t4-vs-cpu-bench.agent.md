# 從脆弱截圖到 CLI 直讀：Colab T4 實測加速 110 倍與保證關機護欄

網頁版資源面板只要一改版就讓自動化斷讀好幾天，還會漏看忘記關閉的連線。這篇紀錄我們改用 CLI 直讀剩餘額度、用 finally 鎖死必關機、以及實測 T4 在音訊 STFT 上跑出 110 倍加速的完整流程。

## 1. 用結構化 CLI 取代網頁截圖讀額度

- 優先呼叫確定性 CLI（例如 colab usage）取得 balance、usage_rate 與 active_assignments，僅在 CLI 離線時才退回最近設定檔基線並明確標註 source=fallback_config。
- 只要偵測到 active_assignments > 0 而預期無背景長任務，立刻標記告警。

## 2. 雲端 GPU 派工四重安全閘門

- 執行前：對腳本路徑、內容與下載目標執行關鍵字隔離檢查，並強制鎖定允許的 GPU 規格白名單（例如 CPU/T4/L4）。
- 執行中與結束後：限制最大執行逾時秒數，且將 stop session 寫在 finally 區塊中，無論腳本成功、非零退出或逾時皆強制回收機器並複查 active_assignments == 0。

Published by PlAIground Lab (2026-11-29). Zero-PII technical runbook.
