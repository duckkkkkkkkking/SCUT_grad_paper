#!/usr/bin/env python3
"""生成 inline_hpwl_bbox.svg/pdf - 旧方案与新方案的 HPWL 计算对比图"""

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
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1180 560" width="100%" height="100%">'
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
    elements.append(rect(0, 0, 1180, 560, "white", "none", stroke_width=0, rx=0, ry=0))
    elements.append(text(590, 34, "HPWL 计算路径对比", size=20, weight="bold"))
    elements.append(
        rect(24, 60, 1132, 470, "none", "#666", stroke_width=1.0, rx=10, ry=10, extra='stroke-dasharray="6,4"')
    )
    elements.append(line(590, 70, 590, 520, stroke="#999", width=1.0, dash="5,4"))

    # 左侧旧方案面板
    elements.append(rect(50, 100, 520, 390, "#FFF3F0", "#C00000", rx=8, ry=8))
    elements.append(rect(50, 100, 520, 42, "#F8D7D5", "#C00000", rx=8, ry=8))
    elements.append(text(310, 126, "旧方案：CPU 对每个 (gate, spot) 回调 HPWL", size=15, weight="bold", fill="#8A1C1C"))

    elements.append(text(310, 158, "每个候选点都要经过 host 回调，重复计算开销高", size=11, fill="#8A1C1C"))

    elements.append(rect(90, 190, 105, 64, "#E8F0FE", "#4A86E8"))
    elements.append(text(142, 217, "gate", size=15, weight="bold"))
    elements.append(text(142, 240, "固定驱动点", size=11))

    spot_y = [190, 260, 330]
    spot_labels = ["spot A", "spot B", "spot C"]
    for y, label in zip(spot_y, spot_labels):
        elements.append(rect(250, y, 132, 52, "#FCE5CD", "#E69138"))
        elements.append(text(316, y + 21, label, size=14, weight="bold"))
        elements.append(text(316, y + 40, "(gate, spot)", size=10, fill="#A45D00"))
        elements.append(line(195, 222, 250, y + 26, marker_end="arrow"))

    elements.append(rect(430, 238, 110, 110, "#F8D7D5", "#C00000", rx=8, ry=8))
    elements.append(text(485, 270, "CPU", size=16, weight="bold", fill="#8A1C1C"))
    elements.append(text(485, 294, "HPWL callback", size=12, fill="#8A1C1C"))
    elements.append(multiline_text(485, 315, ["逐对计算", "频繁 host sync"], size=11, fill="#8A1C1C", line_gap=15))

    for y in [216, 286, 356]:
        elements.append(line(382, y, 430, 293, stroke="#C00000", width=1.1, marker_end="arrow"))

    elements.append(text(310, 418, "旧路径把 HPWL 计算放在 CPU 回调里，spot 越多越慢", size=12, fill="#8A1C1C"))

    # 右侧新方案面板
    elements.append(rect(610, 100, 520, 390, "#F3FAF4", "#4A86E8", rx=8, ry=8))
    elements.append(rect(610, 100, 520, 42, "#DDEBFF", "#4A86E8", rx=8, ry=8))
    elements.append(text(870, 126, "新方案：CPU 预处理 + GPU 在线 transform", size=15, weight="bold", fill="#224F9C"))

    elements.append(text(870, 158, "先缓存其他 terminal bbox，再在 GPU 端对每个 spot 进行在线扩展", size=11, fill="#224F9C"))

    elements.append(rect(650, 186, 440, 74, "#E8F0FE", "#4A86E8"))
    elements.append(text(870, 214, "CPU 预处理 (gate, net)", size=15, weight="bold"))
    elements.append(multiline_text(870, 238, ["收集 other terminals", "形成 bbox / min-max cache"], size=11, line_gap=15))

    elements.append(rect(690, 282, 360, 58, "#FCE5CD", "#E69138"))
    elements.append(text(870, 305, "缓存 other terminal bbox", size=14, weight="bold"))
    elements.append(text(870, 325, "once per (gate, net)", size=11, fill="#A45D00"))

    elements.append(rect(650, 364, 440, 96, "#D9E2D7", "#6AA84F"))
    elements.append(text(870, 390, "GPU 在线 transform + bbox merge", size=15, weight="bold"))
    elements.append(text(870, 411, "spot batch", size=11, fill="#4B6B3C"))

    batch_xs = [680, 762, 844]
    for i, x in enumerate(batch_xs):
        elements.append(rect(x, 420, 64, 28, "#F5F9F4", "#8FB58A", stroke_width=1.0, rx=4, ry=4))
        elements.append(text(x + 32, 438, f"spot {i + 1}", size=10, fill="#52734C"))

    elements.append(rect(874, 418, 96, 34, "#FFFFFF", "#6AA84F", stroke_width=1.1, rx=5, ry=5))
    elements.append(text(922, 438, "transformed pin bbox", size=10, fill="#4B6B3C"))

    elements.append(rect(992, 418, 70, 34, "#FFFFFF", "#4A86E8", stroke_width=1.1, rx=5, ry=5))
    elements.append(text(1027, 438, "HPWL", size=11, weight="bold", fill="#224F9C"))

    elements.append(line(870, 260, 870, 282, marker_end="arrow"))
    elements.append(line(870, 340, 870, 364, marker_end="arrow"))
    elements.append(line(744, 434, 874, 435, marker_end="arrow", width=1.2))
    elements.append(line(970, 435, 992, 435, marker_end="arrow", width=1.2))
    elements.append(text(930, 404, "merge", size=10, fill="#4B6B3C"))

    elements.append(text(870, 462, "GPU 端避免每个 (gate, spot) 的 host 回调，只做在线几何变换", size=12, fill="#3F5C41"))
    elements.append(text(870, 480, "前置缓存把 other terminal bbox 复用到所有 spot 上", size=12, fill="#3F5C41"))

    elements.append("</svg>")
    return "\n  ".join(elements)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    svg_path = os.path.join(OUTPUT_DIR, "inline_hpwl_bbox.svg")
    pdf_path = os.path.join(OUTPUT_DIR, "inline_hpwl_bbox.pdf")
    svg = build_svg()
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    cairosvg.svg2pdf(bytestring=svg.encode("utf-8"), write_to=pdf_path)
    print(f"✓ Generated: {svg_path}")
    print(f"✓ Generated: {pdf_path}")


if __name__ == "__main__":
    main()
