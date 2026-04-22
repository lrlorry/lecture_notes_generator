# DL 课程主线思维导图

## 5 条显式复习主线
- **🔴 A 数据/表示 vs 任务目标**
- **🔵 B 架构偏置 vs 通用建模**
- **🟢 C 前向计算 vs 反向学习**
- **🟡 D 拟合能力 vs 泛化稳定性**
- **🩵 E 感知 vs 生成 vs 决策**

---

## DL

- **Foundations / Propaedeutics** `🔴A` `🔵B` `🟢C`
  - AI / ML / DL
  - ERM
  - tensors
  - batch / shape
  - representation
  - encoder-decoder
  - ingredients of a DL system

- **Linear Classifiers & MLPs** `🔵B` `🟢C`
  - linear models
  - logistic / softmax
  - multilayer perceptron
  - activation functions
  - nonlinearity
  - universal approximation intuition

- **Backpropagation & Learning** `🟢C` `🟡D`
  - computation graph
  - automatic differentiation
  - reverse mode
  - backpropagation
  - gradient flow
  - initialization
  - SGD / momentum / Adam
  - model selection

- **CNNs & Image Classification** `🔴A` `🔵B` `🟡D`
  - convolution
  - local connectivity
  - parameter sharing
  - pooling
  - receptive field
  - CNN hierarchy
  - image classification
  - evaluation metrics

- **Detection & Segmentation** `🔴A` `🔵B` `🩵E`
  - object detection
  - bounding boxes
  - IoU / NMS
  - semantic segmentation
  - instance segmentation
  - FCN
  - upsampling / deconvolution

- **Sequence Models** `🔴A` `🔵B` `🟢C`
  - sequences
  - hidden state
  - RNN
  - LSTM / GRU
  - BPTT
  - long-range dependency

- **Developing & Debugging DL Systems** `🟢C` `🟡D`
  - train / val / test
  - underfitting / overfitting
  - data issues
  - optimization issues
  - learning curves
  - ablations
  - debugging workflow

- **Attention & Transformers** `🔴A` `🔵B` `🩵E`
  - attention
  - query / key / value
  - self-attention
  - positional encoding
  - transformer blocks
  - encoder / decoder
  - scaling intuition

- **Contrastive Learning** `🔴A` `🟡D`
  - self-supervised learning
  - positive / negative pairs
  - embedding space
  - contrastive objective
  - multimodal alignment

- **Deep Reinforcement Learning** `🩵E`
  - state / action / reward
  - policy
  - value
  - exploration vs exploitation
  - credit assignment
  - deep function approximation

- **Generative AI** `🔴A` `🔵B` `🩵E`
  - generative modeling
  - latent variables
  - autoencoders
  - autoregressive models
  - diffusion
  - multimodal generation

---

## 复习时每块都问自己

- `🔴A` 这块的输入输出结构是什么？模型到底在学什么表示？
- `🔵B` 为什么这里要换架构？它引入了什么 inductive bias？
- `🟢C` 这一块的 loss、梯度、参数更新是怎么串起来的？
- `🟡D` 这块最核心的训练难点 / 泛化难点是什么？
- `🩵E` 它更偏感知、生成还是决策？最终评估目标是什么？

---

## 一句话总线

**DL = 用可微分计算图把表示、结构偏置和梯度学习绑在一起，再从感知任务一路扩展到序列、生成与决策。**