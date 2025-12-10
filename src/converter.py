"""PDF 轉 PPTX 模組 - 將 PDF 轉換為 PPTX 投影片"""
import os
import tempfile
from pathlib import Path

from pdf2image import convert_from_path
from pptx import Presentation
from pptx.util import Inches


def convert_pdf_to_pptx(
    pdf_path: str, 
    output_pptx_path: str, 
    dpi: int = 200
) -> str:
    """
    將整份 PDF 轉換為單一 PPTX 檔案（每頁 PDF 對應一張投影片）。
    
    Args:
        pdf_path: PDF 檔案路徑
        output_pptx_path: 輸出的 PPTX 檔案路徑
        dpi: 圖片解析度 (預設 200)
        
    Returns:
        生成的 PPTX 檔案路徑
        
    Raises:
        FileNotFoundError: 當輸入檔案不存在時
    """
    pdf_file = Path(pdf_path)
    
    if not pdf_file.exists():
        raise FileNotFoundError(f"PDF 檔案不存在: {pdf_path}")
    
    output_path = Path(output_pptx_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # PDF 轉圖片 (使用 pdf2image，需要 poppler)
    images = convert_from_path(pdf_path, dpi=dpi)
    
    if not images:
        raise ValueError(f"無法將 PDF 轉換為圖片: {pdf_path}")
    
    # 建立 PPTX
    prs = Presentation()
    
    # 設定投影片大小 (16:9 寬螢幕)
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # 建立暫存目錄
    temp_dir = tempfile.mkdtemp(prefix='pptx_images_')
    temp_images = []
    
    try:
        for idx, image in enumerate(images):
            # 儲存暫存圖片
            temp_image_path = Path(temp_dir) / f"page_{idx + 1:03d}.png"
            image.save(temp_image_path, 'PNG')
            temp_images.append(temp_image_path)
            
            # 新增投影片
            blank_layout = prs.slide_layouts[6]  # 空白版面配置
            slide = prs.slides.add_slide(blank_layout)
            
            # 計算圖片在投影片中的位置與大小 (保持比例並置中)
            img_width, img_height = image.size
            slide_width = prs.slide_width
            slide_height = prs.slide_height
            
            # 計算縮放比例
            width_ratio = slide_width / Inches(img_width / dpi)
            height_ratio = slide_height / Inches(img_height / dpi)
            scale = min(width_ratio, height_ratio)
            
            final_width = Inches(img_width / dpi) * scale
            final_height = Inches(img_height / dpi) * scale
            
            # 置中
            left = (slide_width - final_width) / 2
            top = (slide_height - final_height) / 2
            
            slide.shapes.add_picture(
                str(temp_image_path),
                left,
                top,
                final_width,
                final_height
            )
        
        prs.save(output_pptx_path)
        
    finally:
        # 清理暫存圖片
        for temp_img in temp_images:
            if temp_img.exists():
                temp_img.unlink()
        if Path(temp_dir).exists():
            Path(temp_dir).rmdir()
    
    return str(output_pptx_path)


def convert_pdf_page_to_pptx(
    pdf_page_path: str, 
    output_pptx_path: str, 
    dpi: int = 200
) -> str:
    """
    將單頁 PDF 轉換為 PPTX 檔案。
    
    透過將 PDF 頁面轉換為圖片，然後嵌入 PPTX 投影片的方式，
    確保視覺外觀與原始 PDF 一致。
    
    Args:
        pdf_page_path: 單頁 PDF 檔案路徑
        output_pptx_path: 輸出的 PPTX 檔案路徑
        dpi: 圖片解析度 (預設 200)
        
    Returns:
        生成的 PPTX 檔案路徑
        
    Raises:
        FileNotFoundError: 當輸入檔案不存在時
    """
    return convert_pdf_to_pptx(pdf_page_path, output_pptx_path, dpi)
