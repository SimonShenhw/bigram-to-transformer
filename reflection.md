# Final Reflection

> **Instructor's question:** After comparing bigram, non-transformer, and transformer models,
> what do you think makes transformers powerful for language modeling?

<!-- ⚠️ TODO(Shen Haowei): 这一节必须由你亲自撰写（中文草稿→润色也行，但观点得是你的）。
     建议 200–400 词。下面是你自己项目里可以引用的证据清单（不是答案，是素材）——写完删掉注释。

     你手里比"标准答案"更强的素材：
     - loss 视角的反直觉发现：~1M 同参数下 LSTM val 几乎打平（1.523 vs 1.513），
       早停视角 LSTM 的 best (1.481@2500) 甚至更好 → "attention 更强"不能只从 loss 讲
     - 那 transformer 强在哪（你的数据支持的三点）：
       a) 结构保持：speaker-line 36.4% vs LSTM 18.5%；样本里同剧角色阵容一致（Coriolanus 人物同框）
          ← 任意两位置路径长度=1、无固定大小状态瓶颈
       b) 训练并行：同预算快 ~1.6×（GPU 上时间维并行 vs 递归串行）
       c) 规模稳定性：附录里 lstm-8M 灾难性过拟合（best 1.468 → final 2.039），
          transformer-10M 全程稳定到 1.491 —— 随规模持续获益的是 attention 架构
     - attention map 亲眼所见：block 0 对角局部注意 → block 3 回看 "ROMEO:" 锚点，
       没人告诉模型说话人标签重要，它自己学出来的
     - 对照组的意义：bigram 的平台期证明"架构上限"真实存在（信息论下限，不是没训好）
-->

*(write your reflection here)*

## Optional: anything else I want to note

<!-- 可选：项目中让你意外的地方、如果重做会改什么、对课程内容的连接等。不需要可整节删除。 -->
