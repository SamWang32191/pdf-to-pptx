# PDF 轉 PPTX 轉換工具

將 PDF 檔案轉換為 PPTX 格式的命令列工具。

## 功能特色

- 📄 整份 PDF 轉換為單一 PPTX（預設）
- � 可選逐頁拆分，每頁產生獨立 PPTX
- 🖼️ 透過圖片嵌入方式保留原始 PDF 視覺外觀
- ⚙️ 可調整輸出解析度 (DPI)

## 系統需求

- Python 3.9+
- macOS / Linux
- [Poppler](https://poppler.freedesktop.org/) (pdf2image 的必要依賴)

### 安裝 Poppler

**macOS:**
```bash
brew install poppler
```

**Ubuntu/Debian:**
```bash
sudo apt-get install poppler-utils
```

## 安裝

```bash
# 建立並啟動虛擬環境
python3 -m venv .venv
source .venv/bin/activate

# 安裝依賴
pip install -r requirements.txt
```

## 使用方式

### 基本用法（整份轉換）

```bash
# 啟動虛擬環境
source .venv/bin/activate

# 轉換 PDF（整份 PDF → 單一 PPTX）
python -m src.main document.pdf
```

輸出：`output/document.pptx`（一份 PPTX，包含所有頁面）

### 逐頁拆分模式

```bash
# 每頁產生獨立的 PPTX 檔案
python -m src.main document.pdf --split
```

輸出：`output/document_page_001.pptx`, `output/document_page_002.pptx`, ...

### 進階選項

```bash
# 指定輸出目錄
python -m src.main document.pdf -o my_output

# 調整圖片解析度 (預設 200 DPI)
python -m src.main document.pdf -d 300

# 拆分模式 + 保留暫存的單頁 PDF 檔案
python -m src.main document.pdf --split --keep-temp

# 查看所有選項
python -m src.main --help
```

### CLI 選項說明

| 選項 | 說明 | 預設值 |
|------|------|--------|
| `-o, --output-dir` | 輸出目錄路徑 | `output` |
| `-d, --dpi` | 圖片解析度 (DPI) | `200` |
| `--split` | 逐頁拆分，每頁產生獨立 PPTX | `False` |
| `--keep-temp` | 保留暫存的單頁 PDF (僅 --split 模式) | `False` |

## 輸出範例

### 預設模式

```
📄 處理檔案: document.pdf
🔄 正在轉換為 PPTX...

✅ 轉換完成！
   輸出檔案: /path/to/output/document.pptx
```

### 拆分模式

```
📄 處理檔案: document.pdf
📂 正在拆分 PDF...
   ✓ 拆分完成，共 5 頁
🔄 正在轉換為 PPTX...
   轉換進度  [####################################]  5/5

✅ 轉換完成！
   輸出目錄: /path/to/output
   產生 5 個 PPTX 檔案
```

## 專案結構

```
pdf-to-pptx/
├── src/
│   ├── __init__.py
│   ├── splitter.py    # PDF 拆分模組
│   ├── converter.py   # PPTX 轉換模組
│   └── main.py        # CLI 主程式
├── tests/
├── output/            # 預設輸出目錄
├── requirements.txt
├── run.py             # 入口腳本
└── README.md
```

## 依賴套件

- `pdf2image` - PDF 轉圖片
- `python-pptx` - 建立 PPTX 檔案
- `pypdf` - PDF 拆分處理
- `click` - CLI 框架

## License

MIT
