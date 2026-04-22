#!/usr/bin/env python3
"""生成 greedy_proposal.svg - Greedy Proposal 策略图"""

import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'chapters', 'ch03_method', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 340" width="100%" height="100%">
  <rect width="100%" height="100%" fill="white"/>
  
  <!-- 左侧面板：收益排序 -->
  <rect x="20" y="20" width="280" height="300" rx="5" fill="none" stroke="#666" stroke-width="1.5"/>
  <text x="40" y="50" font-size="14" font-family="sans-serif" font-weight="bold">收益排序</text>
  
  <!-- 收益排序的单元 -->
  <rect x="60" y="80" width="200" height="45" rx="4" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.2"/>
  <text x="160" y="108" text-anchor="middle" font-size="12" font-family="sans-serif" font-family="serif">g₁, Δ=9</text>
  
  <rect x="60" y="140" width="200" height="45" rx="4" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.2"/>
  <text x="160" y="168" text-anchor="middle" font-size="12" font-family="sans-serif" font-family="serif">g₂, Δ=6</text>
  
  <rect x="60" y="200" width="200" height="45" rx="4" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.2"/>
  <text x="160" y="228" text-anchor="middle" font-size="12" font-family="sans-serif" font-family="serif">g₃, Δ=4</text>
  
  <!-- 箭头 -->
  <line x1="160" y1="125" x2="160" y2="140" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="160" y1="185" x2="160" y2="200" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  
  <text x="160" y="275" text-anchor="middle" font-size="11" font-family="sans-serif">按 Δ 降序线性扫描</text>
  
  <defs>
    <marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#666"/>
    </marker>
    <marker id="arrow-orange" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#E69138"/>
    </marker>
  </defs>
  
  <!-- 中间面板：free spot -->
  <rect x="320" y="20" width="280" height="300" rx="5" fill="none" stroke="#666" stroke-width="1.5"/>
  <text x="340" y="50" font-size="14" font-family="sans-serif" font-weight="bold">Free Spot</text>
  
  <!-- 位置 -->
  <rect x="360" y="140" width="50" height="40" rx="3" fill="#D0D0D0" stroke="#999" stroke-width="1.2"/>
  <text x="385" y="165" text-anchor="middle" font-size="11" font-family="sans-serif">s₁</text>
  <text x="385" y="195" text-anchor="middle" font-size="9" font-family="sans-serif" fill="#666">busy</text>
  
  <rect x="420" y="140" width="50" height="40" rx="3" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.2"/>
  <text x="445" y="165" text-anchor="middle" font-size="11" font-family="sans-serif">s₂</text>
  
  <rect x="480" y="140" width="50" height="40" rx="3" fill="#D0D0D0" stroke="#999" stroke-width="1.2"/>
  <text x="505" y="165" text-anchor="middle" font-size="11" font-family="sans-serif">s₃</text>
  <text x="505" y="195" text-anchor="middle" font-size="9" font-family="sans-serif" fill="#666">busy</text>
  
  <rect x="540" y="140" width="50" height="40" rx="3" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.2"/>
  <text x="565" y="165" text-anchor="middle" font-size="11" font-family="sans-serif">s₄</text>
  
  <!-- 分配标注 -->
  <text x="340" y="100" font-size="11" font-family="sans-serif">g₁ → s₄</text>
  <text x="340" y="120" font-size="11" font-family="sans-serif">g₃ → s₂</text>
  
  <line x1="450" y1="115" x2="565" y2="140" stroke="#666" stroke-width="1.2" marker-end="url(#arrow)"/>
  <line x1="430" y1="125" x2="445" y2="140" stroke="#666" stroke-width="1.2" marker-end="url(#arrow)"/>
  
  <text x="460" y="220" text-anchor="middle" font-size="11" font-family="sans-serif">优先选取 free spot</text>
  
  <!-- 右侧面板：2-cycle swap -->
  <rect x="620" y="20" width="280" height="300" rx="5" fill="none" stroke="#666" stroke-width="1.5"/>
  <text x="640" y="50" font-size="14" font-family="sans-serif" font-weight="bold">2-Cycle Swap</text>
  
  <!-- 位置 A 和 B -->
  <rect x="670" y="120" width="80" height="60" rx="4" fill="#FCE5CD" stroke="#E69138" stroke-width="1.2"/>
  <text x="710" y="145" text-anchor="middle" font-size="12" font-family="sans-serif">p_A</text>
  <text x="710" y="165" text-anchor="middle" font-size="12" font-family="sans-serif" font-family="serif">g₂</text>
  
  <rect x="780" y="120" width="80" height="60" rx="4" fill="#FCE5CD" stroke="#E69138" stroke-width="1.2"/>
  <text x="820" y="145" text-anchor="middle" font-size="12" font-family="sans-serif">p_B</text>
  <text x="820" y="165" text-anchor="middle" font-size="12" font-family="sans-serif" font-family="serif">g₄</text>
  
  <!-- Swap 箭头 -->
  <path d="M 750,140 Q 760,120 780,140" fill="none" stroke="#E69138" stroke-width="2" marker-end="url(#arrow-orange)"/>
  <path d="M 780,160 Q 760,180 750,160" fill="none" stroke="#E69138" stroke-width="2" marker-end="url(#arrow-orange)"/>
  
  <text x="710" y="215" text-anchor="middle" font-size="11" font-family="sans-serif">若 Δ₂+Δ₄ &gt; 0</text>
  <text x="710" y="235" text-anchor="middle" font-size="11" font-family="sans-serif">接受 swap</text>
  
  <!-- 底部说明 -->
  <rect x="260" y="310" width="400" height="25" rx="4" fill="#E8F0FE" stroke="#4A86E8" stroke-width="0.8"/>
  <text x="460" y="327" text-anchor="middle" font-size="10" font-family="sans-serif">Greedy proposal 以低控制开销优先吃掉高收益且低冲突的移动</text>
</svg>
'''

output_path = os.path.join(OUTPUT_DIR, 'greedy_proposal.svg')
with open(output_path, 'w') as f:
    f.write(svg_content)

print(f"✓ Generated: {output_path}")
