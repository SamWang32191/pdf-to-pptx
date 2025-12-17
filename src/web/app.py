"""Flask Web 應用程式 - PDF 轉 PPTX Web UI"""
import os
import shutil
import tempfile
import zipfile
from pathlib import Path

from flask import Flask, request, jsonify, send_file, send_from_directory, after_this_request

from ..converter import convert_pdf_to_pptx
from ..splitter import split_pdf

app = Flask(__name__, static_folder='static', static_url_path='')

# 設定
MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50MB
ALLOWED_EXTENSIONS = {'pdf'}
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH


def allowed_file(filename: str) -> bool:
    """檢查檔案副檔名是否允許"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': '伺服器內部錯誤'}), 500


@app.errorhandler(413)
def request_entity_too_large(error):
    return jsonify({'error': '檔案過大 (限制 50MB)'}), 413


@app.route('/')
def index():
    """首頁"""
    return send_from_directory(app.static_folder, 'index.html')


@app.route('/api/convert', methods=['POST'])
def convert():
    """
    整份 PDF 轉換為單一 PPTX
    
    Request:
        - file: PDF 檔案
        - dpi: 圖片解析度 (預設 200)
        - quality: JPEG 品質 (預設 95)
    
    Response:
        - PPTX 檔案下載
    """
    if 'file' not in request.files:
        return jsonify({'error': '未提供檔案'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': '未選擇檔案'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': '僅支援 PDF 檔案'}), 400
    
    # 取得參數
    dpi = request.form.get('dpi', 200, type=int)
    quality = request.form.get('quality', 95, type=int)
    
    # 限制範圍
    dpi = max(100, min(300, dpi))
    quality = max(50, min(100, quality))
    
    # 建立暫存目錄
    temp_dir = tempfile.mkdtemp(prefix='pdf_convert_')
    
    try:
        # 儲存上傳的 PDF
        pdf_filename = Path(file.filename).stem
        pdf_path = Path(temp_dir) / 'input.pdf'
        file.save(str(pdf_path))
        
        # 轉換
        pptx_path = Path(temp_dir) / f'{pdf_filename}.pptx'
        convert_pdf_to_pptx(
            str(pdf_path),
            str(pptx_path),
            dpi=dpi,
            image_format='JPEG',
            jpeg_quality=quality
        )
        
        @after_this_request
        def cleanup(response):
            try:
                if os.path.exists(temp_dir):
                    shutil.rmtree(temp_dir)
            except Exception:
                pass
            return response
            
        # 回傳檔案
        return send_file(
            str(pptx_path),
            as_attachment=True,
            download_name=f'{pdf_filename}.pptx',
            mimetype='application/vnd.openxmlformats-officedocument.presentationml.presentation'
        )
    
    except Exception as e:
        # 出錯時也要清理
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
        return jsonify({'error': f'轉換失敗: {str(e)}'}), 500


@app.route('/api/convert-split', methods=['POST'])
def convert_split():
    """
    逐頁拆分模式：每頁產生獨立 PPTX，打包為 ZIP
    
    Request:
        - file: PDF 檔案
        - dpi: 圖片解析度 (預設 200)
        - quality: JPEG 品質 (預設 95)
    
    Response:
        - ZIP 檔案下載 (包含多個 PPTX)
    """
    if 'file' not in request.files:
        return jsonify({'error': '未提供檔案'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': '未選擇檔案'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': '僅支援 PDF 檔案'}), 400
    
    # 取得參數
    dpi = request.form.get('dpi', 200, type=int)
    quality = request.form.get('quality', 95, type=int)
    
    # 限制範圍
    dpi = max(100, min(300, dpi))
    quality = max(50, min(100, quality))
    
    # 建立暫存目錄
    temp_dir = tempfile.mkdtemp(prefix='pdf_split_convert_')
    split_dir = Path(temp_dir) / 'split'
    pptx_dir = Path(temp_dir) / 'pptx'
    split_dir.mkdir()
    pptx_dir.mkdir()
    
    try:
        # 儲存上傳的 PDF
        pdf_filename = Path(file.filename).stem
        pdf_path = Path(temp_dir) / 'input.pdf'
        file.save(str(pdf_path))
        
        # 拆分 PDF
        single_pages = split_pdf(str(pdf_path), str(split_dir))
        
        # 逐頁轉換
        for page_pdf in single_pages:
            page_path = Path(page_pdf)
            pptx_name = f'{pdf_filename}_{page_path.stem}.pptx'
            pptx_path = pptx_dir / pptx_name
            
            convert_pdf_to_pptx(
                str(page_pdf),
                str(pptx_path),
                dpi=dpi,
                image_format='JPEG',
                jpeg_quality=quality
            )
        
        # 打包為 ZIP
        zip_path = Path(temp_dir) / f'{pdf_filename}_pages.zip'
        with zipfile.ZipFile(str(zip_path), 'w', zipfile.ZIP_DEFLATED) as zf:
            for pptx_file in pptx_dir.glob('*.pptx'):
                zf.write(str(pptx_file), pptx_file.name)
        
        @after_this_request
        def cleanup_split(response):
            try:
                if os.path.exists(temp_dir):
                    shutil.rmtree(temp_dir)
            except Exception:
                pass
            return response
            
        # 回傳 ZIP
        return send_file(
            str(zip_path),
            as_attachment=True,
            download_name=f'{pdf_filename}_pages.zip',
            mimetype='application/zip'
        )
    
    except Exception as e:
        # 出錯時也要清理
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
        return jsonify({'error': f'轉換失敗: {str(e)}'}), 500


@app.route('/api/health', methods=['GET'])
def health():
    """健康檢查端點"""
    return jsonify({'status': 'ok'})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)
