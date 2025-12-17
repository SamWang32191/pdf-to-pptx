# PDF 轉 PPTX 轉換工具

將 PDF 檔案轉換為 PPTX 格式，支援命令列與 Web UI 兩種使用方式。

## 功能特色

- 📄 整份 PDF 轉換為單一 PPTX（預設）
- 🔀 可選逐頁拆分，每頁產生獨立 PPTX
- 🖼️ 透過圖片嵌入方式保留原始 PDF 視覺外觀
- 📉 **支援 JPEG 壓縮，有效縮小檔案體積**
- ⚙️ 可調整輸出解析度 (DPI) 與壓縮品質
- 🌐 **Web UI 介面**：拖放上傳、即時轉換
- 🐳 **Docker 支援**：一鍵部署，無需安裝依賴

---

## 快速開始

### 方式一：使用 Docker（推薦）

無需安裝任何依賴，直接使用 Docker Image。

```bash
# 建置 Docker Image
docker build -t pdf-to-pptx .

# 啟動服務
docker run -p 8080:8080 pdf-to-pptx

# 或使用 Docker Compose
docker-compose up -d
```

開啟瀏覽器訪問：**http://localhost:8080**

### 方式二：本地安裝

#### 系統需求

- Python 3.9+
- macOS / Linux
- [Poppler](https://poppler.freedesktop.org/) (pdf2image 的必要依賴)

#### 安裝 Poppler

**macOS:**
```bash
brew install poppler
```

**Ubuntu/Debian:**
```bash
sudo apt-get install poppler-utils
```

#### 安裝 Python 依賴

```bash
# 建立並啟動虛擬環境
python3 -m venv .venv
source .venv/bin/activate

# 安裝依賴
pip install -r requirements.txt
```

---

## 使用方式

### Web UI（推薦）

```bash
# 啟動 Web 伺服器
python run_web.py
```

開啟瀏覽器訪問：**http://localhost:8080**

功能：
- 拖放或點擊上傳 PDF 檔案
- 調整 DPI (100-300) 與 JPEG 品質 (50-100)
- 選擇「整份轉換」或「逐頁拆分」模式
- 自動下載產生的 PPTX 或 ZIP 檔案

### 命令列 (CLI)

#### 基本用法（整份轉換）

```bash
# 轉換 PDF（整份 PDF → 單一 PPTX）
python -m src.main document.pdf
```

輸出：`output/document.pptx`

#### 縮小檔案大小範例

```bash
# 設定 JPEG 品質為 75 (大幅縮小檔案)
python -m src.main document.pdf -q 75

# 同時降低解析度與品質
python -m src.main document.pdf -d 150 -q 70
```

#### 逐頁拆分模式

```bash
# 每頁產生獨立的 PPTX 檔案
python -m src.main document.pdf --split
```

輸出：`output/document_page_001.pptx`, `output/document_page_002.pptx`, ...

#### CLI 選項說明

| 選項 | 說明 | 預設值 |
|------|------|--------|
| `-o, --output-dir` | 輸出目錄路徑 | `output` |
| `-d, --dpi` | 圖片解析度 (DPI) | `200` |
| `-q, --quality` | JPEG 圖片品質 (1-100) | `95` |
| `--split` | 逐頁拆分，每頁產生獨立 PPTX | `False` |
| `--keep-temp` | 保留暫存的單頁 PDF (僅 --split 模式) | `False` |

---

## 檔案大小最佳化

本工具將 PDF 頁面轉換為圖片嵌入 PPTX。為了平衡畫質與檔案大小，預設使用 **JPEG 格式 (Quality 95)**。

若檔案仍然過大，可以：
1. **降低品質**: 使用 `-q 80` 或更低（Web UI 可用滑桿調整）
2. **降低解析度**: 使用 `-d 150` (預設為 200)

---

## Docker 使用說明

### 建置 Image

```bash
docker build -t pdf-to-pptx .
```

### 啟動容器

```bash
# 前景執行
docker run -p 8080:8080 pdf-to-pptx

# 背景執行
docker run -d -p 8080:8080 --name pdf-to-pptx pdf-to-pptx
```

### 使用 Docker Compose

```bash
# 啟動
docker-compose up -d

# 停止
docker-compose down

# 查看日誌
docker-compose logs -f
```

---

## 已知問題與 FAQ

**Q: 為什麼產生的 PPTX 無法編輯文字？**
A: 本工具採用「轉圖」策略，將 PDF 頁面轉為圖片以確保排版絕對正確。因此文字會變成圖片的一部分。

**Q: 檔案還是很大怎麼辦？**
A: PDF 頁面轉為高解析度圖片確實佔佔空間。建議嘗試 `-q 70`，通常能在肉眼難以察覺差異下大幅縮減體積。

**Q: Web UI 上傳檔案大小限制？**
A: 預設最大 50 MB。

---

## 專案結構

```
pdf-to-pptx/
├── src/
│   ├── __init__.py
│   ├── splitter.py        # PDF 拆分模組
│   ├── converter.py       # PPTX 轉換模組
│   ├── main.py            # CLI 主程式
│   └── web/               # Web UI 模組
│       ├── __init__.py
│       ├── app.py         # Flask 應用程式
│       └── static/
│           ├── index.html
│           ├── css/style.css
│           └── js/app.js
├── output/                # 預設輸出目錄
├── run_web.py             # Web 伺服器啟動腳本
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## License

MIT
