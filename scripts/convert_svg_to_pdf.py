#!/usr/bin/env python3
"""将所有 SVG 文件转换为 PDF 格式，以便 LaTeX 编译"""

import os
import glob
import cairosvg

def convert_svg_to_pdf():
    """转换所有 SVG 文件到 PDF"""
    
    # 查找所有 SVG 文件
    svg_files = glob.glob('/home/SCUT_grad_paper/chapters/*/figures/*.svg')
    
    for svg_file in svg_files:
        pdf_file = svg_file.replace('.svg', '.pdf')
        try:
            cairosvg.svg2pdf(url=svg_file, write_to=pdf_file)
            print(f"✓ Converted: {os.path.basename(svg_file)} -> {os.path.basename(pdf_file)}")
        except Exception as e:
            print(f"✗ Failed to convert {svg_file}: {e}")

if __name__ == '__main__':
    convert_svg_to_pdf()
