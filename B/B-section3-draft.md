# 3. 零样本工业缺陷定位的方法分类

本节按方法在**像素级定位流程中主要修改的环节**组织文献。对采用视觉语言模型的方法，可将共同流程概括为四步：输入待测图像与用于区分正常、异常的文本描述，分别提取局部视觉特征和文本表示，通过图文匹配计算各局部位置的异常响应，再将响应恢复到图像空间并融合为像素级热图。方法可能同时改变两个以上环节。归类时以论文的主要设计为依据，兼顾会影响热图的辅助组件和训练信号。

![零样本工业缺陷定位共同流程与 Bayes-PFL 的改动](B-taxonomy.svg)

**图注**　上方为从图像与文本输入到像素级缺陷热图的共同流程。下方展开 Bayes-PFL 在提示学习方面的设计：提示流对逐图上下文与共享状态分别建模，从分布中采样，结合正常、异常两类提示库形成多组文本表示。RCA 以局部视觉特征细化文本表示，多组响应融合为同一图像的热图。虚线框预留给待复核的其他方法。Bayes-PFL 节点参考原论文图 2 和式 (8)–(12)。 [图 2](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=3) · [式 (10)–(12)](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=5)

## 3.1 提示学习

提示学习方法从语言表示端改善正常和异常状态的表达。AnomalyCLIP 使用与对象类别无关的可学习正常、异常提示，通过整图和像素级监督学习全局与局部异常语义。这个设计为提示学习提供一个参照，便于比较后续工作如何扩大语言表示的覆盖范围。 [AnomalyCLIP §3.1–3.3](https://proceedings.iclr.cc/paper_files/paper/2024/file/d7b50b8ac2c781a12f26155f48310d8d-Paper-Conference.pdf#page=5)

Bayes-PFL 将提示构建为可采样的过程。它为正常和异常建立两类提示库，以当前图像的全局特征为条件建模上下文分布，同时学习跨图像共享的正常和异常状态分布。采样结果与提示库结合，得到多组正常、异常文本表示。定位时，残差跨模态注意力（RCA）使用局部视觉特征细化这些文本表示，再与多层图像块特征匹配。最终热图来自多层、多个提示项及多轮采样结果的平均。因此，本节把 Bayes-PFL 的主要贡献归入提示学习，并在分类图中标出其局部对齐组件。 [Bayes-PFL 图 2、§3.1–3.3](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=3) · [§3.4–3.5](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=5)

这类方法的比较可以关注提示是否含类别名称、对当前图像的依赖、推理时的采样成本，以及这些设计在不同像素指标上的表现。Bayes-PFL 论文对采样次数和推理耗时作了比较，讨论定位收益时可以一并交代其计算代价。 [Bayes-PFL 表 3](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=8)

## 3.2 局部图文对齐（预留）

归类时核对主要改动是否是调整正常／异常文本与局部图像块的匹配关系。待组员的精读卡核验后补入代表方法及其局限。

## 3.3 局部视觉特征增强（预留）

归类时核对主要改动是否是增强定位所用的局部图像块特征。待组员的精读卡核验后补入代表方法及其局限。

## 分类证据表（工作稿）

| 对象 | 主要改动 | 定位信号与辅助组件 | 暂定归类与依据 |
| --- | --- | --- | --- |
| Bayes-PFL | 使用逐图上下文分布和共享状态分布生成多组提示 | 辅助域整图标签与掩码。RCA 细化文本后与多层图像块匹配。 | 提示学习。主要新增设计发生在提示分布学习与采样。 [图 2、§3.1–3.5](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=3) |
| AdaCLIP（候选） | 在 CLIP 的视觉和文本两侧加入混合提示，结合跨输入共享的静态提示和逐图生成的动态提示 | 利用辅助数据训练提示与投影。定位时将多层图像块映射到文本空间进行相似度匹配。 | 提示学习。主要改动是混合提示的生成与注入，投影作为定位对齐组件。 [A3 交接材料](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/a/outline-and-references/A3/adaclip-handoff.md) |
| 局部图文对齐方向 | 待补 | 待补 | 等精读卡与组内确认。 |
| 局部视觉特征方向 | 待补 | 待补 | 等精读卡与组内确认。 |

交给 C 的第 4 节建议顺序为提示生成、局部图文对齐、局部视觉特征增强。每类先统一说明新增组件、辅助监督如何进入训练、像素分数如何获得，再逐篇提取差异。AdaCLIP 的候选归类已录入证据表，待组内确认后可加入分类图的提示学习分支。
