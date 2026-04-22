#!/usr/bin/env python3
"""生成 levelize_parallel.svg - Levelize 并行处理示意图"""

import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'chapters', 'ch02_background', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 360" width="100%" height="100%">
  <defs>
    <marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#666"/>
    </marker>
    <marker id="arrow-orange" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#E69138"/>
    </marker>
  </defs>
  
  <rect width="100%" height="100%" fill="white"/>
  
  <!-- 节点 -->
  <!-- Level 3 -->
  <rect x="40" y="170" width="80" height="50" rx="5" fill="#FCE5CD" stroke="#E69138" stroke-width="1.5"/>
  <text x="80" y="200" text-anchor="middle" font-size="13" font-family="sans-serif">u₇</text>
  
  <rect x="40" y="240" width="80" height="50" rx="5" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="80" y="270" text-anchor="middle" font-size="13" font-family="sans-serif">u₈</text>
  
  <!-- Level 2 -->
  <rect x="180" y="100" width="80" height="50" rx="5" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="220" y="130" text-anchor="middle" font-size="13" font-family="sans-serif">u₅</text>
  
  <rect x="180" y="180" width="80" height="50" rx="5" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="220" y="210" text-anchor="middle" font-size="13" font-family="sans-serif">u₆</text>
  
  <rect x="180" y="260" width="80" height="50" rx="5" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="220" y="290" text-anchor="middle" font-size="13" font-family="sans-serif">u₉</text>
  
  <!-- Level 1 -->
  <rect x="330" y="140" width="80" height="50" rx="5" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="370" y="170" text-anchor="middle" font-size="13" font-family="sans-serif">u₃</text>
  
  <rect x="330" y="220" width="80" height="50" rx="5" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="370" y="250" text-anchor="middle" font-size="13" font-family="sans-serif">u₄</text>
  
  <!-- Level 0 -->
  <rect x="480" y="140" width="80" height="50" rx="5" fill="#D9E2D7" stroke="#6AA84F" stroke-width="2"/>
  <text x="520" y="170" text-anchor="middle" font-size="13" font-family="sans-serif">u₁</text>
  
  <rect x="480" y="220" width="80" height="50" rx="5" fill="#D9E2D7" stroke="#6AA84F" stroke-width="2"/>
  <text x="520" y="250" text-anchor="middle" font-size="13" font-family="sans-serif">u₂</text>
  
  <!-- 连接线 -->
  <line x1="120" y1="195" x2="180" y2="125" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="120" y1="195" x2="180" y2="205" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="120" y1="265" x2="180" y2="205" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="120" y1="265" x2="180" y2="285" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  
  <line x1="260" y1="125" x2="330" y2="165" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="260" y1="205" x2="330" y2="165" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="260" y1="205" x2="330" y2="245" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="260" y1="285" x2="330" y2="245" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  
  <line x1="410" y1="165" x2="480" y2="165" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="410" y1="245" x2="480" y2="165" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="410" y1="245" x2="480" y2="245" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  
  <!-- Level 虚线框 -->
  <rect x="30" y="160" width="100" height="140" rx="5" fill="none" stroke="#666" stroke-width="1" stroke-dasharray="4,3"/>
  <text x="80" y="315" text-anchor="middle" font-size="12" font-family="sans-serif">Level 3</text>
  
  <rect x="170" y="90" width="100" height="230" rx="5" fill="none" stroke="#666" stroke-width="1" stroke-dasharray="4,3"/>
  <text x="220" y="335" text-anchor="middle" font-size="12" font-family="sans-serif">Level 2</text>
  
  <rect x="320" y="130" width="100" height="150" rx="5" fill="none" stroke="#666" stroke-width="1" stroke-dasharray="4,3"/>
  <text x="370" y="295" text-anchor="middle" font-size="12" font-family="sans-serif">Level 1</text>
  
  <rect x="470" y="130" width="100" height="150" rx="5" fill="none" stroke="#E69138" stroke-width="1.5" stroke-dasharray="4,3"/>
  <text x="520" y="295" text-anchor="middle" font-size="12" font-family="sans-serif">Level 0</text>
  <text x="520" y="125" text-anchor="middle" font-size="11" font-family="sans-serif" fill="#E69138">同层并行</text>
  
  <!-- 处理顺序 -->
  <line x1="620" y1="80" x2="530" y2="80" stroke="#E69138" stroke-width="2" marker-end="url(#arrow-orange)"/>
  <line x1="530" y1="80" x2="430" y2="80" stroke="#E69138" stroke-width="2" marker-end="url(#arrow-orange)"/>
  <line x1="430" y1="80" x2="330" y2="80" stroke="#E69138" stroke-width="2" marker-end="url(#arrow-orange)"/>
  <line x1="330" y1="80" x2="230" y2="80" stroke="#E69138" stroke-width="2" marker-end="url(#arrow-orange)"/>
  
  <text x="575" y="70" text-anchor="middle" font-size="11" font-family="sans-serif">下游优先处理顺序</text>
  <text x="520" y="100" text-anchor="middle" font-size="10" font-family="sans-serif" fill="#E69138">Level 0</text>
  <text x="430" y="100" text-anchor="middle" font-size="10" font-family="sans-serif" fill="#E69138">Level 1</text>
  <text x="330" y="100" text-anchor="middle" font-size="10" font-family="sans-serif" fill="#E69138">Level 2</text>
  <text x="230" y="100" text-anchor="middle" font-size="10" font-family="sans-serif" fill="#E69138">Level 3</text>
</svg>
'''

output_path = os.path.join(OUTPUT_DIR, 'levelize_parallel.svg')
with open(output_path, 'w') as f:
    f.write(svg_content)

print(f"✓ Generated: {output_path}")
