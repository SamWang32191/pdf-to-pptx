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
    dpi: int = 200,
    image_format: str = 'JPEG',
    jpeg_quality: int = 95
) -> str:
    """
    將整份 PDF 轉換為單一 PPTX 檔案（每頁 PDF 對應一張投影片）。
    
    Args:
        pdf_path: PDF 檔案路徑
        output_pptx_path: 輸出的 PPTX 檔案路徑
        dpi: 圖片解析度 (預設 200)
        image_format: 圖片格式 'JPEG' 或 'PNG' (預設 'JPEG')
        jpeg_quality: JPEG 壓縮品質 1-100 (預設 95)
        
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
    # 若輸出為 JPEG，先將 PDF 轉為不透明 (JPEG 不支援透明度)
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
            suffix = '.jpg' if image_format.upper() == 'JPEG' else '.png'
            temp_image_path = Path(temp_dir) / f"page_{idx + 1:03d}{suffix}"
            
            save_kwargs = {}
            if image_format.upper() == 'JPEG':
                save_kwargs['quality'] = jpeg_quality
                # 確保 JPEG 沒有 alpha channel
                if image.mode in ('RGBA', 'LA'):
                    image = image.convert('RGB')
            
            image.save(temp_image_path, image_format, **save_kwargs)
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
    dpi: int = 200,
    image_format: str = 'JPEG',
    jpeg_quality: int = 95
) -> str:
    """
    將單頁 PDF 轉換為 PPTX 檔案。
    
    透過將 PDF 頁面轉換為圖片，然後嵌入 PPTX 投影片的方式，
    確保視覺外觀與原始 PDF 一致。
    
    Args:
        pdf_page_path: 單頁 PDF 檔案路徑
        output_pptx_path: 輸出的 PPTX 檔案路徑
        dpi: 圖片解析度 (預設 200)
        image_format: 圖片格式 'JPEG' 或 'PNG' (預設 'JPEG')
        jpeg_quality: JPEG 壓縮品質 1-100 (預設 95)
        
    Returns:
        生成的 PPTX 檔案路徑
        
    Raises:
        FileNotFoundError: 當輸入檔案不存在時
    """
    return convert_pdf_to_pptx(
        pdf_page_path, 
        output_pptx_path, 
        dpi, 
        image_format=image_format, 
        jpeg_quality=jpeg_quality
    )
