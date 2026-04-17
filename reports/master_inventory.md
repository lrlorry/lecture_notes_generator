# Master Inventory — 资产总览

**最后更新**：2026-04-17  
**仓库状态**：Phase 0 已完成；Phase 1 已生成首轮资产；Phase 2 处于分析/确认中；Phase 3 已生成 heuristic preflight；Phase 4 未启动

---

## 总览

| 项目 | 类型 | `.tex` 文件数 | 当前预检状态 | Rewrite Gate |
|---|---|---:|---|---|
| `sml` | course_driven | 19 | `limited_pilot_only` | `advisory_pilot_only` |
| `dl` | course_driven | 12 | `limited_pilot_only` | `advisory_pilot_only` |
| `hd-foundations` | self_authored | 34 | `ready_for_targeted_pilot` | `targeted_pilot_after_blockers` |
| `retrieval-systems` | self_authored | 67 | `ready_for_targeted_pilot` | `targeted_pilot_after_blockers` |
| `ai-stack` | self_authored | 76 | `ready_for_targeted_pilot` | `targeted_pilot_after_blockers` |
| `research-craft` | self_authored | 38 | `limited_pilot_only` | `blockers_first` |

说明：
- 上表来自当前 `outputs/inventory/summary.json` 与 `outputs/review_triage/summary.json`
- `预检状态` 与 `Rewrite Gate` 来自 **heuristic preflight**，不是最终教授级终审

---

## 现有资产

已生成的核心资产目录：
- `extracted_assets/outlines/`
- `extracted_assets/notation/`
- `extracted_assets/style_samples/`
- `extracted_assets/anti_patterns/`
- `outputs/inventory/`
- `outputs/reviews/`
- `outputs/review_triage/`
- `outputs/rewrite_backlog/`

已生成的核心报告：
- `reports/inventory_pipeline_report.md`
- `reports/template_diff_report.md`
- `reports/course_sync_report.md`
- `reports/phase3_review_report.md`
- `reports/review_triage_report.md`
- `reports/rewrite_backlog_report.md`
- `reports/editorial_workflow_status.md`

---

## 项目摘要

### `sml`
- 定位：课程驱动的 Statistical Machine Learning 衍生讲义
- 当前价值：知识覆盖、课程结构、推导顺序
- 当前短板：可教性不足、例题库存偏薄、形式化脚手架偏轻
- 参考：`outputs/reviews/sml.md`、`outputs/rewrite_backlog/sml.md`

### `dl`
- 定位：课程驱动的 Deep Learning 衍生讲义
- 当前价值：知识覆盖、课程到 lab 的结构映射
- 当前短板：可教性不足、worked examples 偏少、代码/框架漂移风险
- 参考：`outputs/reviews/dl.md`、`outputs/rewrite_backlog/dl.md`

### `hd-foundations`
- 定位：高维数据基础理论主体系
- 当前价值：数学 rigor、定义-定理-证明骨架、符号纪律
- 当前状态：可进入定向 pilot，但现阶段结论仍基于 heuristic preflight
- 参考：`outputs/reviews/hd-foundations.md`

### `retrieval-systems`
- 定位：检索系统原理与实现
- 当前价值：系统知识、工程 casebook、诊断型章节结构
- 当前状态：可进入定向 pilot，但仍需谨慎看待“无发现”结果
- 参考：`outputs/reviews/retrieval-systems.md`

### `ai-stack`
- 定位：多卷 AI 工程栈
- 当前价值：知识地图、多卷结构、工程导向学习路径
- 当前状态：可进入定向 pilot，但 inventory/selection 仍受启发式规则影响
- 参考：`outputs/reviews/ai-stack.md`

### `research-craft`
- 定位：研究方法论与写作
- 当前价值： framing、transition、写作组织
- 当前短板：house-style sample pool 偏杂，可迁移的技术风格信号还不够稳
- 参考：`outputs/reviews/research-craft.md`、`outputs/rewrite_backlog/research-craft.md`

---

## 风险提示

- 当前 Phase 3 不是权威教授审稿，而是 `MockModelClient` 驱动的 heuristic preflight
- `No merged findings` 只能解释为“规则未命中显著问题”，不能解释为“内容已达到满分讲义标准”
- `reports/house_style.md` 仍未人工确认，模板统一也仍在 `analysis_only`
- 因此 Phase 4 的生产性重写 gate 仍关闭

---

## 下一步

- 用真实审稿引擎替换或补充 heuristic preflight
- 完成模板统一确认
- 人工确认 `reports/house_style.md`
- 在上述三项完成后，再启动自主项目的定向重写
