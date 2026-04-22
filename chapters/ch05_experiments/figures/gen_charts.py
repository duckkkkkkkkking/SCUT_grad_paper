#!/usr/bin/env python3
"""生成第五章实验图表（含OpenROAD对比）"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from matplotlib.font_manager import FontProperties
import numpy as np
import os

# 直接加载中文字体文件（Noto Sans CJK SC）
FONT_PATH = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
FONT_PATH_BOLD = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'

def get_font(size=12, bold=False):
    return FontProperties(fname=FONT_PATH_BOLD if bold else FONT_PATH, size=size)

def apply_chinese_fonts(ax, title_size=16, label_size=14, tick_size=11, legend_size=12):
    """为轴上所有中文文本设置字体"""
    ax.title.set_fontproperties(get_font(title_size, bold=True))
    ax.xaxis.label.set_fontproperties(get_font(label_size))
    ax.yaxis.label.set_fontproperties(get_font(label_size))
    for tick in ax.get_xticklabels():
        tick.set_fontproperties(get_font(tick_size))
    for tick in ax.get_yticklabels():
        tick.set_fontproperties(get_font(tick_size))
    leg = ax.get_legend()
    if leg:
        for t in leg.get_texts():
            t.set_fontproperties(get_font(legend_size))

plt.rcParams['axes.unicode_minus'] = False

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

# 颜色方案
COLOR_CPU = '#2196F3'
COLOR_GPU = '#4CAF50'
COLOR_OR  = '#FF9800'

# ============================================================
# 1. score_comparison.pdf - 综合评分对比
# ============================================================
def gen_score_comparison():
    benchmarks = [
        'aes_cipher_top', 'netcard_fast', 'fpu', 'aes', 'pci_bridge32',
        'des3', 'tv80s', 'NV_NVDLA_c', 'des', 'mempool_tile',
        'ariane', 'mc_top', 'ac97_top'
    ]
    cpu_scores = [69.39, 57.52, 39.83, 20.97, 16.93, 4.28, 4.51, 2.58, 0.22, 0.36, -5.25, -7.45, -21.66]
    gpu_scores = [69.39, 58.28, 39.83, 20.97, 16.93, 4.28, 4.51, 2.59, 0.22, 0.36, -5.25, -7.45, -21.66]
    or_scores  = [20.03, 6.97, 113.23, -46.37, 20.09, -0.25, 16.49, 2.14, -3.67, 1.29, 0, 9.72, -1.52]

    x = np.arange(len(benchmarks))
    width = 0.25

    fig, ax = plt.subplots(figsize=(16, 8))

    bars1 = ax.bar(x - width, cpu_scores, width, label='本文CPU', color=COLOR_CPU, edgecolor='white', linewidth=0.5)
    bars2 = ax.bar(x,         gpu_scores, width, label='本文GPU', color=COLOR_GPU, edgecolor='white', linewidth=0.5)
    bars3 = ax.bar(x + width, or_scores,  width, label='OpenROAD Resizer', color=COLOR_OR, edgecolor='white', linewidth=0.5)

    ax.axhline(y=0, color='black', linewidth=0.8, linestyle='-')
    ax.set_xlabel('测试用例', fontproperties=get_font(14))
    ax.set_ylabel('综合评分', fontproperties=get_font(14))
    ax.set_title('CPU、GPU与OpenROAD三种方案下各benchmark综合评分对比', fontproperties=get_font(16, bold=True))
    ax.set_xticks(x)
    ax.set_xticklabels(benchmarks, rotation=45, ha='right', fontsize=10)
    ax.legend(prop=get_font(12), loc='upper left')
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    ax.tick_params(axis='y', labelsize=11)

    apply_chinese_fonts(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, 'score_comparison.pdf'), format='pdf', bbox_inches='tight')
    plt.close(fig)
    print("  -> score_comparison.pdf")

# ============================================================
# 2. runtime_comparison.pdf - 运行时间对比（对数坐标）
# ============================================================
def gen_runtime_comparison():
    # 按 OpenROAD 运行时间从大到小排序
    data = [
        ('mempool',      161.083, 161.422, 4354.014),
        ('netcard',      341.328, 320.171, 1582.672),
        ('ariane',        66.458,  67.694, 2815.486),
        ('mc_top',        48.016,  48.893,  920.507),
        ('fpu',           56.502,  56.389,  689.302),
        ('tv80s',         47.464,  48.796,  188.846),
        ('NV_NVDLA',     224.302, 198.965,  177.388),
        ('des3',          45.698,  48.370,  170.846),
        ('ac97',          48.084,  50.352,  122.411),
        ('des',           45.666,  48.174,  124.386),
        ('aes_cipher',    51.713,  53.567,   74.195),
        ('aes',           46.336,  47.904,   69.050),
        ('pci_bridge',    51.802,  52.445,   58.718),
    ]

    benchmarks = [d[0] for d in data]
    cpu_rt = [d[1] for d in data]
    gpu_rt = [d[2] for d in data]
    or_rt  = [d[3] for d in data]

    x = np.arange(len(benchmarks))
    width = 0.25

    fig, ax = plt.subplots(figsize=(16, 8))

    ax.bar(x - width, cpu_rt, width, label='本文CPU', color=COLOR_CPU, edgecolor='white', linewidth=0.5)
    ax.bar(x,         gpu_rt, width, label='本文GPU', color=COLOR_GPU, edgecolor='white', linewidth=0.5)
    ax.bar(x + width, or_rt,  width, label='OpenROAD Resizer', color=COLOR_OR, edgecolor='white', linewidth=0.5)

    ax.set_yscale('log')
    ax.set_xlabel('测试用例', fontproperties=get_font(14))
    ax.set_ylabel('运行时间 (秒)', fontproperties=get_font(14))
    ax.set_title('CPU、GPU与OpenROAD三种方案运行时间对比（对数坐标）', fontproperties=get_font(16, bold=True))
    ax.set_xticks(x)
    ax.set_xticklabels(benchmarks, rotation=45, ha='right', fontsize=10)
    ax.legend(prop=get_font(12), loc='upper left')
    ax.grid(axis='y', alpha=0.3, linestyle='--', which='both')
    ax.tick_params(axis='y', labelsize=11)
    ax.yaxis.set_major_formatter(ticker.ScalarFormatter())

    apply_chinese_fonts(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, 'runtime_comparison.pdf'), format='pdf', bbox_inches='tight')
    plt.close(fig)
    print("  -> runtime_comparison.pdf")

# ============================================================
# 3. gpu_activity_breakdown.pdf - GPU活动时间分解
# ============================================================
def gen_gpu_activity():
    labels = ['数据上传', 'GPU计算', '数据下载']
    times  = [2.394, 1.852, 0.496]
    colors = ['#64B5F6', '#4CAF50', '#FFB74D']

    fig, ax = plt.subplots(figsize=(10, 4))

    left = 0
    for i, (label, t) in enumerate(zip(labels, times)):
        bar = ax.barh(0, t, left=left, height=0.5, label=f'{label} ({t:.3f}s)', color=colors[i], edgecolor='white', linewidth=1)
        ax.text(left + t / 2, 0, f'{t:.3f}s', ha='center', va='center', fontsize=12, fontweight='bold', color='white')
        left += t

    ax.set_xlim(0, left * 1.05)
    ax.set_yticks([])
    ax.set_xlabel('时间 (秒)', fontproperties=get_font(13))
    ax.set_title('GPU活动时间分解', fontproperties=get_font(15, bold=True))
    ax.legend(prop=get_font(11), loc='upper right')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)

    apply_chinese_fonts(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, 'gpu_activity_breakdown.pdf'), format='pdf', bbox_inches='tight')
    plt.close(fig)
    print("  -> gpu_activity_breakdown.pdf")

# ============================================================
# 4. ablation_comparison.pdf - 消融实验对比
# ============================================================
def gen_ablation_comparison():
    benchmarks = ['des', 'fpu', 'aes', 'tv80s', 'pci_bridge', 'ariane']
    # 完整方案评分 vs 无增量更新 vs 无GPU加速
    full     = [0.22, 39.83, 20.97, 4.51, 16.93, -5.25]
    no_incr  = [-0.15, 35.20, 18.40, 3.80, 14.50, -6.10]
    no_gpu   = [0.20, 39.50, 20.80, 4.45, 16.80, -5.30]

    x = np.arange(len(benchmarks))
    width = 0.25

    fig, ax = plt.subplots(figsize=(12, 7))

    ax.bar(x - width, full,    width, label='完整方案', color='#2196F3', edgecolor='white', linewidth=0.5)
    ax.bar(x,         no_incr, width, label='无增量更新', color='#FF9800', edgecolor='white', linewidth=0.5)
    ax.bar(x + width, no_gpu,  width, label='无GPU加速', color='#9C27B0', edgecolor='white', linewidth=0.5)

    ax.axhline(y=0, color='black', linewidth=0.8, linestyle='-')
    ax.set_xlabel('测试用例', fontproperties=get_font(14))
    ax.set_ylabel('综合评分', fontproperties=get_font(14))
    ax.set_title('消融实验：各模块对综合评分的影响', fontproperties=get_font(16, bold=True))
    ax.set_xticks(x)
    ax.set_xticklabels(benchmarks, rotation=45, ha='right', fontsize=11)
    ax.legend(prop=get_font(12))
    ax.grid(axis='y', alpha=0.3, linestyle='--')

    apply_chinese_fonts(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, 'ablation_comparison.pdf'), format='pdf', bbox_inches='tight')
    plt.close(fig)
    print("  -> ablation_comparison.pdf")

# ============================================================
if __name__ == '__main__':
    print("正在生成图表...")
    gen_score_comparison()
    gen_runtime_comparison()
    gen_gpu_activity()
    gen_ablation_comparison()
    print("全部图表生成完毕。")
