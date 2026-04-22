#!/usr/bin/env python3
"""生成 technical_route.svg - 技术路线图"""

import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'chapters', 'ch01_introduction', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 320" width="100%" height="100%">
  <defs>
    <marker id="arrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
      <path d="M0,0 L0,6 L9,3 z" fill="#666"/>
    </marker>
    <marker id="arrow-orange" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
      <path d="M0,0 L0,6 L9,3 z" fill="#E69138"/>
    </marker>
  </defs>
  
  <rect width="100%" height="100%" fill="white"/>
  
  <!-- 第一行：主要流程 -->
  <!-- 统一建模 -->
  <rect x="30" y="40" width="140" height="55" rx="4" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="100" y="62" text-anchor="middle" font-size="13" font-family="sans-serif">统一建模</text>
  <text x="100" y="80" text-anchor="middle" font-size="13" font-family="sans-serif">LEF/DEF/SPEF/Slack</text>
  
  <!-- Levelize -->
  <rect x="200" y="40" width="140" height="55" rx="4" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="270" y="62" text-anchor="middle" font-size="13" font-family="sans-serif">Levelize</text>
  <text x="270" y="80" text-anchor="middle" font-size="13" font-family="sans-serif">与关键单元筛选</text>
  
  <!-- Relocate -->
  <rect x="370" y="40" width="140" height="55" rx="4" fill="#FCE5CD" stroke="#E69138" stroke-width="1.5"/>
  <text x="440" y="62" text-anchor="middle" font-size="13" font-family="sans-serif">Relocate</text>
  <text x="440" y="80" text-anchor="middle" font-size="13" font-family="sans-serif">候选搜索与评分</text>
  
  <!-- Sizing -->
  <rect x="540" y="40" width="140" height="55" rx="4" fill="#FCE5CD" stroke="#E69138" stroke-width="1.5"/>
  <text x="610" y="62" text-anchor="middle" font-size="13" font-family="sans-serif">后置 Sizing</text>
  <text x="610" y="80" text-anchor="middle" font-size="13" font-family="sans-serif">门尺寸优化</text>
  
  <!-- 箭头：水平 -->
  <line x1="170" y1="67" x2="200" y2="67" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="340" y1="67" x2="370" y2="67" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="510" y1="67" x2="540" y2="67" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  
  <!-- 第二行：评价和加速 -->
  <!-- GPU加速 -->
  <rect x="370" y="140" width="140" height="55" rx="4" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="440" y="162" text-anchor="middle" font-size="13" font-family="sans-serif">GPU 加速</text>
  <text x="440" y="180" text-anchor="middle" font-size="13" font-family="sans-serif">候选点评分热点</text>
  
  <!-- ICCAD评价 -->
  <rect x="180" y="230" width="140" height="55" rx="4" fill="#EAD1DC" stroke="#A64D79" stroke-width="1.5"/>
  <text x="250" y="252" text-anchor="middle" font-size="13" font-family="sans-serif">ICCAD</text>
  <text x="250" y="270" text-anchor="middle" font-size="13" font-family="sans-serif">placement 评价</text>
  
  <!-- MLCAD评价 -->
  <rect x="540" y="230" width="140" height="55" rx="4" fill="#EAD1DC" stroke="#A64D79" stroke-width="1.5"/>
  <text x="610" y="252" text-anchor="middle" font-size="13" font-family="sans-serif">MLCAD</text>
  <text x="610" y="270" text-anchor="middle" font-size="13" font-family="sans-serif">route 后 resize 评价</text>
  
  <!-- 箭头：Relocate到GPU -->
  <line x1="440" y1="95" x2="440" y2="140" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  
  <!-- 箭头：GPU到ICCAD和MLCAD -->
  <line x1="370" y1="167" x2="320" y2="167" stroke="#666" stroke-width="1.5"/>
  <line x1="320" y1="167" x2="250" y2="230" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  
  <line x1="510" y1="167" x2="560" y2="167" stroke="#666" stroke-width="1.5"/>
  <line x1="560" y1="167" x2="610" y2="230" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
</svg>
'''

output_path = os.path.join(OUTPUT_DIR, 'technical_route.svg')
with open(output_path, 'w') as f:
    f.write(svg_content)

print(f"✓ Generated: {output_path}")
