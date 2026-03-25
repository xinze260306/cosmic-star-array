#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
周天星斗大阵 - 可视化图表生成
Figure 3: 稀疏激活示意
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch
import numpy as np

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial Unicode MS', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# ===== 左图：稀疏激活概念 =====
np.random.seed(42)

# 绘制860亿节点（抽象表示为点阵）
total_nodes = 1000  # 抽象表示
active_ratio = 0.01
active_nodes = int(total_nodes * active_ratio)

# 生成节点位置
x = np.random.rand(total_nodes)
y = np.random.rand(total_nodes)

# 静默节点（灰色）
ax1.scatter(x[active_nodes:], y[active_nodes:], c='#CCCCCC', s=1, alpha=0.3, label='Silent Nodes (99.99%)')

# 活跃节点（金色）
ax1.scatter(x[:active_nodes], y[:active_nodes], c='#FFD700', s=20, alpha=0.9, label='Active Nodes (0.01%)', edgecolors='#B8860B', linewidth=0.5)

ax1.set_xlim(0, 1)
ax1.set_ylim(0, 1)
ax1.set_aspect('equal')
ax1.axis('off')
ax1.set_title('Sparse Activation: 0.01% Active', fontsize=14, fontweight='bold', pad=20)

# 添加文字说明
textstr = 'Total: 86 Billion Nodes\nActive: 8.6 Million Nodes\nSilent: 85.9914 Billion Nodes'
props = dict(boxstyle='round', facecolor='wheat', alpha=0.8)
ax1.text(0.02, 0.98, textstr, transform=ax1.transAxes, fontsize=10,
         verticalalignment='top', bbox=props)

ax1.legend(loc='lower right', fontsize=9)

# ===== 右图：成本对比 =====
categories = ['Traditional\nDense Model', 'CSA\nSparse Activation']
costs = [10000, 1]  # 相对成本（对数尺度）
colors = ['#FF6B6B', '#4ECDC4']

bars = ax2.bar(categories, costs, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)

# 添加数值标签
for bar, cost in zip(bars, costs):
    height = bar.get_height()
    if cost == 10000:
        label = '~$10 Billion'
    else:
        label = '~$100K\n(10,000× cheaper)'
    ax2.text(bar.get_x() + bar.get_width()/2., height,
             label, ha='center', va='bottom', fontsize=11, fontweight='bold')

ax2.set_ylabel('Relative Cost (Log Scale)', fontsize=12)
ax2.set_yscale('log')
ax2.set_ylim(0.5, 50000)
ax2.set_title('Cost Reduction: 10,000×', fontsize=14, fontweight='bold', pad=20)
ax2.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('/root/.openclaw/workspace/reading/guoying/figure3_sparse_activation.pdf', bbox_inches='tight', dpi=300)
plt.savefig('/root/.openclaw/workspace/reading/guoying/figure3_sparse_activation.png', bbox_inches='tight', dpi=300)
print("Figure 3: Sparse Activation - Saved!")
plt.close()

# ===== Figure 4: 分布式共识流程 =====
fig, ax = plt.subplots(figsize=(12, 8))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')

# 标题
ax.text(5, 9.5, 'Distributed Consensus Protocol', fontsize=16, fontweight='bold', ha='center')

# Level 1: Local Consensus
level1_y = 7.5
ax.text(5, level1_y + 0.8, 'Level 1: Local Consensus (Neighbor Majority)', fontsize=12, fontweight='bold', ha='center')

# 绘制节点
node_positions_l1 = [(2, level1_y), (4, level1_y), (5, level1_y), (6, level1_y), (8, level1_y)]
for i, (x, y) in enumerate(node_positions_l1):
    circle = Circle((x, y), 0.3, color='#3498DB', alpha=0.7, ec='black', linewidth=2)
    ax.add_patch(circle)
    ax.text(x, y, f'S{i+1}', ha='center', va='center', fontsize=9, color='white', fontweight='bold')

# 连接线
for i in range(len(node_positions_l1) - 1):
    ax.plot([node_positions_l1[i][0], node_positions_l1[i+1][0]], 
            [node_positions_l1[i][1], node_positions_l1[i+1][1]], 
            'b-', alpha=0.5, linewidth=2)

# Level 2: Intermediate Consensus
level2_y = 4.5
ax.text(5, level2_y + 0.8, 'Level 2: Intermediate Consensus (PBFT)', fontsize=12, fontweight='bold', ha='center')

