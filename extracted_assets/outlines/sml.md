# Outline Asset: sml

Project type: course_driven
Review board: phase1_course_driven_inventory

## Editorial Role
- course_knowledge_source
- course_structure_reference

## Strongest For
- statistical_ml_topic_coverage
- course_aligned_derivation_order

## Canonical Entrypoints
- source_projects/course_driven/sml/derived_latex/main.tex

## Reusable Sections
- source_projects/course_driven/sml/derived_latex/03_linear_regression_core.tex:1-858 - High structural density with 1 sections, 0 theorem-like blocks, and 863 lines.
- source_projects/course_driven/sml/derived_latex/02_probability_gaussian_mle_toolkit.tex:3-748 - High structural density with 1 sections, 0 theorem-like blocks, and 752 lines.
- source_projects/course_driven/sml/derived_latex/06_probabilistic_classification.tex:5-657 - High structural density with 1 sections, 0 theorem-like blocks, and 663 lines.
- source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:3-543 - High structural density with 1 sections, 0 theorem-like blocks, and 572 lines.
- source_projects/course_driven/sml/derived_latex/04_bayesian_linear_regression.tex:5-548 - High structural density with 1 sections, 0 theorem-like blocks, and 553 lines.

## Detected Heading Skeleton
- [section] SML课程世界观 (source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:1)
- [subsection] 这门课到底在教什么 (source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:3)
- [subsection] 这门课在整个 ML 课程体系中的位置 (source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:30)
- [subsection] 先修要求与课程预期 (source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:46)
- [subsection] 什么是机器学习 (source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:66)
- [subsection] 为什么叫 Statistical Machine Learning (source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:100)
- [subsection] 机器学习不是只有模型：ML 是社会--技术系统 (source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:131)
- [subsection] 整体地思考 ML：关键问题清单 (source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:164)
- [subsection] 机器学习的大类：一个极简 taxonomy (source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:193)
- [subsection] 这门课不覆盖什么 (source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:217)
- [subsection] 为什么 Bayes 会反复出现 (source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:231)
- [subsection] 课程路线图 (source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:247)
- [subsection] 这份 worldview 文档最后要带走什么 (source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:286)
- [section] 精炼版本：SML 主线压缩稿 (source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:3)
- [subsection] 一、整门课的全局地图 (source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:26)
- [subsection] 二、从 Curve Fitting 到 Generalisation：机器学习的第一性矛盾 (source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:55)
- [subsection] 三、概率语言的进入：从误差函数到数据生成过程 (source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:95)
- [subsection] 四、线性回归、正则化与 Bayesian 回归：从点估计走向不确定性建模 (source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:141)
- [subsection] 五、分类不是回归：inference 与 decision 必须拆开 (source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:192)
- [subsection] 六、生成式 vs 判别式：分类模型的两条哲学路线 (source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:223)
- [subsection] 七、Kernel 的真正升级：从参数化权重到相似性计算 (source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:244)
- [subsection] 八、SVM 与 Maximum Margin：分类边界不只要分开，还要分得稳 (source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:280)
- [subsection] 九、Gaussian Process：从权重分布走到函数分布 (source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:310)
- [subsection] 十、近似推断真正登场：从 Bayesian Logistic Regression 到 GP Classification (source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:355)
- [subsection] 十一、从监督预测到潜变量表示：PCA 与 Probabilistic PCA (source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:405)
- [subsection] 十二、从连续潜变量到离散隐变量：Mixture Models 与 EM (source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:456)
- [subsection] 十三、把前七周收束成一张更完整的认知表 (source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:521)
- [subsection] 十四、从现代 AI / 工程系统角度回看前七周 (source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:543)
- [section] Curve Fitting and Model Selection (source_projects/course_driven/sml/derived_latex/01_curve_fitting_and_model_selection.tex:1)
- [subsection] 这一块在整门课中的位置 (source_projects/course_driven/sml/derived_latex/01_curve_fitting_and_model_selection.tex:3)
- [subsection] 本章必须带走什么 (source_projects/course_driven/sml/derived_latex/01_curve_fitting_and_model_selection.tex:20)
- [subsection] 为什么课程从 toy curve fitting 开始 (source_projects/course_driven/sml/derived_latex/01_curve_fitting_and_model_selection.tex:33)
- [subsection] 从数据到模型：机器先“看见”了什么 (source_projects/course_driven/sml/derived_latex/01_curve_fitting_and_model_selection.tex:63)
- [subsection] 什么叫“拟合得好”：误差函数 (source_projects/course_driven/sml/derived_latex/01_curve_fitting_and_model_selection.tex:108)
- [subsection] 模型复杂度：从欠拟合到过拟合 (source_projects/course_driven/sml/derived_latex/01_curve_fitting_and_model_selection.tex:148)
- [subsection] 为什么训练误差和测试误差会分叉 (source_projects/course_driven/sml/derived_latex/01_curve_fitting_and_model_selection.tex:186)
- [subsection] 为什么高阶多项式会变得危险 (source_projects/course_driven/sml/derived_latex/01_curve_fitting_and_model_selection.tex:230)
- [subsection] 抗过拟合的第一种办法：更多数据 (source_projects/course_driven/sml/derived_latex/01_curve_fitting_and_model_selection.tex:255)
- [subsection] 抗过拟合的第二种办法：正则化 (source_projects/course_driven/sml/derived_latex/01_curve_fitting_and_model_selection.tex:281)
- [subsection] 从“按阶数选模型”到“按正则强度选模型” (source_projects/course_driven/sml/derived_latex/01_curve_fitting_and_model_selection.tex:338)
