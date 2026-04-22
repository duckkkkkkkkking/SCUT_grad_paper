#!/usr/bin/env python3
"""生成 lef_def_modeling.svg - LEF/DEF 建模示意图（修复版）"""

import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'chapters', 'ch02_background', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 360" width="100%" height="100%">
  <defs>
    <marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#666"/>
    </marker>
    <marker id="arrow-blue" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#3C78B5"/>
    </marker>
  </defs>
  
  <rect width="100%" height="100%" fill="white"/>
  
  <!-- ========== 左侧：LEF 宏抽象 ========== -->
  <text x="40" y="30" font-size="15" font-family="sans-serif" font-weight="bold">LEF 宏抽象</text>
  <rect x="20" y="40" width="400" height="280" rx="5" fill="none" stroke="#666" stroke-width="1.5"/>
  
  <!-- LEF 宏 -->
  <rect x="60" y="80" width="220" height="150" rx="3" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  
  <!-- 宏尺寸标注 -->
  <text x="170" y="75" text-anchor="middle" font-size="11" font-family="sans-serif">宏尺寸 (w,h)</text>
  
  <!-- Pin 几何 -->
  <rect x="200" y="120" width="55" height="45" rx="2" fill="#FCE5CD" stroke="#E69138" stroke-width="1.2"/>
  <circle cx="227" cy="142" r="3" fill="#C00000"/>
  
  <!-- Pin 标注 -->
  <text x="265" y="147" font-size="11" font-family="sans-serif">Pin 几何</text>
  <text x="210" y="112" font-size="10" font-family="sans-serif" fill="#3C78B5">c_pin^LEF</text>
  <text x="210" y="102" font-size="10" font-family="sans-serif" fill="#3C78B5">(x_p, y_p)</text>
  
  <!-- 左下角原点标注 -->
  <text x="55" y="235" text-anchor="end" font-size="11" font-family="sans-serif">O_loc</text>
  
  <!-- 局部坐标系 -->
  <line x1="60" y1="230" x2="100" y2="230" stroke="#3C78B5" stroke-width="1.2" marker-end="url(#arrow-blue)"/>
  <line x1="60" y1="230" x2="60" y2="190" stroke="#3C78B5" stroke-width="1.2" marker-end="url(#arrow-blue)"/>
  <text x="105" y="235" font-size="10" font-family="sans-serif" fill="#3C78B5">x_loc</text>
  <text x="50" y="185" font-size="10" font-family="sans-serif" fill="#3C78B5">y_loc</text>
  
  <!-- 宽度标注 -->
  <line x1="60" y1="245" x2="280" y2="245" stroke="#666" stroke-width="0.8"/>
  <line x1="60" y1="242" x2="60" y2="248" stroke="#666" stroke-width="0.8"/>
  <line x1="280" y1="242" x2="280" y2="248" stroke="#666" stroke-width="0.8"/>
  <text x="170" y="262" text-anchor="middle" font-size="11" font-family="sans-serif">w</text>
  
  <!-- 高度标注 -->
  <line x1="295" y1="80" x2="295" y2="230" stroke="#666" stroke-width="0.8"/>
  <line x1="292" y1="80" x2="298" y2="80" stroke="#666" stroke-width="0.8"/>
  <line x1="292" y1="230" x2="298" y2="230" stroke="#666" stroke-width="0.8"/>
  <text x="310" y="160" text-anchor="middle" font-size="11" font-family="sans-serif">h</text>
  
  <!-- ========== 右侧：DEF 实例放置 ========== -->
  <text x="480" y="30" font-size="15" font-family="sans-serif" font-weight="bold">DEF 实例放置</text>
  <rect x="460" y="40" width="420" height="280" rx="5" fill="none" stroke="#666" stroke-width="1.5"/>
  
  <!-- DEF 网格 -->
  <g stroke="#D0D0D0" stroke-width="0.5" stroke-dasharray="3,3">
    <!-- 垂直线 -->
    <line x1="500" y1="80" x2="500" y2="300"/>
    <line x1="540" y1="80" x2="540" y2="300"/>
    <line x1="580" y1="80" x2="580" y2="300"/>
    <line x1="620" y1="80" x2="620" y2="300"/>
    <line x1="660" y1="80" x2="660" y2="300"/>
    <line x1="700" y1="80" x2="700" y2="300"/>
    <line x1="740" y1="80" x2="740" y2="300"/>
    <line x1="780" y1="80" x2="780" y2="300"/>
    <line x1="820" y1="80" x2="820" y2="300"/>
    <line x1="860" y1="80" x2="860" y2="300"/>
    
    <!-- 水平线 -->
    <line x1="500" y1="100" x2="860" y2="100"/>
    <line x1="500" y1="140" x2="860" y2="140"/>
    <line x1="500" y1="180" x2="860" y2="180"/>
    <line x1="500" y1="220" x2="860" y2="220"/>
    <line x1="500" y1="260" x2="860" y2="260"/>
    <line x1="500" y1="300" x2="860" y2="300"/>
  </g>
  
  <!-- 坐标轴 -->
  <line x1="500" y1="300" x2="550" y2="300" stroke="#666" stroke-width="1.2" marker-end="url(#arrow)"/>
  <line x1="500" y1="300" x2="500" y2="250" stroke="#666" stroke-width="1.2" marker-end="url(#arrow)"/>
  <text x="555" y="305" font-size="11" font-family="sans-serif">x</text>
  <text x="490" y="245" font-size="11" font-family="sans-serif">y</text>
  
  <!-- 实例位置标记 -->
  <circle cx="640" cy="260" r="3" fill="#333"/>
  <text x="630" y="278" text-anchor="end" font-size="10" font-family="sans-serif">(xᵢ, yᵢ)</text>
  
  <!-- 旋转后的宏（以实例位置为原点，旋转90度） -->
  <!-- 旋转后：宽=100, 高=160 -->
  <g transform="translate(640, 260) rotate(-90)">
    <!-- 宏体 -->
    <rect x="0" y="-100" width="120" height="100" rx="3" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
    <!-- Pin -->
    <rect x="80" y="-70" width="30" height="25" rx="2" fill="#FCE5CD" stroke="#E69138" stroke-width="1.2"/>
    <circle cx="95" cy="-58" r="3" fill="#C00000"/>
    
    <!-- 旋转后局部坐标系 -->
    <line x1="10" y1="-10" x2="40" y2="-10" stroke="#3C78B5" stroke-width="1" marker-end="url(#arrow-blue)"/>
    <line x1="10" y1="-10" x2="10" y2="-40" stroke="#3C78B5" stroke-width="1" marker-end="url(#arrow-blue)"/>
    <text x="45" y="-5" font-size="9" font-family="sans-serif" fill="#3C78B5">x'</text>
    <text x="0" y="-45" font-size="9" font-family="sans-serif" fill="#3C78B5">y'</text>
  </g>
  
  <!-- 旋转后 Pin 的全局坐标标注 -->
  <text x="700" y="165" font-size="10" font-family="sans-serif" fill="#3C78B5">c_pin^DEF</text>
  <text x="700" y="180" font-size="10" font-family="sans-serif" fill="#3C78B5">(x'_p, y'_p)</text>
  
  <!-- 方向标注 -->
  <text x="780" y="100" font-size="11" font-family="sans-serif" fill="#3C78B5">方向 orient=R90</text>
  <text x="780" y="120" font-size="11" font-family="sans-serif">实例 uᵢ</text>
  
  <!-- 转换箭头（从 LEF 到 DEF） -->
  <path d="M 300,150 Q 380,110 640,160" fill="none" stroke="#3C78B5" stroke-width="1.5" marker-end="url(#arrow-blue)"/>
  <rect x="390" y="100" width="100" height="25" rx="3" fill="white" stroke="#666" stroke-width="0.8"/>
  <text x="440" y="118" text-anchor="middle" font-size="10" font-family="sans-serif" fill="#3C78B5">平移 + 旋转</text>
  
  <!-- 底部公式 -->
  <rect x="540" y="330" width="260" height="25" rx="3" fill="white" stroke="#666" stroke-width="0.8"/>
  <text x="670" y="347" text-anchor="middle" font-size="11" font-family="serif">c_pin^DEF = T(xᵢ,yᵢ,orient)(c_pin^LEF)</text>
</svg>
'''

output_path = os.path.join(OUTPUT_DIR, 'lef_def_modeling.svg')
with open(output_path, 'w') as f:
    f.write(svg_content)

print(f"✓ Generated: {output_path}")
