# Anti Patterns: sequential-decision

Project type: self_authored
Review board: phase1_inventory_core

## Editorial Role
- None

## Extraction Bias
- None

## Items

### 1. source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/03_bellman_control.tex:43-53
- Reason: Potentially good prose, but not distinctive enough for strict house-style curation.
- Excerpt preview: \begin{theorem}[Bellman 最优算子是压缩映射] 定义 Bellman 最优算子 \[ (T V)(s)=\max_a \E\big[r(s,a)+\gamma V(s')\mid s,a\big]. \] 若 $\gamma \in [0,1)$，则对任意两个有界值函数 $V,W$，都有 \...

### 2. source_projects/self_authored/sequential-decision/sequential_decision/frontier/08_decision_frontiers.tex:32-41
- Reason: Potentially good prose, but not distinctive enough for strict house-style curation.
- Excerpt preview: \begin{definition}[Oracle heterogeneity ratio] 设 $\pi^\star(q)$ 是按 query 选择的 oracle 策略，$\pi_{\mathrm{fix}}^\star$ 是全局最优固定策略，定义 oracle 异质性比为 \[ \mathrm{OHR} =...

### 3. source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/03_bellman_control.tex:20-27
- Reason: Potentially good prose, but not distinctive enough for strict house-style curation.
- Excerpt preview: \begin{definition}[Policy, value, and action-value] 策略 $\pi(a \mid s)$ 指定在状态 $s$ 下选择动作 $a$ 的规则。对应的状态值函数与动作值函数分别为 \[ V^\pi(s)=\E_\pi\Big[\sum_{t=0}^{\infty}\g...

### 4. source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/04_policy_optimization.tex:12-25
- Reason: Potentially good prose, but not distinctive enough for strict house-style curation.
- Excerpt preview: 目标为最大化 \[ J(\theta)=\E_{\tau\sim \pi_\theta}\Big[\sum_{t} \gamma^t r_t\Big]. \] 策略梯度基本形式为 \[ \nabla_\theta J(\theta) = \E\Big[\sum_t \nabla_\theta \log \pi_\...

### 5. source_projects/self_authored/sequential-decision/sequential_decision/system_decisions/06_offline_control_under_drift.tex:32-34
- Reason: Potentially good prose, but not distinctive enough for strict house-style curation.
- Excerpt preview: \begin{examplebox}[一个 retrieval planner 的漂移故事] 某检索系统在节假日前用过去三个月日志训练 planner，学到“高价值 query 倾向走 dense + rerank”。节后知识库结构改变，新文档大量采用模板化标题，dense recall 反而下降，而 lexic...
