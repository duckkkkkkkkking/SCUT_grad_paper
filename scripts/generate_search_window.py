#!/usr/bin/env python3
"""生成 search_window.svg - 搜索窗口示意图（修复版）"""

import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'chapters', 'ch03_method', 'figures')
os.makedirs(OUTPUT_DIR, exist_ok=True)

svg_content = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 460" width="100%" height="100%">
  <defs>
    <marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#666"/>
    </marker>
    <marker id="arrow-red" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#C00000"/>
    </marker>
    <marker id="arrow-blue" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
      <path d="M0,0 L0,6 L7,3 z" fill="#4A86E8"/>
    </marker>
  </defs>
  
  <rect width="100%" height="100%" fill="white"/>
  
  <!-- 网格 (site rows) - 6行 x 8列 -->
  <g fill="#F5F5F5" stroke="#CCC" stroke-width="0.5">
    <!-- Row 0 (最底部) -->
    <rect x="80" y="340" width="60" height="50"/>
    <rect x="140" y="340" width="60" height="50"/>
    <rect x="200" y="340" width="60" height="50"/>
    <rect x="260" y="340" width="60" height="50"/>
    <rect x="320" y="340" width="60" height="50"/>
    <rect x="380" y="340" width="60" height="50"/>
    <rect x="440" y="340" width="60" height="50"/>
    <rect x="500" y="340" width="60" height="50"/>
    
    <!-- Row 1 -->
    <rect x="80" y="290" width="60" height="50"/>
    <rect x="140" y="290" width="60" height="50"/>
    <rect x="200" y="290" width="60" height="50"/>
    <rect x="260" y="290" width="60" height="50"/>
    <rect x="320" y="290" width="60" height="50"/>
    <rect x="380" y="290" width="60" height="50"/>
    <rect x="440" y="290" width="60" height="50"/>
    <rect x="500" y="290" width="60" height="50"/>
    
    <!-- Row 2 -->
    <rect x="80" y="240" width="60" height="50"/>
    <rect x="140" y="240" width="60" height="50"/>
    <rect x="200" y="240" width="60" height="50"/>
    <rect x="260" y="240" width="60" height="50"/>
    <rect x="320" y="240" width="60" height="50"/>
    <rect x="380" y="240" width="60" height="50"/>
    <rect x="440" y="240" width="60" height="50"/>
    <rect x="500" y="240" width="60" height="50"/>
    
    <!-- Row 3 -->
    <rect x="80" y="190" width="60" height="50"/>
    <rect x="140" y="190" width="60" height="50"/>
    <rect x="200" y="190" width="60" height="50"/>
    <rect x="260" y="190" width="60" height="50"/>
    <rect x="320" y="190" width="60" height="50"/>
    <rect x="380" y="190" width="60" height="50"/>
    <rect x="440" y="190" width="60" height="50"/>
    <rect x="500" y="190" width="60" height="50"/>
    
    <!-- Row 4 -->
    <rect x="80" y="140" width="60" height="50"/>
    <rect x="140" y="140" width="60" height="50"/>
    <rect x="200" y="140" width="60" height="50"/>
    <rect x="260" y="140" width="60" height="50"/>
    <rect x="320" y="140" width="60" height="50"/>
    <rect x="380" y="140" width="60" height="50"/>
    <rect x="440" y="140" width="60" height="50"/>
    <rect x="500" y="140" width="60" height="50"/>
    
    <!-- Row 5 (最顶部) -->
    <rect x="80" y="90" width="60" height="50"/>
    <rect x="140" y="90" width="60" height="50"/>
    <rect x="200" y="90" width="60" height="50"/>
    <rect x="260" y="90" width="60" height="50"/>
    <rect x="320" y="90" width="60" height="50"/>
    <rect x="380" y="90" width="60" height="50"/>
    <rect x="440" y="90" width="60" height="50"/>
    <rect x="500" y="90" width="60" height="50"/>
  </g>
  
  <!-- 局部搜索窗口 (红色虚线矩形) -->
  <!-- 覆盖中间区域 -->
  <rect x="110" y="110" width="360" height="210" fill="none" stroke="#C00000" stroke-width="2" stroke-dasharray="6,4"/>
  
  <!-- 最大位移约束 (蓝色虚线圆) -->
  <circle cx="320" cy="215" r="90" fill="none" stroke="#4A86E8" stroke-width="1.5" stroke-dasharray="4,3"/>
  
  <!-- 当前 gate (橙色) -->
  <rect x="290" y="190" width="60" height="50" rx="4" fill="#FCE5CD" stroke="#E69138" stroke-width="1.5"/>
  <text x="320" y="220" text-anchor="middle" font-size="11" font-family="sans-serif">当前 gate</text>
  
  <!-- 合法 whitespace 候选 (绿色) -->
  <rect x="230" y="140" width="60" height="40" rx="3" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.2"/>
  <rect x="290" y="270" width="60" height="40" rx="3" fill="#D9E2D7" stroke="#6AA84F" stroke-width="1.2"/>
  
  <!-- 窗口内但位移过大 (灰色) -->
  <rect x="440" y="270" width="60" height="40" rx="3" fill="#D0D0D0" stroke="#999" stroke-width="1.2"/>
  
  <!-- 窗口外 (蓝色虚线) -->
  <rect x="110" y="140" width="60" height="40" rx="3" fill="#E8F0FE" stroke="#4A86E8" stroke-width="1" stroke-dasharray="3,2"/>
  
  <!-- ========== 标注 ========== -->
  <!-- 局部搜索窗口标注 -->
  <line x1="470" y1="130" x2="580" y2="130" stroke="#C00000" stroke-width="1.5" marker-end="url(#arrow-red)"/>
  <rect x="585" y="118" width="130" height="25" rx="3" fill="white" stroke="#666" stroke-width="0.8"/>
  <text x="650" y="135" text-anchor="middle" font-size="11" font-family="sans-serif">局部搜索窗口</text>
  
  <!-- 最大位移约束标注 -->
  <line x1="400" y1="155" x2="580" y2="155" stroke="#4A86E8" stroke-width="1.5" marker-end="url(#arrow-blue)"/>
  <rect x="585" y="143" width="130" height="25" rx="3" fill="white" stroke="#666" stroke-width="0.8"/>
  <text x="650" y="160" text-anchor="middle" font-size="11" font-family="sans-serif">最大位移约束</text>
  
  <!-- 窗口内但位移过大标注 -->
  <line x1="470" y1="290" x2="580" y2="290" stroke="#666" stroke-width="1.2" marker-end="url(#arrow)"/>
  <rect x="585" y="275" width="130" height="30" rx="3" fill="white" stroke="#666" stroke-width="0.8"/>
  <text x="650" y="289" text-anchor="middle" font-size="10" font-family="sans-serif">窗口内但位移过大</text>
  
  <!-- 窗口外标注 -->
  <line x1="110" y1="160" x2="70" y2="160" stroke="#666" stroke-width="1.2" marker-end="url(#arrow)"/>
  <rect x="20" y="145" width="90" height="30" rx="3" fill="white" stroke="#666" stroke-width="0.8"/>
  <text x="65" y="159" text-anchor="middle" font-size="10" font-family="sans-serif">窗口外</text>
  <text x="65" y="172" text-anchor="middle" font-size="10" font-family="sans-serif">不参与评分</text>
  
  <!-- ========== 图例 ========== -->
  <rect x="80" y="410" width="220" height="22" rx="2" fill="#D9E2D7" stroke="#6AA84F" stroke-width="0.8"/>
  <text x="90" y="425" font-size="11" font-family="sans-serif">绿色: 合法 whitespace 候选</text>
  
  <rect x="320" y="410" width="220" height="22" rx="2" fill="#FCE5CD" stroke="#E69138" stroke-width="0.8"/>
  <text x="330" y="425" font-size="11" font-family="sans-serif">橙色: 当前点始终保留</text>
</svg>
'''

output_path = os.path.join(OUTPUT_DIR, 'search_window.svg')
with open(output_path, 'w') as f:
    f.write(svg_content)

print(f"✓ Generated: {output_path}")