node_positions_l2 = [(3, level2_y), (5, level2_y), (7, level2_y)]
for i, (x, y) in enumerate(node_positions_l2):
    circle = Circle((x, y), 0.35, color='#E74C3C', alpha=0.7, ec='black', linewidth=2)
    ax.add_patch(circle)
    ax.text(x, y, f'R{i+1}', ha='center', va='center', fontsize=9, color='white', fontweight='bold')

# 连接线
for i in range(len(node_positions_l2) - 1):
    ax.plot([node_positions_l2[i][0], node_positions_l2[i+1][0]], 
            [node_positions_l2[i][1], node_positions_l2[i+1][1]], 
            'r-', alpha=0.5, linewidth=2)

# Level 3: Global Consensus
level3_y = 1.5
ax.text(5, level3_y + 0.8, 'Level 3: Global Consensus (Final Agreement)', fontsize=12, fontweight='bold', ha='center')

circle = Circle((5, level3_y), 0.4, color='#2ECC71', alpha=0.7, ec='black', linewidth=2)
ax.add_patch(circle)
ax.text(5, level3_y, 'G', ha='center', va='center', fontsize=11, color='white', fontweight='bold')

# 层间箭头
arrow1 = FancyArrowPatch((5, level1_y - 0.5), (5, level2_y + 0.5),
                        arrowstyle='->', mutation_scale=20, linewidth=2, color='gray')
ax.add_patch(arrow1)
ax.text(5.5, (level1_y + level2_y)/2, 'Aggregate', fontsize=9, style='italic')

arrow2 = FancyArrowPatch((5, level2_y - 0.5), (5, level3_y + 0.5),
                        arrowstyle='->', mutation_scale=20, linewidth=2, color='gray')
ax.add_patch(arrow2)
ax.text(5.5, (level2_y + level3_y)/2, 'Finalize', fontsize=9, style='italic')

# 容错说明
ax.text(5, 0.3, 'Byzantine Fault Tolerance: Tolerates < n/3 faulty nodes', 
        fontsize=10, ha='center', style='italic', color='#666')

plt.tight_layout()
plt.savefig('/root/.openclaw/workspace/reading/guoying/figure4_consensus_flow.pdf', bbox_inches='tight', dpi=300)
plt.savefig('/root/.openclaw/workspace/reading/guoying/figure4_consensus_flow.png', bbox_inches='tight', dpi=300)
print("Figure 4: Consensus Flow - Saved!")
plt.close()

# ===== Figure 5: 规模演进 =====
fig, ax = plt.subplots(figsize=(10, 6))

stages = ['Phase 1:\n365 Stars', 'Phase 2:\nRecursive\nGrowth', 'Phase 3:\n86 Billion\nStars']
node_counts = [365, 1000000, 86000000000]  # 对数尺度
colors = ['#3498DB', '#9B59B6', '#E74C3C']

bars = ax.bar(stages, node_counts, color=colors, alpha=0.8, edgecolor='black', linewidth=2)

# 添加数值标签
labels = ['365', '~1M', '86 Billion\n(0.01% = 8.6M active)']
for bar, label in zip(bars, labels):
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            label, ha='center', va='bottom', fontsize=11, fontweight='bold')

ax.set_ylabel('Number of Nodes (Log Scale)', fontsize=12)
ax.set_yscale('log')
ax.set_ylim(100, 1000000000000)
ax.set_title('CSA Scaling: 365 → 86 Billion Nodes', fontsize=14, fontweight='bold', pad=20)
ax.grid(axis='y', alpha=0.3)

# 添加箭头表示演进
ax.annotate('', xy=(1, 1000000), xytext=(0.5, 500),
            arrowprops=dict(arrowstyle='->', color='green', lw=2))
ax.annotate('', xy=(2, 86000000000), xytext=(1.5, 10000000),
            arrowprops=dict(arrowstyle='->', color='green', lw=2))

plt.tight_layout()
plt.savefig('/root/.openclaw/workspace/reading/guoying/figure5_scaling.pdf', bbox_inches='tight', dpi=300)
plt.savefig('/root/.openclaw/workspace/reading/guoying/figure5_scaling.png', bbox_inches='tight', dpi=300)
print("Figure 5: Scaling - Saved!")
plt.close()

print("\n✅ All figures generated successfully!")
print("📁 Location: /root/.openclaw/workspace/reading/guoying/")
