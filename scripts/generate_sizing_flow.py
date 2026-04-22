#!/usr/bin/env python3
"""生成 sizing_flow.svg - 后置 sizing 流程图（修复版）"""

import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'chapters', 'ch03_method', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 570" width="100%" height="100%">
  <rect width="100%" height="100%" fill="white"/>
  
  <defs>
    <marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#666"/>
    </marker>
  </defs>
  
  <!-- Relocation 完成 -->
  <rect x="60" y="30" width="400" height="60" rx="5" fill="#FCE5CD" stroke="#E69138" stroke-width="1.5"/>
  <text x="260" y="55" text-anchor="middle" font-size="13" font-family="sans-serif">Relocation 完成</text>
  <text x="260" y="75" text-anchor="middle" font-size="13" font-family="sans-serif">固定实例位置与空白分布</text>
  
  <!-- 收集负 slack -->
  <rect x="60" y="120" width="400" height="60" rx="5" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="260" y="145" text-anchor="middle" font-size="13" font-family="sans-serif">收集负 slack / 高关键性 gate</text>
  <text x="260" y="165" text-anchor="middle" font-size="13" font-family="sans-serif">形成 sizing pass 队列</text>
  
  <!-- 枚举候选 -->
  <rect x="60" y="210" width="400" height="60" rx="5" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="260" y="235" text-anchor="middle" font-size="13" font-family="sans-serif">枚举等功能尺寸候选</text>
  <text x="260" y="255" text-anchor="middle" font-size="13" font-family="sans-serif">upsize / downsize / keep</text>
  
  <!-- 快速评估 -->
  <rect x="60" y="300" width="400" height="60" rx="5" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="260" y="325" text-anchor="middle" font-size="13" font-family="sans-serif">快速评估</text>
  <text x="260" y="345" text-anchor="middle" font-size="13" font-family="sans-serif">延迟改善、负载变化与额外功耗</text>
  
  <!-- 接受替换 -->
  <rect x="60" y="390" width="400" height="60" rx="5" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="260" y="415" text-anchor="middle" font-size="13" font-family="sans-serif">接受净收益为正的尺寸替换</text>
  <text x="260" y="435" text-anchor="middle" font-size="13" font-family="sans-serif">更新时序参考</text>
  
  <!-- 结束条件 -->
  <rect x="60" y="480" width="400" height="60" rx="5" fill="#EAD1DC" stroke="#A64D79" stroke-width="1.5"/>
  <text x="260" y="505" text-anchor="middle" font-size="13" font-family="sans-serif">无进一步改善或达到预算</text>
  <text x="260" y="525" text-anchor="middle" font-size="13" font-family="sans-serif">结束 post-sizing</text>
  
  <!-- 箭头 -->
  <line x1="260" y1="90" x2="260" y2="120" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="260" y1="180" x2="260" y2="210" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="260" y1="270" x2="260" y2="300" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="260" y1="360" x2="260" y2="390" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="260" y1="450" x2="260" y2="480" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  
  <!-- 右侧说明 -->
  <rect x="480" y="210" width="200" height="60" rx="5" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1"/>
  <text x="490" y="235" font-size="11" font-family="sans-serif">与 relocation 不同，</text>
  <text x="490" y="250" font-size="11" font-family="sans-serif">sizing 只更换 cell master，</text>
  <text x="490" y="265" font-size="11" font-family="sans-serif">不再改变 gate 坐标</text>
  
  <line x1="480" y1="240" x2="460" y2="240" stroke="#666" stroke-width="1.2" marker-end="url(#arrow)"/>
</svg>
'''

output_path = os.path.join(OUTPUT_DIR, 'sizing_flow.svg')
with open(output_path, 'w') as f:
    f.write(svg_content)

print(f"✓ Generated: {output_path}")
