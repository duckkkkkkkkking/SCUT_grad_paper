#!/usr/bin/env python3
"""生成 overall_flow.svg - 整体流程图（修复版）"""

import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'chapters', 'ch03_method', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 780" width="100%" height="100%">
  <defs>
    <marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#666"/>
    </marker>
  </defs>
  
  <rect width="100%" height="100%" fill="white"/>
  
  <!-- 初始化建模 -->
  <rect x="100" y="30" width="400" height="60" rx="5" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="300" y="55" text-anchor="middle" font-size="13" font-family="sans-serif">初始化建模</text>
  <text x="300" y="75" text-anchor="middle" font-size="13" font-family="sans-serif">LEF/DEF/SPEF/Slack</text>
  
  <!-- Level 逆序调度 -->
  <rect x="100" y="120" width="400" height="60" rx="5" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1.5"/>
  <text x="300" y="145" text-anchor="middle" font-size="13" font-family="sans-serif">按 level 逆序调度</text>
  <text x="300" y="165" text-anchor="middle" font-size="13" font-family="sans-serif">筛选关键重定位单元</text>
  
  <!-- 局部窗口约束 -->
  <rect x="100" y="210" width="400" height="60" rx="5" fill="#FCE5CD" stroke="#E69138" stroke-width="1.5"/>
  <text x="300" y="235" text-anchor="middle" font-size="13" font-family="sans-serif">局部窗口约束</text>
  <text x="300" y="255" text-anchor="middle" font-size="13" font-family="sans-serif">收集 whitespace 候选</text>
  
  <!-- 统一评分 -->
  <rect x="100" y="300" width="400" height="60" rx="5" fill="#FCE5CD" stroke="#E69138" stroke-width="1.5"/>
  <text x="300" y="325" text-anchor="middle" font-size="13" font-family="sans-serif">统一评分与 top-k 过滤</text>
  
  <!-- 构造 net proposal -->
  <rect x="100" y="390" width="400" height="60" rx="5" fill="#FCE5CD" stroke="#E69138" stroke-width="1.5"/>
  <text x="300" y="415" text-anchor="middle" font-size="13" font-family="sans-serif">构造 net proposal</text>
  <text x="300" y="435" text-anchor="middle" font-size="13" font-family="sans-serif">联合赋值并提交 move</text>
  
  <!-- 决策菱形 -->
  <polygon points="300,480 400,520 300,560 200,520" fill="white" stroke="#666" stroke-width="1.5"/>
  <text x="300" y="515" text-anchor="middle" font-size="11" font-family="sans-serif">仍有正收益</text>
  <text x="300" y="532" text-anchor="middle" font-size="11" font-family="sans-serif">且未收敛?</text>
  
  <!-- 箭头：主流程 -->
  <line x1="300" y1="90" x2="300" y2="120" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="300" y1="180" x2="300" y2="210" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="300" y1="270" x2="300" y2="300" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="300" y1="360" x2="300" y2="390" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="300" y1="450" x2="300" y2="480" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  
  <!-- 决策：否 -> sizing -->
  <line x1="300" y1="560" x2="300" y2="600" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="315" y="585" font-size="11" font-family="sans-serif">否</text>
  
  <!-- 后置 sizing -->
  <rect x="100" y="600" width="400" height="60" rx="5" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="300" y="625" text-anchor="middle" font-size="13" font-family="sans-serif">后置 sizing sweep</text>
  <text x="300" y="645" text-anchor="middle" font-size="13" font-family="sans-serif">同 family upsizing</text>
  
  <!-- 输出结果 -->
  <rect x="100" y="690" width="400" height="60" rx="5" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="300" y="715" text-anchor="middle" font-size="13" font-family="sans-serif">更新布局状态</text>
  <text x="300" y="735" text-anchor="middle" font-size="13" font-family="sans-serif">输出结果</text>
  
  <line x1="300" y1="660" x2="300" y2="690" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  
  <!-- GPU 加速 -->
  <rect x="520" y="300" width="260" height="60" rx="5" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.5"/>
  <text x="650" y="325" text-anchor="middle" font-size="13" font-family="sans-serif">GPU 加速</text>
  <text x="650" y="345" text-anchor="middle" font-size="13" font-family="sans-serif">候选点评分</text>
  
  <line x1="520" y1="330" x2="500" y2="330" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  
  <!-- 决策：是 -> 循环回去 -->
  <line x1="400" y1="520" x2="550" y2="520" stroke="#666" stroke-width="1.5"/>
  <line x1="550" y1="520" x2="550" y2="150" stroke="#666" stroke-width="1.5"/>
  <line x1="550" y1="150" x2="500" y2="150" stroke="#666" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="560" y="510" font-size="11" font-family="sans-serif">是</text>
  
  <!-- 虚线框标注核心循环 -->
  <rect x="80" y="110" width="440" height="470" rx="8" fill="none" stroke="#666" stroke-width="1" stroke-dasharray="5,3"/>
</svg>
'''

output_path = os.path.join(OUTPUT_DIR, 'overall_flow.svg')
with open(output_path, 'w') as f:
    f.write(svg_content)

print(f"✓ Generated: {output_path}")
