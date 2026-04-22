# SML 课程主线思维导图

## 5 条显式复习主线
- **🔴 A 拟合 vs 泛化**
- **🔵 B MLE / MAP / Bayesian**
- **🟢 C 回归 vs 分类**
- **🟡 D 线性 vs 非线性**
- **🩵 E 精确推断 vs 近似推断**

---

## SML

- **Foundations** `🔴A`
  - ML basics
  - Linear algebra
  - Probability
  - Gaussian
  - Model selection

- **Regression** `🔴A` `🔵B` `🟢C`
  - Curve fitting
  - Linear regression
  - Least squares
  - Regularisation
  - Bias-variance
  - MLE
  - MAP
  - Bayesian linear regression

- **Classification** `🔵B` `🟢C`
  - Decision theory
  - Linear classification
  - Perceptron
  - Generative models
  - Discriminative models
  - Logistic regression
  - Bayesian logistic
  - Laplace approximation

- **Kernels & Gaussian Processes** `🔵B` `🟡D` `🩵E`
  - Basis functions
  - Kernels
  - Kernel regression
  - Gaussian processes
  - GP classification

- **Representation Learning** `🟡D`
  - PCA
  - Probabilistic PCA

- **Latent Variable Models** `🔵B` `🩵E`
  - Mixture models
  - Hidden variables
  - EM

- **Neural Networks** `🟡D`
  - Multilayer models
  - Nonlinearity
  - Learned representations

- **Sampling** `🩵E`
  - Monte Carlo
  - Sampling intuition
  - Approximate integration

- **Graphical Models** `🔵B` `🩵E`
  - Conditional independence
  - Factorisation
  - Directed models
  - Undirected models
  - Inference in graphical models

---

## 复习时每块都问自己

- `🔴A` 这块在解决“拟合和泛化”的什么矛盾？
- `🔵B` 这块属于 MLE、MAP 还是 Bayesian？
- `🟢C` 这块和回归 / 分类的关系是什么？
- `🟡D` 它是怎么把线性推广到非线性的？
- `🩵E` 这里为什么需要近似推断？

---

## 一句话总线

**SML = 从回归出发，逐步加入概率建模、贝叶斯视角、非线性表示、隐变量结构和近似推断。**
