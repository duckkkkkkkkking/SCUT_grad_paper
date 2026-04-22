#!/usr/bin/env python3
"""生成 mcmf_proposal.svg - MCMF 最小费用最大流图"""

import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'chapters', 'ch03_method', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 750 240" width="100%" height="100%">
  <rect width="100%" height="100%" fill="white"/>
  
  <defs>
    <marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#999"/>
    </marker>
    <marker id="arrow-orange" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#E69138"/>
    </marker>
  </defs>
  
  <!-- Source -->
  <rect x="20" y="80" width="80" height="60" rx="5" fill="#FCE5CD" stroke="#E69138" stroke-width="1.5"/>
  <text x="60" y="115" text-anchor="middle" font-size="12" font-family="sans-serif">source</text>
  
  <!-- Gate 节点 -->
  <circle cx="200" cy="50" r="12" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="200" y="55" text-anchor="middle" font-size="11" font-family="sans-serif">g₁</text>
  
  <circle cx="200" cy="110" r="12" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="200" y="115" text-anchor="middle" font-size="11" font-family="sans-serif">g₂</text>
  
  <circle cx="200" cy="170" r="12" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="200" y="175" text-anchor="middle" font-size="11" font-family="sans-serif">g₃</text>
  
  <!-- Spot 节点 -->
  <circle cx="450" cy="50" r="12" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="450" y="55" text-anchor="middle" font-size="11" font-family="sans-serif">s₁</text>
  
  <circle cx="450" cy="110" r="12" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="450" y="115" text-anchor="middle" font-size="11" font-family="sans-serif">s₂</text>
  
  <circle cx="450" cy="170" r="12" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="450" y="175" text-anchor="middle" font-size="11" font-family="sans-serif">s₃</text>
  
  <!-- Sink -->
  <rect x="620" y="80" width="80" height="60" rx="5" fill="#EAD1DC" stroke="#A64D79" stroke-width="1.5"/>
  <text x="660" y="115" text-anchor="middle" font-size="12" font-family="sans-serif">sink</text>
  
  <!-- Source 到 Gate 的边 -->
  <line x1="100" y1="110" x2="188" y2="50" stroke="#999" stroke-width="1.2"/>
  <line x1="100" y1="110" x2="188" y2="110" stroke="#999" stroke-width="1.2"/>
  <line x1="100" y1="110" x2="188" y2="170" stroke="#999" stroke-width="1.2"/>
  
  <!-- Spot 到 Sink 的边 -->
  <line x1="462" y1="50" x2="620" y2="110" stroke="#999" stroke-width="1.2"/>
  <line x1="462" y1="110" x2="620" y2="110" stroke="#999" stroke-width="1.2"/>
  <line x1="462" y1="170" x2="620" y2="110" stroke="#999" stroke-width="1.2"/>
  
  <!-- Gate 到 Spot 的边和费用 -->
  <line x1="212" y1="50" x2="438" y2="50" stroke="#999" stroke-width="1.2"/>
  <rect x="305" y="38" width="40" height="16" fill="white"/>
  <text x="325" y="50" text-anchor="middle" font-size="10" font-family="sans-serif">2.4</text>
  
  <line x1="212" y1="50" x2="438" y2="110" stroke="#999" stroke-width="1.2"/>
  <rect x="305" y="70" width="40" height="16" fill="white"/>
  <text x="325" y="82" text-anchor="middle" font-size="10" font-family="sans-serif">1.1</text>
  
  <line x1="212" y1="110" x2="438" y2="50" stroke="#999" stroke-width="1.2"/>
  <rect x="240" y="65" width="40" height="16" fill="white"/>
  <text x="260" y="77" text-anchor="middle" font-size="10" font-family="sans-serif">0.8</text>
  
  <line x1="212" y1="110" x2="438" y2="170" stroke="#999" stroke-width="1.2"/>
  <rect x="305" y="130" width="40" height="16" fill="white"/>
  <text x="325" y="142" text-anchor="middle" font-size="10" font-family="sans-serif">1.6</text>
  
  <line x1="212" y1="170" x2="438" y2="110" stroke="#999" stroke-width="1.2"/>
  <rect x="240" y="135" width="40" height="16" fill="white"/>
  <text x="260" y="147" text-anchor="middle" font-size="10" font-family="sans-serif">1.4</text>
  
  <line x1="212" y1="170" x2="438" y2="170" stroke="#999" stroke-width="1.2"/>
  <rect x="305" y="170" width="40" height="16" fill="white"/>
  <text x="325" y="182" text-anchor="middle" font-size="10" font-family="sans-serif">0.9</text>
  
  <!-- 流路径高亮 -->
  <line x1="100" y1="110" x2="188" y2="50" stroke="#E69138" stroke-width="2.5" marker-end="url(#arrow-orange)"/>
  <line x1="212" y1="50" x2="438" y2="110" stroke="#E69138" stroke-width="2.5" marker-end="url(#arrow-orange)"/>
  <line x1="462" y1="110" x2="620" y2="110" stroke="#E69138" stroke-width="2.5" marker-end="url(#arrow-orange)"/>
  
  <line x1="100" y1="110" x2="188" y2="110" stroke="#E69138" stroke-width="2.5" marker-end="url(#arrow-orange)"/>
  <line x1="212" y1="110" x2="438" y2="50" stroke="#E69138" stroke-width="2.5" marker-end="url(#arrow-orange)"/>
  <line x1="462" y1="50" x2="620" y2="110" stroke="#E69138" stroke-width="2.5" marker-end="url(#arrow-orange)"/>
  
  <line x1="100" y1="110" x2="188" y2="170" stroke="#E69138" stroke-width="2.5" marker-end="url(#arrow-orange)"/>
  <line x1="212" y1="170" x2="438" y2="170" stroke="#E69138" stroke-width="2.5" marker-end="url(#arrow-orange)"/>
  <line x1="462" y1="170" x2="620" y2="110" stroke="#E69138" stroke-width="2.5" marker-end="url(#arrow-orange)"/>
  
  <!-- 底部说明 -->
  <rect x="150" y="210" width="450" height="25" rx="4" fill="#E8F0FE" stroke="#4A86E8" stroke-width="0.8"/>
  <text x="375" y="227" text-anchor="middle" font-size="10" font-family="sans-serif">Source / Gate / Spot / Sink 构成 gate-spot 二部图</text>
</svg>
'''

output_path = os.path.join(OUTPUT_DIR, 'mcmf_proposal.svg')
with open(output_path, 'w') as f:
    f.write(svg_content)

print(f"✓ Generated: {output_path}")
