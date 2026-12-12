# 開源撞題調查：Harness-Project-Structure（harness-kit）

> 2026-12-12 調查。星數與狀態來自各專案 GitHub 頁面或文章的快取版本，可能落後幾週。

## 結論

**有兩類撞題：一是超大型設定合集 Everything Claude Code（ECC，約 16 萬星），二是跨代理規則同步工具 Ruler（約 2.9k 星，MIT）。** harness-kit 的核心是「一份制度正本 + 薄 index」，Ruler 正好把這件事工具化，支援 31 種代理。**建議：保留自己的制度內容（判斷規則、派工、lessons 迴圈是你的價值），部署與同步那層可以評估改用 Ruler，並從 ECC 挑 hooks 與 skills 來用，不要整包裝。**

## 撞題專案

| 專案 | 規模 | 它有、你沒有的 |
|---|---|---|
| [Everything Claude Code](https://github.com/affaan-m/everything-claude-code) | 約 163k 星、25k forks、161 位貢獻者 | 48 個 agent、183 個 skill、79 個指令、可用環境變數調整嚴格度的 hooks（例如擋下 `sk-` / `ghp_` token）、AgentShield 安全掃描、從 session 萃取模式的「持續學習」；支援 Claude Code、Cursor、Codex、OpenCode、Gemini；可按語言選擇性安裝 |
| [Ruler](https://github.com/intellectronica/ruler) | 約 2.9k 星，MIT，1k+ commits | `.ruler/` 放規則 → `ruler apply` 分發到 31 種代理的設定檔；`ruler.toml` 統一管理 MCP server 並可逐代理覆寫；子目錄巢狀規則（實驗性） |

## 你的獨特之處

- 有主張的制度：便宜模型優先派工、跨模型家族審查計畫、以證據判定完成、最小差異改碼、lessons 複利迴圈。ECC 量大但偏工具清單，Ruler 只負責搬運。
- 給代理照做的 INSTALL.md / APPLY.md，部署本身也由 AI 完成。

## 建議借鏡

1. **Ruler**：把 `global/indexes/` 三份薄 index 改成由 Ruler 產生，MCP 設定也集中在 `ruler.toml`，換電腦或新增代理時少維護一份。
2. **ECC 的 hooks**：密鑰外洩攔截、依環境變數切換嚴格度，可補強你現有的 `repo_guard.py`。
3. **ECC 的選擇性安裝**：manifest 驅動、只裝需要的語言與元件，可參考給 project-template。

## 來源

- ECC 概況：<https://www.augmentcode.com/learn/everything-claude-code-hits-163k-stars>
- Ruler：<https://github.com/intellectronica/ruler>、文件 <https://docsearch.algolia.com/mcp/docs/repo/intellectronica/ruler>
