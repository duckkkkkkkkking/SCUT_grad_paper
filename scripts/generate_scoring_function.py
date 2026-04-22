#!/usr/bin/env python3
"""生成 scoring_function.svg - 评分函数示意图"""

import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'chapters', 'ch03_method', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 400" width="100%" height="100%">
  <rect width="100%" height="100%" fill="white"/>
  
  <defs>
    <marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#666"/>
    </marker>
  </defs>
  
  <!-- 评分公式 -->
  <rect x="50" y="40" width="700" height="70" rx="5" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="400" y="80" text-anchor="middle" font-size="18" font-family="serif">score = HPWL + wₑ·D_elmore + w_d·P_disp</text>
  
  <!-- HPWL 项 -->
  <rect x="80" y="160" width="200" height="120" rx="5" fill="#FCE5CD" stroke="#E69138" stroke-width="1.5"/>
  <text x="180" y="195" text-anchor="middle" font-size="14" font-family="sans-serif" font-weight="bold">HPWL 几何项</text>
  <text x="180" y="220" text-anchor="middle" font-size="12" font-family="sans-serif">约束线长与</text>
  <text x="180" y="240" text-anchor="middle" font-size="12" font-family="sans-serif">bbox 紧凑度</text>
  
  <!-- Elmore 项 -->
  <rect x="300" y="160" width="200" height="120" rx="5" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="400" y="195" text-anchor="middle" font-size="14" font-family="sans-serif" font-weight="bold">Elmore 时序项</text>
  <text x="400" y="220" text-anchor="middle" font-size="12" font-family="sans-serif">近似关键路径</text>
  <text x="400" y="240" text-anchor="middle" font-size="12" font-family="sans-serif">RC 延迟</text>
  
  <!-- 位移惩罚项 -->
  <rect x="520" y="160" width="200" height="120" rx="5" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="620" y="195" text-anchor="middle" font-size="14" font-family="sans-serif" font-weight="bold">位移惩罚项</text>
  <text x="620" y="220" text-anchor="middle" font-size="12" font-family="sans-serif">抑制远距离移动</text>
  <text x="620" y="240" text-anchor="middle" font-size="12" font-family="sans-serif">保持增量稳定</text>
  
  <!-- 箭头指向公式 -->
  <line x1="180" y1="160" x2="230" y2="110" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="400" y1="160" x2="400" y2="110" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="620" y1="160" x2="570" y2="110" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  
  <!-- 底部：top-k 过滤 -->
  <rect x="250" y="330" width="300" height="60" rx="5" fill="white" stroke="#666" stroke-width="1.5"/>
  <text x="400" y="355" text-anchor="middle" font-size="14" font-family="sans-serif">低分更优</text>
  <text x="400" y="375" text-anchor="middle" font-size="12" font-family="sans-serif">用于 top-k 过滤与 proposal 排序</text>
  
  <!-- 箭头从公式到 top-k -->
  <line x1="750" y1="75" x2="750" y2="360" stroke="#666" stroke-width="1.5"/>
  <line x1="750" y1="360" x2="550" y2="360" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
</svg>
'''

output_path = os.path.join(OUTPUT_DIR, 'scoring_function.svg')
with open(output_path, 'w') as f:
    f.write(svg_content)

print(f"✓ Generated: {output_path}")
