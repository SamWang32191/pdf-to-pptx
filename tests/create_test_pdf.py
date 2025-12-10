"""建立測試用 PDF 檔案"""
from pypdf import PdfWriter
from pathlib import Path


def create_test_pdf_simple(output_path: str, num_pages: int = 3):
    """使用 pypdf 建立簡單的測試 PDF"""
    writer = PdfWriter()
    
    for i in range(num_pages):
        # 建立空白頁面 (A4 尺寸 in points: 595 x 842)
        writer.add_blank_page(width=595, height=842)
    
    with open(output_path, 'wb') as f:
        writer.write(f)
    
    print(f"建立測試 PDF: {output_path} ({num_pages} 頁)")


if __name__ == '__main__':
    tests_dir = Path(__file__).parent
    create_test_pdf_simple(str(tests_dir / 'test_document.pdf'), 3)
