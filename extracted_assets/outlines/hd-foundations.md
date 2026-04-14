# Outline Asset: hd-foundations

Project type: self_authored
Review board: phase1_inventory_core

## Editorial Role
- mathematical_rigor_source
- theorem_and_derivation_reference

## Strongest For
- definitions_and_theorem_skeletons
- proof_shaped_exposition
- notation_decisions_for_math_heavy_projects

## Canonical Entrypoints
- source_projects/self_authored/hd-foundations/main.tex
- source_projects/self_authored/hd-foundations/main_detailed.tex

## Reusable Sections
- source_projects/self_authored/hd-foundations/tex/05b_bridge_modern_ml_retrieval_ann.tex - High structural density with 6 sections, 0 theorem-like blocks, and 314 lines.
- source_projects/self_authored/hd-foundations/detailed_tex/00_preliminaries.tex - High structural density with 1 sections, 7 theorem-like blocks, and 151 lines.
- source_projects/self_authored/hd-foundations/main_detailed.tex - High structural density with 1 sections, 4 theorem-like blocks, and 129 lines.
- source_projects/self_authored/hd-foundations/main.tex - High structural density with 1 sections, 4 theorem-like blocks, and 125 lines.
- source_projects/self_authored/hd-foundations/detailed_tex/07_information_limits_detailed.tex - High structural density with 1 sections, 3 theorem-like blocks, and 311 lines.

## Detected Heading Skeleton
- [section] 预备基础：高维理论反复调用的四块地基
- [subsection] 为什么 detailed manual 仍要从预备基础开始
- [subsection] 线性代数：方向、投影、谱与条件数
- [subsection] 概率基础：从均值世界转向尾部世界
- [subsection] 实分析与测度：哪些极限能换，哪些不能换
- [subsection] 凸分析与优化：为什么高维恢复总绕回凸性
- [subsection] 四块地基是怎样在后文里会合的
- [subsection] 练习与进一步阅读
- [section] 高维几何：为什么空间一升维，人的直觉就开始背叛自己
- [subsection] Brunn--Minkowski：体积不等式如何成为高维凸几何的母定理
- [subsection] 薄壳集中与近正交：高维随机对象的默认行为
- [subsection] Metric Entropy、Covering Number 与 Gaussian Width 的关系
- [subsection] 球、立方体与等周直觉：极端例子怎样训练高维判断力
- [section] 高维概率：为什么随机性在高维里反而会制造稳定性
- [subsection] Orlicz 范数：尾部的工作语言
- [subsection] Symmetrization 与经验过程的标准链条
- [subsection] Dudley 积分：从 covering number 到 supremum 控制
- [subsection] 从矩母函数到 Bernstein：为什么尾界几乎总长成双区制
- [section] 随机矩阵：高维理论和线性代数真正接起来的地方
- [subsection] Matrix Bernstein：谱范数偏差的非渐近控制
- [subsection] 最小奇异值：矩阵可逆性的随机版本
- [subsection] Marchenko--Pastur、BBP 相变与 PCA 的统计语言
- [subsection] 从谱范数界到统计结论：Weyl、Davis--Kahan 与主子空间误差
- [subsection] 旗舰证明 1：最大奇异值为什么总是从 $\varepsilon$-net 开始
- [subsection] 旗舰证明 2：最小奇异值为什么必须分 compressible / incompressible
- [section] 降维、嵌入与复杂度几何：真正决定难度的常常不是坐标数
- [subsection] Johnson--Lindenstrauss：证明骨架与量级来源
- [subsection] Subspace Embedding 与 Randomized Linear Algebra
- [subsection] Gaussian Width 与 Statistical Dimension：复杂度的恢复语言
- [subsection] 下界与误配：为什么“保距”必须先匹配对象复杂度
- [subsection] 旗舰证明：从高斯保距到稀疏向量的 RIP，为什么会多出 $s\log(p/s)$
- [subsection] Approximate matrix multiplication：sketching 为什么能保住最小二乘目标
- [section] 高维统计：参数多于样本时，靠什么重新变得可恢复
- [subsection] 全局强凸为何失效，以及 Restricted 条件如何解决问题
- [subsection] 从 Lasso 最优性到锥条件：误差约束的来源
- [subsection] RE、RSC、Compatibility：三个条件的边界
- [subsection] Decomposability：从稀疏到一般低复杂度结构的统一框架
- [subsection] 把统一骨架落到 sparse logistic regression
- [subsection] 支持恢复不是误差恢复：beta-min 与 irrepresentable condition 的位置
- [subsection] 从估计到推断：de-biased / de-sparsified Lasso 为什么能重新获得近似正态性
