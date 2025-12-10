"""主程式與 CLI 介面"""
import os
import shutil
import tempfile
from pathlib import Path

import click

from .splitter import split_pdf
from .converter import convert_pdf_to_pptx, convert_pdf_page_to_pptx


@click.command()
@click.argument('input_pdf', type=click.Path(exists=True))
@click.option(
    '-o', '--output-dir',
    type=click.Path(),
    default='output',
    help='輸出目錄 (預設: output)'
)
@click.option(
    '-d', '--dpi',
    type=int,
    default=200,
    help='圖片解析度 DPI (預設: 200)'
)
@click.option(
    '-q', '--quality',
    type=int,
    default=95,
    help='JPEG 圖片品質 1-100 (預設: 95)'
)
@click.option(
    '--split',
    is_flag=True,
    default=False,
    help='逐頁拆分，每頁產生獨立的 PPTX 檔案'
)
@click.option(
    '--keep-temp',
    is_flag=True,
    default=False,
    help='保留暫存的單頁 PDF 檔案 (僅在 --split 模式下有效)'
)
def main(input_pdf: str, output_dir: str, dpi: int, quality: int, split: bool, keep_temp: bool):
    """
    PDF 轉 PPTX 轉換工具
    
    將 INPUT_PDF 轉換為 PPTX 檔案。
    
    預設模式：整份 PDF 轉換為單一 PPTX 檔案（每頁 PDF 對應一張投影片）。
    
    拆分模式 (--split)：將每一頁拆分並轉換為獨立的 PPTX 檔案。
    
    範例:
        python -m src.main document.pdf
        python -m src.main document.pdf --split
        python -m src.main document.pdf -q 80 (降低檔案大小)
    """
    input_path = Path(input_pdf)
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    click.echo(f"📄 處理檔案: {input_path.name}")
    click.echo(f"⚙️ 設定: DPI={dpi}, Quality={quality}")
    
    if split:
        # 拆分模式：每頁產生獨立 PPTX
        _convert_split_mode(input_path, output_path, dpi, quality, keep_temp)
    else:
        # 預設模式：整份 PDF 轉換為單一 PPTX
        _convert_single_mode(input_path, output_path, dpi, quality)


def _convert_single_mode(input_path: Path, output_path: Path, dpi: int, quality: int):
    """整份 PDF 轉換為單一 PPTX"""
    click.echo("🔄 正在轉換為 PPTX...")
    
    pptx_name = input_path.stem + '.pptx'
    pptx_output = output_path / pptx_name
    
    convert_pdf_to_pptx(
        str(input_path),
        str(pptx_output),
        dpi=dpi,
        image_format='JPEG',
        jpeg_quality=quality
    )
    
    click.echo(f"\n✅ 轉換完成！")
    click.echo(f"   輸出檔案: {pptx_output.absolute()}")


def _convert_split_mode(input_path: Path, output_path: Path, dpi: int, quality: int, keep_temp: bool):
    """逐頁拆分模式：每頁產生獨立 PPTX"""
    temp_dir = tempfile.mkdtemp(prefix='pdf_split_')
    
    try:
        # Step 1: 拆分 PDF
        click.echo("📂 正在拆分 PDF...")
        single_pages = split_pdf(str(input_path), temp_dir)
        click.echo(f"   ✓ 拆分完成，共 {len(single_pages)} 頁")
        
        # Step 2: 逐頁轉換為 PPTX
        click.echo("🔄 正在轉換為 PPTX...")
        pptx_files = []
        
        with click.progressbar(
            single_pages,
            label='   轉換進度',
            show_pos=True
        ) as pages:
            for page_pdf in pages:
                page_path = Path(page_pdf)
                pptx_name = page_path.stem + '.pptx'
                pptx_output = output_path / pptx_name
                
                convert_pdf_page_to_pptx(
                    str(page_pdf),
                    str(pptx_output),
                    dpi=dpi,
                    image_format='JPEG',
                    jpeg_quality=quality
                )
                pptx_files.append(str(pptx_output))
        
        click.echo(f"\n✅ 轉換完成！")
        click.echo(f"   輸出目錄: {output_path.absolute()}")
        click.echo(f"   產生 {len(pptx_files)} 個 PPTX 檔案")
        
    finally:
        # 清理暫存目錄
        if not keep_temp and os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
        elif keep_temp:
            click.echo(f"   暫存目錄: {temp_dir}")


if __name__ == '__main__':
    main()
