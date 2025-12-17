---
goal: 為 PDF 轉 PPTX 工具新增 Web UI 介面
version: 1.0
date_created: 2025-12-17
last_updated: 2025-12-17
owner: SamWang
status: 'Completed'
tags: ['feature', 'web-ui', 'flask', 'docker']
---

# Introduction (介紹)

![Status: Completed](https://img.shields.io/badge/status-Completed-brightgreen)

本計畫為現有的 PDF 轉 PPTX 命令列工具新增一個現代化的 Web UI 介面，讓使用者可以透過瀏覽器上傳 PDF 檔案、設定轉換參數，並下載產生的 PPTX 檔案，無需使用命令列操作。

## 1. Requirements & Constraints (需求與限制)

- **REQ-001**: 使用者可透過瀏覽器拖放或點選上傳 PDF 檔案
- **REQ-002**: 使用者可調整 DPI (100-300) 與 JPEG 品質 (50-100) 參數
- **REQ-003**: 使用者可選擇「整份轉換」或「逐頁拆分」模式
- **REQ-004**: 轉換完成後自動下載產生的 PPTX 或 ZIP 檔案
- **REQ-005**: 顯示即時轉換進度
- **REQ-006**: UI 需現代化、美觀且支援深色模式
- **SEC-001**: 上傳檔案限制為 PDF 格式，最大 50MB
- **SEC-002**: 暫存檔案應在下載完成後自動清除
- **CON-001**: 復用現有 `converter.py` 與 `splitter.py` 模組，不改動核心邏輯
- **CON-002**: 使用 Flask 作為後端框架（輕量、與現有 Python 生態相容）
- **GUD-001**: 前端採用 Vanilla CSS + JavaScript，不引入 Tailwind 或其他 CSS 框架
- **PAT-001**: 遵循專案現有的繁體中文命名風格

## 2. Implementation Steps (實作步驟)

### Implementation Phase 1 (後端 API 建置)

- GOAL-001: 建立 Flask 後端，提供 PDF 上傳與轉換 API

| Task (任務) | Description (描述)                                                              | Completed (已完成) | Date (日期) |
| ----------- | ------------------------------------------------------------------------------- | ------------------ | ----------- |
| TASK-001    | **建立 `src/web/app.py`**: Flask 應用程式主檔案，設定路由與 CORS                | ✅                 | 2025-12-17  |
| TASK-002    | **建立 `/api/convert` 端點**: 接收 PDF 檔案與參數，呼叫 `converter.py` 進行轉換 | ✅                 | 2025-12-17  |
| TASK-003    | **建立 `/api/convert-split` 端點**: 支援逐頁拆分模式，回傳 ZIP 打包檔案         | ✅                 | 2025-12-17  |
| TASK-004    | **實作檔案管理**: 暫存目錄管理、下載後清理機制                                  | ✅                 | 2025-12-17  |

---

### Implementation Phase 2 (前端 UI 建置)

- GOAL-002: 建立現代化、美觀的前端網頁介面

| Task (任務) | Description (描述)                                                                 | Completed (已完成) | Date (日期) |
| ----------- | ---------------------------------------------------------------------------------- | ------------------ | ----------- |
| TASK-005    | **建立 `src/web/static/index.html`**: 主頁面結構，包含拖放區域、參數表單、下載區域 | ✅                 | 2025-12-17  |
| TASK-006    | **建立 `src/web/static/css/style.css`**: 現代化 CSS 樣式，深色主題、動畫效果       | ✅                 | 2025-12-17  |
| TASK-007    | **建立 `src/web/static/js/app.js`**: 前端邏輯，處理拖放上傳、API 呼叫、進度顯示    | ✅                 | 2025-12-17  |
| TASK-008    | **實作進度回饋**: 上傳/轉換過程中顯示進度條與狀態訊息                              | ✅                 | 2025-12-17  |

---

### Implementation Phase 3 (整合與打包)

- GOAL-003: 整合並提供啟動方式

| Task (任務) | Description (描述)                                                  | Completed (已完成) | Date (日期) |
| ----------- | ------------------------------------------------------------------- | ------------------ | ----------- |
| TASK-009    | **建立 `run_web.py`**: 入口腳本，啟動 Flask 開發伺服器              | ✅                 | 2025-12-17  |
| TASK-010    | **更新 `requirements.txt`**: 新增 Flask 依賴                        | ✅                 | 2025-12-17  |
| TASK-011    | **更新 `README.md`**: 新增 Web UI 使用說明                          | ✅                 | 2025-12-17  |
| TASK-012    | **建立 `src/web/__init__.py`**: 模組初始化檔案                      | ✅                 | 2025-12-17  |

---

### Implementation Phase 4 (Docker 容器化)

- GOAL-004: 打包為 Docker Image，方便部署與分發

| Task (任務) | Description (描述)                                                                          | Completed (已完成) | Date (日期) |
| ----------- | ------------------------------------------------------------------------------------------- | ------------------ | ----------- |
| TASK-013    | **建立 `Dockerfile`**: 基於 Python 3.11 slim，安裝 Poppler 與 Python 依賴，暴露 port 5000  | ✅                 | 2025-12-17  |
| TASK-014    | **建立 `.dockerignore`**: 排除 `.venv`、`output`、`__pycache__` 等不必要檔案               | ✅                 | 2025-12-17  |
| TASK-015    | **建立 `docker-compose.yml`**: 簡化本地開發與啟動流程                                       | ✅                 | 2025-12-17  |
| TASK-016    | **更新 `README.md`**: 新增 Docker 使用說明 (build & run 指令)                               | ✅                 | 2025-12-17  |

## 3. Alternatives (替代方案)

- **ALT-001**: **Gradio/Streamlit** — 開發快速，但客製化程度低，外觀較單調，不符合「現代化、美觀」需求。
- **ALT-002**: **FastAPI** — 效能較佳，但對此簡單專案而言 Flask 已足夠且更輕量。
- **ALT-003**: **React/Vue 前端框架** — 增加複雜度與學習曲線，純 HTML/CSS/JS 對此規模專案更合適。

## 4. Dependencies (依賴項)

- **DEP-001**: `flask>=3.0.0` — Web 框架
- **DEP-002**: 現有 `pdf2image`, `python-pptx`, `pypdf` 模組

## 5. Files (檔案)

```
pdf-to-pptx/
├── src/
│   ├── web/                      # [NEW] Web UI 模組
│   │   ├── __init__.py
│   │   ├── app.py                # Flask 應用程式
│   │   └── static/
│   │       ├── index.html        # 前端頁面
│   │       ├── css/
│   │       │   └── style.css     # 樣式表
│   │       └── js/
│   │           └── app.js        # 前端邏輯
│   ├── converter.py              # [EXISTING] 核心轉換邏輯
│   ├── splitter.py               # [EXISTING] PDF 拆分邏輯
│   └── main.py                   # [EXISTING] CLI 主程式
├── run_web.py                    # [NEW] Web 伺服器啟動腳本
├── Dockerfile                    # [NEW] Docker 映像檔定義
├── .dockerignore                 # [NEW] Docker 建置排除清單
├── docker-compose.yml            # [NEW] Docker Compose 設定
├── requirements.txt              # [MODIFY] 新增 Flask 依賴
└── README.md                     # [MODIFY] 新增 Web UI / Docker 說明
```

- **FILE-001**: `src/web/__init__.py` — Web 模組初始化
- **FILE-002**: `src/web/app.py` — Flask 路由與 API 邏輯
- **FILE-003**: `src/web/static/index.html` — 前端 HTML 頁面
- **FILE-004**: `src/web/static/css/style.css` — CSS 樣式
- **FILE-005**: `src/web/static/js/app.js` — 前端 JavaScript
- **FILE-006**: `run_web.py` — 啟動腳本
- **FILE-007**: `requirements.txt` — 修改：新增 flask 依賴
- **FILE-008**: `README.md` — 修改：新增 Web UI / Docker 使用說明
- **FILE-009**: `Dockerfile` — Docker 映像檔定義
- **FILE-010**: `.dockerignore` — 建置時排除的檔案清單
- **FILE-011**: `docker-compose.yml` — 簡化啟動流程

## 6. Testing (測試)

- **TEST-001**: **手動測試上傳**: 上傳各種大小的 PDF (1頁、50頁、接近 50MB)，驗證轉換正常
- **TEST-002**: **手動測試拆分模式**: 驗證 ZIP 檔案包含正確數量的 PPTX
- **TEST-003**: **手動測試參數調整**: 不同 DPI/Quality 產生不同檔案大小
- **TEST-004**: **手動測試錯誤處理**: 上傳非 PDF 檔案、超過大小限制時顯示錯誤訊息
- **TEST-005**: **瀏覽器相容性**: Chrome、Firefox、Safari 基本功能正常
- **TEST-006**: **Docker 建置**: `docker build` 成功完成，映像檔大小合理
- **TEST-007**: **Docker 執行**: `docker run` 後可正常存取 Web UI 並完成轉換

## 7. Risks & Assumptions (風險與假設)

- **RISK-001**: 大型 PDF 轉換可能耗時過長，需考慮逾時處理 (設定合理超時)
- **RISK-002**: 同時多人上傳可能造成伺服器負載過大 (開發環境下暫不處理)
- **ASSUMPTION-001**: Docker Image 為自足型 (self-contained)，內含 Poppler，使用者無需額外安裝任何依賴
- **ASSUMPTION-002**: 主要用於本機單人使用或小團隊部署，不考慮大規模生產環境

## 8. Related Specifications / Further Reading (相關規格 / 延伸閱讀)

- [Flask 官方文件](https://flask.palletsprojects.com/)
- [現有 README.md](file:///Users/samwang/Dev/pdf-to-pptx/README.md)
