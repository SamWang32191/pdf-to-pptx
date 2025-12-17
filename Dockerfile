# PDF 轉 PPTX Web UI - Docker Image
# 自足型 (self-contained)，內含 Poppler，使用者無需額外安裝任何依賴

FROM python:3.11-slim

# 設定環境變數
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    FLASK_APP=src.web.app \
    FLASK_ENV=production

# 安裝系統依賴 (Poppler for pdf2image)
RUN apt-get update && apt-get install -y --no-install-recommends \
    poppler-utils \
    && rm -rf /var/lib/apt/lists/* \
    && apt-get clean

# 建立工作目錄
WORKDIR /app

# 複製依賴檔案並安裝
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 複製應用程式程式碼
COPY src/ ./src/
COPY run_web.py .

# 建立輸出目錄
RUN mkdir -p /app/output

# 暴露 port
EXPOSE 8080

# 健康檢查
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/api/health')" || exit 1

# 啟動命令 (使用 Flask 內建伺服器，適合小規模使用)
CMD ["python", "run_web.py"]
