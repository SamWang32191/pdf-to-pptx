"""PDF 拆分模組 - 將多頁 PDF 拆分為單頁檔案"""
import os
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def split_pdf(input_path: str, output_dir: str) -> list[str]:
    """
    將 PDF 檔案拆分為多個單頁 PDF 檔案。
    
    Args:
        input_path: 輸入的 PDF 檔案路徑
        output_dir: 輸出目錄路徑
        
    Returns:
        生成的單頁 PDF 檔案路徑列表
        
    Raises:
        FileNotFoundError: 當輸入檔案不存在時
        ValueError: 當輸入檔案不是有效的 PDF 時
    """
    input_file = Path(input_path)
    
    if not input_file.exists():
        raise FileNotFoundError(f"PDF 檔案不存在: {input_path}")
    
    if not input_file.suffix.lower() == '.pdf':
        raise ValueError(f"檔案不是 PDF 格式: {input_path}")
    
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    reader = PdfReader(input_path)
    total_pages = len(reader.pages)
    output_files: list[str] = []
    
    base_name = input_file.stem
    
    for page_num in range(total_pages):
        writer = PdfWriter()
        writer.add_page(reader.pages[page_num])
        
        output_filename = f"{base_name}_page_{page_num + 1:03d}.pdf"
        output_file_path = output_path / output_filename
        
        with open(output_file_path, 'wb') as f:
            writer.write(f)
        
        output_files.append(str(output_file_path))
    
    return output_files
