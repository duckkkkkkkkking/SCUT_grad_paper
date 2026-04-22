#!/usr/bin/env python3
"""生成 elmore_rc_tree.svg - Elmore RC 树示意图"""

import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'chapters', 'ch02_background', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 320" width="100%" height="100%">
  <defs>
    <marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#E69138"/>
    </marker>
  </defs>
  
  <rect width="100%" height="100%" fill="white"/>
  
  <!-- Driver -->
  <rect x="20" y="130" width="100" height="60" rx="5" fill="#FCE5CD" stroke="#E69138" stroke-width="1.5"/>
  <text x="70" y="165" text-anchor="middle" font-size="13" font-family="sans-serif">driver</text>
  
  <!-- 节点 -->
  <circle cx="180" cy="160" r="6" fill="white" stroke="#666" stroke-width="1.5"/>
  <circle cx="300" cy="160" r="6" fill="white" stroke="#666" stroke-width="1.5"/>
  <circle cx="420" cy="90" r="6" fill="white" stroke="#666" stroke-width="1.5"/>
  <circle cx="420" cy="160" r="6" fill="white" stroke="#666" stroke-width="1.5"/>
  <circle cx="420" cy="230" r="6" fill="white" stroke="#666" stroke-width="1.5"/>
  
  <!-- Sink -->
  <rect x="500" y="70" width="90" height="50" rx="5" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="545" y="100" text-anchor="middle" font-size="12" font-family="sans-serif">sink 1</text>
  
  <rect x="500" y="140" width="90" height="50" rx="5" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="545" y="170" text-anchor="middle" font-size="12" font-family="sans-serif">sink 2</text>
  
  <rect x="500" y="210" width="90" height="50" rx="5" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="545" y="240" text-anchor="middle" font-size="12" font-family="sans-serif">sink 3</text>
  
  <!-- 连线 -->
  <line x1="120" y1="160" x2="174" y2="160" stroke="#666" stroke-width="1.5"/>
  <line x1="186" y1="160" x2="294" y2="160" stroke="#666" stroke-width="1.5"/>
  <line x1="306" y1="160" x2="414" y2="90" stroke="#666" stroke-width="1.5"/>
  <line x1="306" y1="160" x2="414" y2="160" stroke="#666" stroke-width="1.5"/>
  <line x1="306" y1="160" x2="414" y2="230" stroke="#666" stroke-width="1.5"/>
  <line x1="426" y1="90" x2="500" y2="95" stroke="#666" stroke-width="1.5"/>
  <line x1="426" y1="160" x2="500" y2="165" stroke="#666" stroke-width="1.5"/>
  <line x1="426" y1="230" x2="500" y2="235" stroke="#666" stroke-width="1.5"/>
  
  <!-- 电阻标注 -->
  <text x="150" y="150" text-anchor="middle" font-size="11" font-family="serif">R₀</text>
  <text x="240" y="150" text-anchor="middle" font-size="11" font-family="serif">R₁</text>
  <text x="350" y="115" text-anchor="middle" font-size="11" font-family="serif">R₂</text>
  <text x="365" y="170" text-anchor="middle" font-size="11" font-family="serif">R₃</text>
  <text x="355" y="210" text-anchor="middle" font-size="11" font-family="serif">R₄</text>
  <text x="465" y="85" text-anchor="middle" font-size="11" font-family="serif">R₅</text>
  <text x="465" y="175" text-anchor="middle" font-size="11" font-family="serif">R₆</text>
  <text x="465" y="245" text-anchor="middle" font-size="11" font-family="serif">R₇</text>
  
  <!-- 电容标注 -->
  <line x1="180" y1="166" x2="180" y2="185" stroke="#666" stroke-width="1.2"/>
  <line x1="168" y1="185" x2="192" y2="185" stroke="#666" stroke-width="1.2"/>
  <line x1="168" y1="192" x2="192" y2="192" stroke="#666" stroke-width="1.2"/>
  <text x="200" y="195" font-size="11" font-family="serif">C₁</text>
  
  <line x1="300" y1="166" x2="300" y2="185" stroke="#666" stroke-width="1.2"/>
  <line x1="288" y1="185" x2="312" y2="185" stroke="#666" stroke-width="1.2"/>
  <line x1="288" y1="192" x2="312" y2="192" stroke="#666" stroke-width="1.2"/>
  <text x="320" y="195" font-size="11" font-family="serif">C₂</text>
  
  <text x="545" y="130" text-anchor="middle" font-size="11" font-family="serif">C_s1</text>
  <text x="545" y="200" text-anchor="middle" font-size="11" font-family="serif">C_s2</text>
  <text x="545" y="270" text-anchor="middle" font-size="11" font-family="serif">C_s3</text>
  
  <!-- 延迟路径高亮 -->
  <path d="M 120,160 L 180,160 L 300,160 L 420,90 L 500,95" fill="none" stroke="#E69138" stroke-width="2.5" marker-end="url(#arrow)" opacity="0.8"/>
  <path d="M 300,160 L 420,160 L 500,165" fill="none" stroke="#E69138" stroke-width="2" opacity="0.4"/>
  <path d="M 300,160 L 420,230 L 500,235" fill="none" stroke="#E69138" stroke-width="2" opacity="0.4"/>
  
  <!-- 说明框 -->
  <rect x="140" y="30" width="200" height="50" rx="4" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1"/>
  <text x="240" y="50" text-anchor="middle" font-size="11" font-family="sans-serif">先累积边的下游电容</text>
  <text x="240" y="68" text-anchor="middle" font-size="11" font-family="sans-serif" font-family="serif">C↓(e)</text>
  
  <rect x="180" y="270" width="240" height="40" rx="4" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1"/>
  <text x="300" y="288" text-anchor="middle" font-size="11" font-family="sans-serif">t(sₖ) = Σ Rₑ·C↓(e)</text>
  <text x="300" y="303" text-anchor="middle" font-size="10" font-family="sans-serif">沿 driver 到 sink 路径传播延迟</text>
</svg>
'''

output_path = os.path.join(OUTPUT_DIR, 'elmore_rc_tree.svg')
with open(output_path, 'w') as f:
    f.write(svg_content)

print(f"✓ Generated: {output_path}")
