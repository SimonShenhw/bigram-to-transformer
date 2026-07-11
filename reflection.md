# Written Reflection

<!-- ⚠️ TODO(Shen Haowei): 这个文件必须由你亲自撰写 —— 它是 rubric 里真正考察个人理解的部分，
     也是 ai_use_summary.md 里承诺"学生本人完成"的部分。
     下面的小标题对应作业要求的分析问题，每个标题下的引导问题只是提示，写完请删掉注释。 -->

## Which model performed best?

<!-- 参考 results/results_table.md 的 val loss 与 bits/char；
     说明"最好"在同参数量(~1M)与放大规模(~10M)两个设定下是否一致。 -->

## Which model trained fastest?

<!-- 训练时间表格直接给出答案，但值得讨论：bigram 为什么快？
     LSTM 与 transformer 的耗时差异在 GPU 上主要来自什么（时间维并行 vs 串行）？ -->

## Which model generated the most realistic text?

<!-- 结合 results/samples/ 的样本与两个客观指标（valid-word %、speaker-line %）。
     "真实"分两层：局部拼写/语法 vs 长程剧本结构，三个模型分别停在哪一层？ -->

## What did the transformer improve compared to the other models?

<!-- 从"任意两位置路径长度=1"与"没有固定大小状态瓶颈"两点出发，
     对照你在样本里实际观察到的现象（说话人标签、对话轮次、空行结构）。 -->

## Was the improvement worth the added complexity?

<!-- 引用 notebook 5e 的效率分析（Δval loss per 100K params / per second）。
     "值不值"取决于场景：如果只需要局部统计，bigram 是不是够了？ -->

## What did I learn about attention?

<!-- 结合 results/attention_map.png：你看到了哪些可解释的模式
     （对角局部带？空格/冒号锚点？首尾 block 的差异？）
     以及附录"容量 vs 架构"实验对你理解 attention 的意义。 -->
