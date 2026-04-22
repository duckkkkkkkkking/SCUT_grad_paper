#!/usr/bin/env python3
"""生成 placement_context.svg - 布局优化在物理设计流程中的位置"""

import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'chapters', 'ch01_introduction', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 180" width="100%" height="100%">
  <defs>
    <marker id="arrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
      <path d="M0,0 L0,6 L9,3 z" fill="#666"/>
    </marker>
  </defs>
  
  <!-- 背景 -->
  <rect width="100%" height="100%" fill="white"/>
  
  <!-- 流程框 -->
  <!-- 逻辑综合 -->
  <rect x="20" y="60" width="120" height="60" rx="4" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="80" y="85" text-anchor="middle" font-size="13" font-family="sans-serif">逻辑综合</text>
  <text x="80" y="103" text-anchor="middle" font-size="13" font-family="sans-serif">与时序约束</text>
  
  <!-- 全局放置 -->
  <rect x="160" y="60" width="120" height="60" rx="4" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="220" y="85" text-anchor="middle" font-size="13" font-family="sans-serif">全局放置</text>
  <text x="220" y="103" text-anchor="middle" font-size="13" font-family="sans-serif">与初始优化</text>
  
  <!-- 详细布局 -->
  <rect x="300" y="60" width="120" height="60" rx="4" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="360" y="85" text-anchor="middle" font-size="13" font-family="sans-serif">详细布局</text>
  <text x="360" y="103" text-anchor="middle" font-size="13" font-family="sans-serif">与合法化</text>
  
  <!-- 本文研究对象 (高亮) -->
  <rect x="440" y="60" width="140" height="60" rx="4" fill="#FCE5CD" stroke="#E69138" stroke-width="2"/>
  <text x="510" y="85" text-anchor="middle" font-size="13" font-family="sans-serif">本文研究对象</text>
  <text x="510" y="103" text-anchor="middle" font-size="13" font-family="sans-serif">详细布局后增量优化</text>
  
  <!-- 布线 -->
  <rect x="600" y="60" width="120" height="60" rx="4" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="660" y="85" text-anchor="middle" font-size="13" font-family="sans-serif">布线</text>
  <text x="660" y="103" text-anchor="middle" font-size="13" font-family="sans-serif">与寄生提取</text>
  
  <!-- 签核分析 -->
  <rect x="740" y="60" width="120" height="60" rx="4" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="800" y="85" text-anchor="middle" font-size="13" font-family="sans-serif">签核分析</text>
  <text x="800" y="103" text-anchor="middle" font-size="13" font-family="sans-serif">与收敛验证</text>
  
  <!-- 箭头 -->
  <line x1="140" y1="90" x2="160" y2="90" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="280" y1="90" x2="300" y2="90" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="420" y1="90" x2="440" y2="90" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="580" y1="90" x2="600" y2="90" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="720" y1="90" x2="740" y2="90" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  
  <!-- 虚线框标注本文范围 -->
  <rect x="430" y="50" width="160" height="80" rx="4" fill="none" stroke="#E69138" stroke-width="1" stroke-dasharray="5,3"/>
  <text x="510" y="150" text-anchor="middle" font-size="12" font-family="sans-serif" fill="#666">包含单元重定位、后置 sizing 与候选点评分热点加速</text>
</svg>
'''

output_path = os.path.join(OUTPUT_DIR, 'placement_context.svg')
with open(output_path, 'w') as f:
    f.write(svg_content)

print(f"✓ Generated: {output_path}")
