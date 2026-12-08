# 寫作與 Excel 技能：從起草、校稿到公式審核

先問手上已有甚麼。只有會議筆記，可以從提案的讀者和決策開始；已有文章，便應先找出哪一處需要補證據或改寫。面對 Excel 檔案，也要分清楚是建立活頁簿，還是審核別人留下的公式。

## 三種寫作任務

| 手上的材料 | 建議技能 | 如何驗收 |
|---|---|---|
| 要向團隊解釋一項決定，只有提案構想和零散筆記 | [doc-coauthoring](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/doc-coauthoring/SKILL.md) 協助釐清讀者、逐節起草，並安排讀者測試。 | 請沒有參加會議的同事閱讀，看看他能否指出要決定甚麼、誰負責，以及哪些問題尚未解決。 |
| 準備撰寫專題文章，已有訪談或參考資料 | [content-research-writer](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/content-research-writer/SKILL.md) 協助整理大綱、引文和段落。 | 逐一打開引用來源，確認原文足以支持旁邊的主張。 |
| 宣傳頁面已有初稿，需要校稿或改善某一句 | [copy-editing](https://github.com/coreyhaines31/marketingskills/blob/b985a4d730746020a35e0cc5b40b41ce09b296d4/skills/copy-editing/SKILL.md) 可針對單句修改，也可分輪審視整頁的清晰度、語氣和佐證。 | 比較前後版本，確認產品承諾和作者語氣得到保留，改動範圍符合要求。 |

如果問題是技術文件用字太艱深，可選用庫內原有的 simple-english；需要改善現有推廣文案時，才選 copy-editing。

## 兩種 Excel 任務

| 任務 | 建議技能 | 可自行試用的小例子 |
|---|---|---|
| 建立或修改本機試算表 | [xlsx](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/xlsx/SKILL.md) 使用 Python 處理資料、格式和公式，上游另有以 LibreOffice 重算公式的工具。 | 輸入銷售額 120 和 180，合計應為 300。把第一筆改為 150，在目標試算表程式確認總額變成 330，並核對加總範圍。 |
| 找出既有活頁簿的公式或對帳問題 | [audit-xls](https://github.com/anthropics/financial-services/blob/18162e3e891fc005e5e44523e392e73a1a202da8/plugins/agent-plugins/statement-auditor/skills/audit-xls/SKILL.md) 可按範圍、工作表或整個模型檢查，列出有問題的儲存格。 | 在測試副本中，把公式欄其中一格改成固定數值。要求審核該工作表，再看報告能否指出那一格。 |

以上是供讀者試用的驗收方法。這次研究沒有執行活頁簿工作流程。審查時請提供公式和顯示值；單看計算結果無法判斷有沒有漏掉一行。涉及 VBA 巨集的運算亦需另行檢查。

## 相容性與安裝

本庫的命令列工具可複製 copy-editing（MIT）和 audit-xls（Apache 2.0）。我們在臨時專案核對檔案雜湊值，並確認 Codex 能列出這兩個技能。copy-editing 的上游亦有 Codex 外掛文件。這項檢查未涵蓋實際編輯文案或審核試算表。[Codex 檢查紀錄](https://github.com/Cold-ay/AI-Skills-Library/blob/main/reports/evidence/2026-12-08/codex-discovery.json)

其餘三項提供來源參考。doc-coauthoring 未找到技能專屬授權說明；content-research-writer 所屬集合提及 Codex，但亦指出個別技能的授權可能不同。xlsx 在核對的版本內附 Apache 2.0 條款，其完整工具目錄仍需獨立審查。

## 在對話中使用

打開 [Copy Editing](https://ai-skill-library.vercel.app/#install/skill/copy-editing?import=project) 或 [Audit XLS](https://ai-skill-library.vercel.app/#install/skill/audit-xls?import=project) 的安裝頁面。選 Codex 或 Claude Code，允許瀏覽器把檔案匯入專案，再於同一專案的新對話使用頁面提供的指令。若使用 Claude 網頁版，選「Claude.ai · web chat」，下載技能 ZIP，按頁面指引在 Claude 上傳並啟用。

## 搜尋方法與暫緩收錄的項目

先從 skills.sh 和 GitHub 搜尋寫作、校稿、Excel 活頁簿和公式審核，再逐一核對上游的指引、授權、提交版本及檔案清單。英文原文的表格列出各儲存庫的星數；doc-coauthoring 和 xlsx 同屬一個儲存庫，兩者共用同一項觀察數字。[研究紀錄](https://github.com/Cold-ay/AI-Skills-Library/tree/main/reports/evidence/2026-12-08)

[Excel Automation](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/composio-skills/excel-automation/SKILL.md) 暫緩收錄。它透過 Rube MCP 和已授權的 Excel 工具操作 OneDrive 活頁簿，與在本機編輯 .xlsx 是不同的使用情境。本次未驗證連線或可用的 Codex 呼叫名稱。
