#!/usr/bin/env python3
"""生成 cpu_gpu_hybrid.svg/pdf - CPU/GPU 混合数据流示意图"""

from __future__ import annotations

import os
from xml.sax.saxutils import escape

import cairosvg


OUTPUT_DIR = os.path.join(
    os.path.dirname(__file__), "..", "chapters", "ch04_gpu_acceleration", "figures"
)


def rect(x, y, w, h, fill, stroke, stroke_width=1.5, rx=6, ry=6, extra=""):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" ry="{ry}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}" {extra}/>'
    )


def line(x1, y1, x2, y2, stroke="#666", width=1.5, marker_end=None, marker_start=None, dash=None):
    attrs = [
        f'x1="{x1}"',
        f'y1="{y1}"',
        f'x2="{x2}"',
        f'y2="{y2}"',
        f'stroke="{stroke}"',
        f'stroke-width="{width}"',
    ]
    if marker_end:
        attrs.append(f'marker-end="url(#{marker_end})"')
    if marker_start:
        attrs.append(f'marker-start="url(#{marker_start})"')
    if dash:
        attrs.append(f'stroke-dasharray="{dash}"')
    return f"<line {' '.join(attrs)}/>"


def text(x, y, content, size=12, anchor="middle", fill="#333", weight=None, style=None):
    attrs = [
        f'x="{x}"',
        f'y="{y}"',
        f'text-anchor="{anchor}"',
        f'font-size="{size}"',
        'font-family="Noto Sans CJK SC, sans-serif"',
        f'fill="{fill}"',
    ]
    if weight:
        attrs.append(f'font-weight="{weight}"')
    if style:
        attrs.append(f'font-style="{style}"')
    return f"<text {' '.join(attrs)}>{escape(content)}</text>"


def multiline_text(x, y, lines, size=12, anchor="middle", fill="#333", weight=None, line_gap=16):
    attrs = [
        f'x="{x}"',
        f'y="{y}"',
        f'text-anchor="{anchor}"',
        f'font-size="{size}"',
        'font-family="Noto Sans CJK SC, sans-serif"',
        f'fill="{fill}"',
    ]
    if weight:
        attrs.append(f'font-weight="{weight}"')
    parts = [f"<text {' '.join(attrs)}>"]
    for i, item in enumerate(lines):
        dy = 0 if i == 0 else line_gap
        parts.append(f'<tspan x="{x}" dy="{dy}">{escape(item)}</tspan>')
    parts.append("</text>")
    return "".join(parts)


def build_svg():
    elements = []
    elements.append('<?xml version="1.0" encoding="UTF-8"?>')
    elements.append(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 560" width="100%" height="100%">'
    )
    elements.append(
        "<defs>"
        '<marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
        '<path d="M0,0 L0,6 L7,3 z" fill="#666"/>'
        "</marker>"
        '<marker id="arrow-blue" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
        '<path d="M0,0 L0,6 L7,3 z" fill="#4A86E8"/>'
        "</marker>"
        '<marker id="arrow-green" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
        '<path d="M0,0 L0,6 L7,3 z" fill="#6AA84F"/>'
        "</marker>"
        "</defs>"
    )
    elements.append(rect(0, 0, 1000, 560, "white", "none", stroke_width=0, rx=0, ry=0))
    elements.append(text(500, 34, "CPU/GPU 混合数据流", size=20, weight="bold"))
    elements.append(
        rect(24, 60, 952, 470, "none", "#666", stroke_width=1.0, rx=10, ry=10, extra='stroke-dasharray="6,4"')
    )

    # 左侧 CPU 解析 / 建模
    elements.append(rect(50, 100, 250, 90, "#E8F0FE", "#4A86E8"))
    elements.append(text(175, 132, "CPU: 解析 / 建模", size=15, weight="bold"))
    elements.append(multiline_text(175, 157, ["读取 LEF / DEF / SPEF", "构建时序与几何模型"], size=12, line_gap=16))

    # 左下 CPU 候选收集
    elements.append(rect(50, 220, 250, 110, "#FCE5CD", "#E69138"))
    elements.append(text(175, 252, "CPU: 候选收集", size=15, weight="bold"))
    elements.append(multiline_text(175, 277, ["筛选 gate", "展开局部 spot window", "形成批量输入"], size=12, line_gap=16))

    # GPU 批量评分
    elements.append(rect(360, 125, 280, 245, "#D9E2D7", "#6AA84F"))
    elements.append(text(500, 152, "GPU: 批量 spot scoring", size=15, weight="bold"))
    elements.append(text(500, 171, "并行 kernel / coalesced access", size=11, fill="#4B6B3C"))

    tile_xs = [388, 452, 516, 580]
    tile_ys = [198, 252]
    tile_scores = [["s1", "s2", "s3", "s4"], ["s5", "s6", "s7", "s8"]]
    for row, y in enumerate(tile_ys):
        for col, x in enumerate(tile_xs):
            elements.append(rect(x, y, 50, 34, "#F5F9F4", "#8FB58A", stroke_width=1.0, rx=4, ry=4))
            elements.append(text(x + 25, y + 21, tile_scores[row][col], size=11, fill="#52734C"))
            elements.append(line(x + 8, y + 26, x + 42, y + 26, stroke="#8FB58A", width=1.0))
    elements.append(text(500, 334, "一次调度评估一批候选点", size=11, fill="#4B6B3C"))

    # 右侧 top-k / proposal / apply
    elements.append(rect(690, 100, 260, 70, "#FCE5CD", "#E69138"))
    elements.append(text(820, 128, "CPU: top-k", size=15, weight="bold"))
    elements.append(text(820, 150, "保留最优 proposal", size=12))

    elements.append(rect(690, 200, 260, 70, "#FCE5CD", "#E69138"))
    elements.append(text(820, 228, "CPU: proposal", size=15, weight="bold"))
    elements.append(text(820, 250, "组装 move / net 更新", size=12))

    elements.append(rect(690, 300, 260, 95, "#D9E2D7", "#6AA84F"))
    elements.append(text(820, 329, "CPU: move apply / sizing", size=15, weight="bold"))
    elements.append(multiline_text(820, 353, ["提交 layout 更新", "触发后续 sizing"], size=12, line_gap=15))

    # 连接线
    elements.append(line(175, 190, 175, 220, marker_end="arrow"))
    elements.append(line(300, 275, 360, 275, marker_end="arrow"))
    elements.append(text(330, 266, "batch", size=10, fill="#B36B00"))
    elements.append(line(640, 245, 690, 245, marker_end="arrow"))
    elements.append(text(651, 236, "scores", size=10, fill="#4B6B3C"))
    elements.append(line(820, 170, 820, 200, marker_end="arrow"))
    elements.append(line(820, 270, 820, 300, marker_end="arrow"))

    # 额外的流程说明
    elements.append(text(500, 398, "CPU 负责控制流与最终提交，GPU 负责高吞吐评分", size=12, fill="#555"))
    elements.append(text(500, 422, "混合数据流把耗时的 spot 评估批量化，其余决策留在 CPU 端", size=12, fill="#555"))

    elements.append("</svg>")
    return "\n  ".join(elements)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    svg_path = os.path.join(OUTPUT_DIR, "cpu_gpu_hybrid.svg")
    pdf_path = os.path.join(OUTPUT_DIR, "cpu_gpu_hybrid.pdf")
    svg = build_svg()
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    cairosvg.svg2pdf(bytestring=svg.encode("utf-8"), write_to=pdf_path)
    print(f"✓ Generated: {svg_path}")
    print(f"✓ Generated: {pdf_path}")


if __name__ == "__main__":
    main()
