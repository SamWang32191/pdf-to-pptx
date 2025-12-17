#!/usr/bin/env python3
"""啟動 PDF 轉 PPTX Web 伺服器"""

from src.web.app import app

if __name__ == '__main__':
    print("🚀 啟動 PDF 轉 PPTX Web 伺服器...")
    print("📍 開啟瀏覽器訪問: http://localhost:8080")
    print("⏹️  按 Ctrl+C 停止伺服器")
    app.run(debug=True, host='0.0.0.0', port=8080)
