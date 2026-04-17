# Outline Asset: dl

Project type: course_driven
Review board: phase1_course_driven_inventory

## Editorial Role
- course_knowledge_source
- course_structure_reference

## Strongest For
- deep_learning_topic_coverage
- concept_to_lab_sequence_alignment

## Canonical Entrypoints
- source_projects/course_driven/dl/derived_latex/main.tex

## Reusable Sections
- source_projects/course_driven/dl/derived_latex/07_sequence_models_and_language.tex:13-394 - High structural density with 1 sections, 0 theorem-like blocks, and 406 lines.
- source_projects/course_driven/dl/derived_latex/09_attention_and_transformers.tex:15-368 - High structural density with 1 sections, 0 theorem-like blocks, and 381 lines.
- source_projects/course_driven/dl/derived_latex/00a_compact_review.tex:10-338 - High structural density with 1 sections, 0 theorem-like blocks, and 363 lines.
- source_projects/course_driven/dl/derived_latex/08_training_debugging_and_diagnostics.tex:12-346 - High structural density with 1 sections, 0 theorem-like blocks, and 358 lines.
- source_projects/course_driven/dl/derived_latex/00_worldview.tex:7-282 - High structural density with 1 sections, 0 theorem-like blocks, and 290 lines.

## Detected Heading Skeleton
- [section] Deep Learning 世界观 (source_projects/course_driven/dl/derived_latex/00_worldview.tex:7)
- [subsection] 为什么这门课要先讲世界观，而不是先讲模型 (source_projects/course_driven/dl/derived_latex/00_worldview.tex:152)
- [subsection] 从 hand-crafted features 到 representation learning (source_projects/course_driven/dl/derived_latex/00_worldview.tex:172)
- [subsection] 为什么 2012 是历史上的断代点 (source_projects/course_driven/dl/derived_latex/00_worldview.tex:195)
- [subsection] “深”到底深在哪里 (source_projects/course_driven/dl/derived_latex/00_worldview.tex:223)
- [subsection] 后续课程主线为什么这样排 (source_projects/course_driven/dl/derived_latex/00_worldview.tex:243)
- [subsection] 从今天的大模型回看这一章 (source_projects/course_driven/dl/derived_latex/00_worldview.tex:267)
- [subsection] 本章真正应该留下的认知地图 (source_projects/course_driven/dl/derived_latex/00_worldview.tex:282)
- [section] 前八周精炼总览：Deep Learning 的主线压缩版 (source_projects/course_driven/dl/derived_latex/00a_compact_review.tex:10)
- [subsection] 一张总图：前六周到底在讲什么 (source_projects/course_driven/dl/derived_latex/00a_compact_review.tex:240)
- [subsection] Week 1--3：表示学习与可训练性的奠基 (source_projects/course_driven/dl/derived_latex/00a_compact_review.tex:258)
- [subsection] Week 4--5：从图像分类到完整视觉理解 (source_projects/course_driven/dl/derived_latex/00a_compact_review.tex:272)
- [subsection] Week 6：从静态网络走向上下文、记忆与生成 (source_projects/course_driven/dl/derived_latex/00a_compact_review.tex:290)
- [subsection] 从今天回看：这些内容为什么仍然是底层地基 (source_projects/course_driven/dl/derived_latex/00a_compact_review.tex:310)
- [subsection] 最后的压缩记忆法 (source_projects/course_driven/dl/derived_latex/00a_compact_review.tex:324)
- [subsection] Week 7--8：从“会建模”走向“会诊断、会重写上下文机制” (source_projects/course_driven/dl/derived_latex/00a_compact_review.tex:338)
- [section] Deep Learning Foundations (source_projects/course_driven/dl/derived_latex/01_foundations.tex:9)
- [subsection] 为什么课程在这里插入“Machine Learning from 10,000 ft” (source_projects/course_driven/dl/derived_latex/01_foundations.tex:143)
- [subsection] 模型、损失、优化：机器学习的三层骨架 (source_projects/course_driven/dl/derived_latex/01_foundations.tex:162)
- [subsection] Encoder--decoder 视角为什么重要 (source_projects/course_driven/dl/derived_latex/01_foundations.tex:180)
- [subsection] 为什么 tensor 是深度学习的自然语言 (source_projects/course_driven/dl/derived_latex/01_foundations.tex:201)
- [subsection] 线性代数不是背景知识，而是算子语言 (source_projects/course_driven/dl/derived_latex/01_foundations.tex:223)
- [subsection] batch 与 broadcasting：你是在写代码，还是在组织计算 (source_projects/course_driven/dl/derived_latex/01_foundations.tex:235)
- [subsection] PyTorch 基础为什么值得认真学 (source_projects/course_driven/dl/derived_latex/01_foundations.tex:254)
- [subsection] 这一章为什么看起来基础，却决定了后面学得有多顺 (source_projects/course_driven/dl/derived_latex/01_foundations.tex:275)
- [section] 从线性模型到 MLP (source_projects/course_driven/dl/derived_latex/02_linear_to_mlps.tex:10)
- [subsection] 线性分类器：最简单也最诚实的起点 (source_projects/course_driven/dl/derived_latex/02_linear_to_mlps.tex:151)
- [subsection] logistic regression：从硬打分到概率输出 (source_projects/course_driven/dl/derived_latex/02_linear_to_mlps.tex:165)
- [subsection] XOR：为什么一个小例子能改变历史叙事 (source_projects/course_driven/dl/derived_latex/02_linear_to_mlps.tex:179)
- [subsection] MLP：隐藏层真正隐藏了什么 (source_projects/course_driven/dl/derived_latex/02_linear_to_mlps.tex:191)
- [subsection] 激活函数：网络非线性从哪里来 (source_projects/course_driven/dl/derived_latex/02_linear_to_mlps.tex:209)
- [subsection] 多分类、损失函数与学习问题的完整闭环 (source_projects/course_driven/dl/derived_latex/02_linear_to_mlps.tex:221)
- [subsection] 为什么这一章是整个 DL 课程最关键的认知转折之一 (source_projects/course_driven/dl/derived_latex/02_linear_to_mlps.tex:235)
- [section] Backpropagation 与 Optimization (source_projects/course_driven/dl/derived_latex/03_backprop_and_optimization.tex:9)
- [subsection] 为什么要把网络看成计算图 (source_projects/course_driven/dl/derived_latex/03_backprop_and_optimization.tex:151)
- [subsection] Backprop 的本质：链式法则在图上的逆向流动 (source_projects/course_driven/dl/derived_latex/03_backprop_and_optimization.tex:165)
- [subsection] 为什么深度学习偏爱 reverse-mode automatic differentiation (source_projects/course_driven/dl/derived_latex/03_backprop_and_optimization.tex:183)
- [subsection] 从“能求导”到“能训练”：真正困难开始出现 (source_projects/course_driven/dl/derived_latex/03_backprop_and_optimization.tex:203)
- [subsection] 梯度流为什么会坏掉 (source_projects/course_driven/dl/derived_latex/03_backprop_and_optimization.tex:218)
- [subsection] 优化器：它们不只是不同公式，而是不同训练几何 (source_projects/course_driven/dl/derived_latex/03_backprop_and_optimization.tex:230)
