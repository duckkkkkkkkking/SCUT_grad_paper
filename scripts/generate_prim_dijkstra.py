#!/usr/bin/env python3
"""生成 prim_dijkstra.svg - Prim-Dijkstra 算法对比图"""

import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'chapters', 'ch02_background', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 320" width="100%" height="100%">
  <rect width="100%" height="100%" fill="white"/>
  
  <text x="200" y="30" text-anchor="middle" font-size="15" font-family="sans-serif" font-weight="bold">Prim-Dijkstra / Steinerize 权衡</text>
  
  <!-- 左侧面板：α 较大 -->
  <rect x="20" y="50" width="360" height="250" rx="5" fill="none" stroke="#666" stroke-width="1.5"/>
  <text x="40" y="75" font-size="13" font-family="sans-serif" fill="#3C78B5">α 较大: 偏 Dijkstra</text>
  
  <!-- 网格 -->
  <g stroke="#D0D0D0" stroke-width="0.5" stroke-dasharray="3,3">
    <line x1="40" y1="100" x2="40" y2="280"/>
    <line x1="100" y1="100" x2="100" y2="280"/>
    <line x1="160" y1="100" x2="160" y2="280"/>
    <line x1="220" y1="100" x2="220" y2="280"/>
    <line x1="280" y1="100" x2="280" y2="280"/>
    <line x1="340" y1="100" x2="340" y2="280"/>
    
    <line x1="40" y1="100" x2="340" y2="100"/>
    <line x1="40" y1="140" x2="340" y2="140"/>
    <line x1="40" y1="180" x2="340" y2="180"/>
    <line x1="40" y1="220" x2="340" y2="220"/>
    <line x1="40" y1="260" x2="340" y2="260"/>
  </g>
  
  <!-- 节点 -->
  <circle cx="70" cy="240" r="8" fill="#FCE5CD" stroke="#E69138" stroke-width="1.5"/>
  <text x="70" y="268" text-anchor="middle" font-size="11" font-family="sans-serif">driver</text>
  
  <circle cx="160" cy="230" r="6" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="160" y="250" text-anchor="middle" font-size="10" font-family="sans-serif">pin 1</text>
  
  <circle cx="150" cy="130" r="6" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="130" y="125" text-anchor="middle" font-size="10" font-family="sans-serif">pin 2</text>
  
  <circle cx="280" cy="120" r="6" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="280" y="115" text-anchor="middle" font-size="10" font-family="sans-serif">pin 3</text>
  
  <circle cx="270" cy="180" r="6" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="290" y="185" text-anchor="start" font-size="10" font-family="sans-serif">pin 4</text>
  
  <!-- 树边 -->
  <line x1="78" y1="240" x2="154" y2="230" stroke="#3C78B5" stroke-width="2"/>
  <line x1="70" y1="232" x2="120" y2="170" stroke="#3C78B5" stroke-width="2"/>
  <line x1="120" y1="170" x2="150" y2="130" stroke="#3C78B5" stroke-width="2"/>
  <line x1="120" y1="170" x2="270" y2="180" stroke="#3C78B5" stroke-width="2"/>
  <line x1="270" y1="180" x2="280" y2="120" stroke="#3C78B5" stroke-width="2"/>
  
  <!-- 说明 -->
  <rect x="40" y="290" width="340" height="25" rx="4" fill="#FCE5CD" stroke="#E69138" stroke-width="0.8"/>
  <text x="210" y="307" text-anchor="middle" font-size="11" font-family="sans-serif">源到各 pin 路径更短，共享段相对较少</text>
  
  <!-- 右侧面板：α 较小 + Steinerize -->
  <rect x="420" y="50" width="380" height="250" rx="5" fill="none" stroke="#666" stroke-width="1.5"/>
  <text x="440" y="75" font-size="13" font-family="sans-serif" fill="#C00000">α 较小 + Steinerize</text>
  
  <!-- 网格 -->
  <g stroke="#D0D0D0" stroke-width="0.5" stroke-dasharray="3,3">
    <line x1="440" y1="100" x2="440" y2="280"/>
    <line x1="500" y1="100" x2="500" y2="280"/>
    <line x1="560" y1="100" x2="560" y2="280"/>
    <line x1="620" y1="100" x2="620" y2="280"/>
    <line x1="680" y1="100" x2="680" y2="280"/>
    <line x1="740" y1="100" x2="740" y2="280"/>
    
    <line x1="440" y1="100" x2="740" y2="100"/>
    <line x1="440" y1="140" x2="740" y2="140"/>
    <line x1="440" y1="180" x2="740" y2="180"/>
    <line x1="440" y1="220" x2="740" y2="220"/>
    <line x1="440" y1="260" x2="740" y2="260"/>
  </g>
  
  <!-- 节点 -->
  <circle cx="470" cy="240" r="8" fill="#FCE5CD" stroke="#E69138" stroke-width="1.5"/>
  <text x="470" y="268" text-anchor="middle" font-size="11" font-family="sans-serif">driver</text>
  
  <circle cx="560" cy="230" r="6" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="560" y="250" text-anchor="middle" font-size="10" font-family="sans-serif">pin 1</text>
  
  <circle cx="550" cy="130" r="6" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="530" y="125" text-anchor="middle" font-size="10" font-family="sans-serif">pin 2</text>
  
  <circle cx="680" cy="120" r="6" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="680" y="115" text-anchor="middle" font-size="10" font-family="sans-serif">pin 3</text>
  
  <circle cx="670" cy="180" r="6" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="690" y="185" text-anchor="start" font-size="10" font-family="sans-serif">pin 4</text>
  
  <!-- Steiner 点 -->
  <circle cx="510" cy="180" r="5" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="510" y="170" text-anchor="middle" font-size="9" font-family="sans-serif">Steiner</text>
  
  <circle cx="600" cy="180" r="5" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  
  <!-- 树边（共享干线） -->
  <line x1="470" y1="232" x2="510" y2="180" stroke="#C00000" stroke-width="2"/>
  <line x1="510" y1="180" x2="550" y2="130" stroke="#C00000" stroke-width="2"/>
  <line x1="510" y1="180" x2="600" y2="180" stroke="#C00000" stroke-width="2"/>
  <line x1="600" y1="180" x2="670" y2="180" stroke="#C00000" stroke-width="2"/>
  <line x1="600" y1="180" x2="680" y2="120" stroke="#C00000" stroke-width="2"/>
  <line x1="510" y1="180" x2="510" y2="240" stroke="#C00000" stroke-width="1.5"/>
  <line x1="510" y1="240" x2="560" y2="230" stroke="#C00000" stroke-width="1.5"/>
  
  <!-- 说明 -->
  <rect x="440" y="290" width="340" height="25" rx="4" fill="#FCE5CD" stroke="#E69138" stroke-width="0.8"/>
  <text x="610" y="307" text-anchor="middle" font-size="11" font-family="sans-serif">共享干线更多，总线长更低</text>
  
  <!-- 中间转换箭头 -->
  <line x1="380" y1="175" x2="420" y2="175" stroke="#E69138" stroke-width="2" marker-end="url(#arrow-orange)"/>
  <defs>
    <marker id="arrow-orange" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#E69138"/>
    </marker>
  </defs>
  <text x="400" y="165" text-anchor="middle" font-size="10" font-family="sans-serif" fill="#E69138">折中</text>
</svg>
'''

output_path = os.path.join(OUTPUT_DIR, 'prim_dijkstra.svg')
with open(output_path, 'w') as f:
    f.write(svg_content)

print(f"✓ Generated: {output_path}")
