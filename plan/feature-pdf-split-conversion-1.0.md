---
goal: PDF 逐頁拆分與 PPTX 轉換工具
version: 1.0
date_created: 2025-12-10
status: 'Planned'
tags: ['feature', 'pdf', 'pptx']
---

# Introduction (介紹)

![Status: Planned](https://img.shields.io/badge/status-Planned-blue)

本計畫旨在開發一個 Python 工具，用於將 PDF 檔案的每一頁拆分為獨立的單元，並將其分別轉換為 PPTX 格式。這將允許使用者對 PDF 的特定頁面進行簡報格式的轉換與編輯。

## 1. Requirements & Constraints (需求與限制)

- **REQ-001**: 系統必須能夠接收 PDF 檔案路徑作為輸入。
- **REQ-002**: 系統必須能夠將多頁 PDF 檔案拆分為多個單頁 PDF 檔案（暫存或儲存）。
- **REQ-003**: 系統必須能夠將每個單頁 PDF 轉換為對應的 PPTX 檔案（每頁一個 PPTX 檔案，或可選合併，本計畫優先實作 1 對 1 轉換）。
- **REQ-004**: 轉換後的 PPTX 頁面應保留原始 PDF 的視覺外觀（透過轉為圖片或直接嵌入）。為確保排版一致性，本方案採用「PDF 頁面轉圖片後嵌入 PPTX」的方式。
- **REQ-005**: 必須提供 Command Line Interface (CLI) 供使用者執行。
- **CON-001**: 開發語言限制為 Python 3.9+。
- **CON-002**: 需相容 macOS 環境（使用者當前環境）。

## 2. Implementation Steps (實作步驟)

### Implementation Phase 1: Project Initialization (專案初始化)

- GOAL-001: 建立專案基礎架構與依賴管理。

| Task (任務) | Description (描述) | Completed (已完成) | Date (日期) |
| ----------- | ------------------ | ------------------ | ----------- |
| TASK-001    | 檢查並安裝系統依賴 `poppler` (macOS: `brew install poppler`)。 |                    |             |
| TASK-002    | 建立虛擬環境：執行 `python3 -m venv .venv`。 |                    |             |
| TASK-003    | 建立 `requirements.txt`，加入 `pdf2image`, `python-pptx`, `pypdf`, `click` 等依賴。 |                    |             |
| TASK-004    | 建立專案目錄結構 (`src/`, `tests/`, `output/`)。 |                    |             |
| TASK-005    | 設定 `.gitignore` 以忽略 Python 快取、`.venv` 目錄與輸出檔案。 |                    |             |

### Implementation Phase 2: Core Logic Implementation (核心邏輯實作)

- GOAL-002: 實作 PDF 拆分與 PPTX 轉換功能。

| Task (任務) | Description (描述) | Completed (已完成) | Date (日期) |
| ----------- | ------------------ | ------------------ | ----------- |
| TASK-006    | 實作 `src/splitter.py`: 包含 `split_pdf(input_path, output_dir)` 函式，使用 `pypdf` 將 PDF 拆分為單頁檔案。 |                    |             |
| TASK-007    | 實作 `src/converter.py`: 包含 `convert_pdf_page_to_pptx(pdf_page_path, output_pptx_path)` 函式，使用 `pdf2image` 轉圖並用 `python-pptx` 建立投影片。 |                    |             |
| TASK-008    | 實作 `src/main.py`: 整合拆分與轉換流程，提供 CLI 進入點。 |                    |             |

### Implementation Phase 3: Verification (驗證)

- GOAL-003: 驗證功能正確性。

| Task (任務) | Description (描述) | Completed (已完成) | Date (日期) |
| ----------- | ------------------ | ------------------ | ----------- |
| TASK-009    | 建立測試 PDF 檔案。 |                    |             |
| TASK-010    | 執行手動測試：執行 CLI 指令並檢查輸出的 PPTX 檔案是否正確顯示內容。 |                    |             |

## 3. Alternatives (替代方案)

- **ALT-001**: 使用 `pdf2pptx` 函式庫。
    - 原因：該這類函式庫通常試圖還原文字與版面，容易造成格式跑版。使用「轉圖」方式最能保證視覺一致性。
- **ALT-002**: 將所有頁面轉入同一個 PPTX 檔案。
    - 原因：需求明確指出「拆分每一頁...逐頁轉換」，暗示了產出物的獨立性。但架構上可保留彈性。

## 4. Dependencies (依賴項)

- **DEP-001**: `python` (>= 3.9)
- **DEP-002**: `pdf2image` (需系統安裝 `poppler`)
- **DEP-003**: `python-pptx`
- **DEP-004**: `pypdf`
- **DEP-005**: `click` (用於 CLI)

## 5. Files (檔案)

- **FILE-001**: `requirements.txt` - 全域依賴列表
- **FILE-002**: `src/splitter.py` - PDF 拆分模組
- **FILE-003**: `src/converter.py` - PPTX 轉換模組
- **FILE-004**: `src/main.py` - 主程式與 CLI
- **FILE-005**: `run.py` - 專案入口腳本

## 6. Testing (測試)

- **TEST-001**: 測試輸入不存在的檔案時是否報錯。
- **TEST-002**: 測試多頁 PDF 是否產生正確數量的單頁 PDF 暫存檔。
- **TEST-003**: 測試最終輸出的 PPTX 是否可被 PowerPoint 或 Keynote 開啟且無損毀。

## 7. Risks & Assumptions (風險與假設)

- **ASSUMPTION-001**: 使用者環境已安裝 `poppler` (這是 `pdf2image` 的必要依賴)。若未安裝，需提示使用者透過 `brew install poppler` 安裝。
- **RISK-001**: 大型 PDF 轉圖可能消耗大量記憶體。
- **RISK-002**: 圖片解析度可能影響 PPTX 檔案大小。

## 8. Related Specifications / Further Reading (相關規格 / 延伸閱讀)

- [pdf2image documentation](https://pypi.org/project/pdf2image/)
- [python-pptx documentation](https://python-pptx.readthedocs.io/)
