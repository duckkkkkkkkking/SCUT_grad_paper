#!/usr/bin/env python3
"""生成 bbox_hpwl.svg - Bounding Box 和 HPWL 示意图"""

import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'chapters', 'ch02_background', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 420" width="100%" height="100%">
  <defs>
    <marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#666"/>
    </marker>
    <marker id="arrow-blue" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#3C78B5"/>
    </marker>
  </defs>
  
  <rect width="100%" height="100%" fill="white"/>
  
  <!-- 坐标轴 -->
  <line x1="80" y1="340" x2="480" y2="340" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="80" y1="340" x2="80" y2="40" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="490" y="345" font-size="14" font-family="sans-serif" font-style="italic">x</text>
  <text x="70" y="35" font-size="14" font-family="sans-serif" font-style="italic">y</text>
  
  <!-- 网格 -->
  <g stroke="#D0D0D0" stroke-width="0.5" stroke-dasharray="3,3">
    <line x1="140" y1="80" x2="140" y2="340"/>
    <line x1="200" y1="80" x2="200" y2="340"/>
    <line x1="260" y1="80" x2="260" y2="340"/>
    <line x1="320" y1="80" x2="320" y2="340"/>
    <line x1="380" y1="80" x2="380" y2="340"/>
    <line x1="440" y1="80" x2="440" y2="340"/>
    
    <line x1="80" y1="280" x2="480" y2="280"/>
    <line x1="80" y1="220" x2="480" y2="220"/>
    <line x1="80" y1="160" x2="480" y2="160"/>
    <line x1="80" y1="100" x2="480" y2="100"/>
  </g>
  
  <!-- Bounding Box -->
  <rect x="120" y="100" width="280" height="180" fill="none" stroke="#C00000" stroke-width="2.5" stroke-dasharray="6,4"/>
  
  <!-- 端点 -->
  <!-- driver -->
  <circle cx="140" cy="280" r="8" fill="#FCE5CD" stroke="#E69138" stroke-width="2"/>
  <text x="140" y="305" text-anchor="middle" font-size="12" font-family="sans-serif">driver</text>
  
  <!-- p1 -->
  <circle cx="200" cy="120" r="6" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="200" y="145" text-anchor="middle" font-size="12" font-family="sans-serif">端点 p₁</text>
  
  <!-- p2 -->
  <circle cx="340" cy="100" r="6" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="340" y="95" text-anchor="middle" font-size="12" font-family="sans-serif">端点 p₂</text>
  
  <!-- p3 -->
  <circle cx="400" cy="200" r="6" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="420" y="205" text-anchor="start" font-size="12" font-family="sans-serif">端点 p₃</text>
  
  <!-- p4 -->
  <circle cx="260" cy="290" r="6" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="260" y="315" text-anchor="middle" font-size="12" font-family="sans-serif">端点 p₄</text>
  
  <!-- p5 -->
  <circle cx="120" cy="220" r="6" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="100" y="225" text-anchor="end" font-size="12" font-family="sans-serif">端点 p₅</text>
  
  <!-- 标注 min/max -->
  <text x="110" y="195" text-anchor="end" font-size="11" font-family="sans-serif" fill="#666">minₓ</text>
  <text x="410" y="195" text-anchor="start" font-size="11" font-family="sans-serif" fill="#666">maxₓ</text>
  <text x="260" y="95" text-anchor="middle" font-size="11" font-family="sans-serif" fill="#666">maxᵧ</text>
  <text x="260" y="300" text-anchor="middle" font-size="11" font-family="sans-serif" fill="#666">minᵧ</text>
  
  <!-- 宽度标注 -->
  <line x1="120" y1="70" x2="400" y2="70" stroke="#3C78B5" stroke-width="1.5" marker-start="url(#arrow-blue)" marker-end="url(#arrow-blue)"/>
  <rect x="220" y="60" width="80" height="20" fill="white"/>
  <text x="260" y="75" text-anchor="middle" font-size="12" font-family="sans-serif" fill="#3C78B5">maxₓ-minₓ</text>
  
  <line x1="420" y1="100" x2="420" y2="280" stroke="#3C78B5" stroke-width="1.5" marker-start="url(#arrow-blue)" marker-end="url(#arrow-blue)"/>
  <rect x="425" y="170" width="60" height="20" fill="white"/>
  <text x="455" y="185" text-anchor="middle" font-size="11" font-family="sans-serif" fill="#3C78B5">maxᵧ-minᵧ</text>
  
  <!-- 底部公式 -->
  <rect x="120" y="360" width="280" height="45" rx="4" fill="#FCE5CD" stroke="#E69138" stroke-width="1"/>
  <text x="260" y="378" text-anchor="middle" font-size="12" font-family="sans-serif">Bounding box 覆盖同一网络全部端点</text>
  <text x="260" y="396" text-anchor="middle" font-size="12" font-family="sans-serif" font-family="serif">HPWL = (maxₓ-minₓ) + (maxᵧ-minᵧ)</text>
</svg>
'''

output_path = os.path.join(OUTPUT_DIR, 'bbox_hpwl.svg')
with open(output_path, 'w') as f:
    f.write(svg_content)

print(f"✓ Generated: {output_path}")
