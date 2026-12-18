# 7 综合讨论

五篇核心论文的像素级 AUROC 在 MVTec AD 上多位于 91%–93%，在 VisA 上多位于 95%–96%，表面差距通常不足 2 个百分点。然而，这些数值并不能直接组成方法排行榜：目标数据是否参与检查点选择或配置比较、辅助训练预算是否一致、结果来自原文还是后续重训，以及 AUROC、AP、PRO 的定义和实现是否一致，都会改变方法间的相对排序。本节从目标数据使用、技术路线、跨报告差异和指标协议四个层面讨论这些证据。

## 7.1 “目标类别未见”不等于“目标数据无反馈”

五篇论文在主结果的梯度训练阶段都使用另一数据集作为辅助训练源：AdaCLIP 以 VisA + ClinicDB 训练后评测 MVTec AD，反向以 MVTec AD + ColonDB 训练后评测 VisA（辅助集采用作者更正后的搭配）；AA-CLIP、Bayes-PFL、FE-CLIP 与 MoECLIP 同样在 MVTec AD 与 VisA 之间交换辅助源。按“目标类别不进入辅助训练集”的较弱定义，它们都是跨数据集零样本方法。

但严格零样本还应要求目标数据不用于选择检查点、早停、提示、阈值或其他超参数，也不用于额外的测试时适配。仓内 A、B、C 三岗对公开代码的固定版本核验显示，论文主表的选模流程与公开代码之间存在需要单独说明的缺口：

- **AdaCLIP。** 论文主表没有披露检查点选择准则。作者公开训练脚本则把目标测试划分及像素掩码送入逐 epoch 评估，用类别平均像素级 max-F1 选择 `_best.pth`。目标掩码不参与梯度更新，但会决定保存哪一个模型，从而影响同一权重报告的其他指标。公开权重能否逐行对应主表 1 的结果未说明。 [A3 交接与固定代码证据](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/fa9253d24bd3e8721741ba14f1bfda82f9c1463f/A3/adaclip-handoff.md)
- **Bayes-PFL。** 论文主表同样未说明检查点与早停准则；补充材料还在两个目标基准上比较提示数、流长、上下文/状态长度、骨干与分辨率，未说明这些配置比较是否与最终测试独立。公开训练代码读取 MVTec AD test 的 5 个类别或 VisA test 的 5 个类别，阶段 1 以像素级 AP 更新 EMA 快照，阶段 2 以图像级 AP 更新快照并决定早停。 [B 岗精读与固定代码证据](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/4054e8d6441a1cbe5c94c17142b83c197ecd2e9c/B/B-Bayes-PFL-reading.md)
- **AA-CLIP。** 目标数据不参与梯度训练。公开测试脚本会逐个权重在目标标注上评分，但没有自动按目标指标保留最佳权重的路径；主表采用哪一个 epoch 仍未说明。作者 README 称默认超参数来自 VisA 训练设置，但无法据此确定 MVTec AD → VisA 行的调参数据与标注。公开推理处于 `eval()`/`no_grad()`，按类使用目标预测分数极值做归一化，不执行目标域梯度更新。 [C 岗 AA-CLIP 核验](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/b9a4a3fe7f05041d8e765efb4985ebdb19485859/C/C-aa-clip-reading.md)
- **FE-CLIP。** 论文主表未披露检查点选择与早停；补充表还以目标基准比较提示、$\lambda$、$P$、$Q$ 等配置，独立选参与最终测试的关系未说明。§3.2 的单个可学习 FC 与 §4.2“仅 FFE/LFS 可学习”的表述不一致，实际更新范围未核清。 [D 岗来源核对](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/29c703064b808b7b208d541080f4ca533c0c3bb0/D/source-audit.md)
- **MoECLIP。** 论文主表未披露检查点选择与早停，但在 MVTec AD 测试集上比较专家数 $K$ 并采用 $K=4$（主文图 6，PDF 第 8 页）；补充设置还报告路由、分辨率等目标基准比较，未说明配置比较与最终测试是否隔离。

**表 7-1 目标数据使用审计（按论文主表与公开代码分层）**

| 方法 | 辅助源 → 目标 | 目标数据用于梯度训练 | 目标数据用于选模/调参或配置比较 | 证据边界 |
| --- | --- | --- | --- | --- |
| AdaCLIP | VisA+ClinicDB → MVTec AD；MVTec AD+ColonDB → VisA | 明确未使用 | 主表未说明；公开训练脚本用目标 test 像素掩码按 max-F1 选 `_best.pth` | 代码路径存在，但主表权重的对应关系未说明 |
| Bayes-PFL | VisA → MVTec AD；MVTec AD → VisA | 明确未使用 | 主表未说明；补充配置比较使用目标基准；公开训练用目标 test 子集按像素/图像 AP 更新快照与早停 | 代码中的目标反馈路径明确，主表权重来历未说明 |
| AA-CLIP | VisA → MVTec AD；MVTec AD → VisA；2/16/64/full shot | 明确未使用 | 主表检查点/调参未说明；公开测试逐权重评分，不自动选优；默认值据 VisA 训练结果设定 | 不能从“逐权重评分”推定主表使用目标集选最佳权重 |
| FE-CLIP | VisA test → MVTec AD；MVTec AD test → VisA | 明确未使用 | 选模/早停未说明；目标基准用于提示与 $\lambda/P/Q$ 比较；主表配置与独立选参关系未说明 | 未运行官方代码；FC 更新范围矛盾未核清 |
| MoECLIP | VisA → MVTec AD；MVTec AD → VisA | 明确未使用 | 选模/早停未说明；在 MVTec AD 上选择 $K=4$，还比较路由、分辨率等配置 | $K=4$ 对 MVTec AD 目标结果存在明确目标反馈风险 |

因此，本文将证据分成两层：论文主表的“目标类别不参与梯度训练”基本成立；但“目标数据完全未参与模型选择、调参和测试时适配”尚不能对五个方法统一成立。尤其是 AdaCLIP 与 Bayes-PFL 的公开训练路径已经展示了目标标注如何进入检查点选择或早停，即使主表值未必来自该路径，也必须在比较表的协议字段中保留这条风险。

## 7.2 三条路线分别改变什么

### 7.2.1 提示学习：改善异常语义覆盖，收益依赖指标

AdaCLIP 在视觉和文本编码器中同时注入跨图像共享的静态提示与由测试图像生成的动态提示。工业域消融中，无提示的 V1 像素 AUROC 为 92.8、像素 max-F1 为 45.9；只用静态提示的 V2 为 94.1/48.2；只用动态提示的 V3 为 93.5/46.1；混合提示 V4 为 94.2/50.2（表 3，PDF 第 12 页）。值得注意的是，V2 → V4 的像素 AUROC 仅增加 0.1 个百分点，而 max-F1 增加 2.0 个百分点；因此“混合提示有效”在排序指标和阈值化指标上的幅度并不相同，且论文未报告误差条或按缺陷面积分层结果。 [A3 AdaCLIP 核验](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/fa9253d24bd3e8721741ba14f1bfda82f9c1463f/A3/adaclip-handoff.md)

Bayes-PFL 把提示扩展为图像条件上下文分布与共享状态分布，再通过多轮采样和 RCA 局部对齐形成异常图。它解决的是单一提示难以覆盖多种异常语义的问题，但多轮采样会带来推理开销，而且公开代码中的目标反馈路径使其“零样本”结论需要附带选模条件（补充材料表 3 与 §E；公开训练代码固定版本见 B 岗记录）。

### 7.2.2 异常文本与图像块对齐：先区分正常/异常语义，再约束局部匹配

AA-CLIP 第一阶段在文本空间构造并解耦正常/异常锚点，第二阶段让多粒度图像块特征向锚点对齐。消融中，线性投影基线在 VisA-trained 64-shot 设置的像素 AUROC 为 88.9；加入视觉残差适配、文本残差适配和解耦损失后为 92.7，图像级 AUROC 从 69.3 升至 83.3（表 3，PDF 第 7 页）。该结果支持“异常感知文本与局部视觉对齐共同改善定位”，但其成立条件是这一组辅助训练和跨域评测配置，不能直接推出每一类缺陷或每一种目标数据集上都有同等增益。

辅助预算同样是重要变量：AA-CLIP 原文表 1 显示，2/16/64/full shot 下，VisA → MVTec AD 的像素 AUROC 为 91.0/91.2/91.6/91.9，MVTec AD → VisA 为 93.4/93.8/94.0/95.5。这里的 shot 是辅助集每类样本数，而不是目标域参考图；因此跨论文比较若不匹配辅助预算，会把数据量差异误读为方法差异。 [D 岗比较说明](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/29c703064b808b7b208d541080f4ca533c0c3bb0/D/comparability-for-E.md)

### 7.2.3 局部视觉特征增强：弥补统一图像块表示的不足

FE-CLIP 在视觉编码器中加入 FFE 与 LFS 两路频率适配器。相对同参数量的卷积适配器，完整 FE-CLIP 在 MVTec AD 上把像素 AUROC/PRO 从 89.0/85.1 提升到 92.6/88.3，在 VisA 上从 94.8/89.8 提升到 95.9/92.8（表 3，PDF 第 7 页）。相对同参数量卷积适配器，两路频率表示合用带来 MVTec AD +3.6 AUROC/+3.2 PRO、VisA +1.1 AUROC/+3.0 PRO 的增益；但这是论文内消融，不含误差条，且没有像素 AP，不能据此证明频率模块优于所有跨论文方法。作者也指出，若某些形变没有明显局部频谱变化，频率信息可能帮助有限（§4.5，PDF 第 7 页）。

MoECLIP 则让每个图像块动态路由到 LoRA 专家，并用 FOFS、ETF 和 PAA 约束专家分工与尺度聚合。消融中，去掉 FOFS 与 ETF 后 MVTec AD/DTD-Synthetic 的像素 AUROC 从 92.5/98.8 降到 91.6/97.8；去掉 PAA 后平均像素 AUROC 从 92.2 降到 90.7（表 2，PDF 第 8 页）。这说明局部视觉适配不应被理解为单一“加模块”，专家是否真正分工、上下文是否跨尺度聚合同样重要。

三条路线并不互斥。MoECLIP 仍使用 AA-CLIP 式文本提示构造方式，并通过图像块特征与异常文本相似度生成异常图。因此文本锚点的质量、局部视觉增强的幅度和输出聚合方式会交互影响最终热图；单模块叠加实验无法把贡献完全拆开。

## 7.3 同一方法在不同报告中的数值差异

同一方法在原文与后续论文集中重训时出现差异，是本综述不能直接给出绝对排名的直接证据：

- **AdaCLIP。** 原文在 MVTec AD / VisA 上报告像素 AUROC 88.7 / 95.5；Bayes-PFL 的统一比较表中为 86.8 / 95.1；MoECLIP 按自己设置重训后为 89.7 / 95.5。仅 MVTec AD 一项就出现 86.8、88.7、89.7 三个值。
- **AA-CLIP。** 原文 full-shot 为 MVTec AD 91.9、VisA 95.5；MoECLIP 重训后为 91.6、94.7。原文还显示 2→full shot 的辅助预算会带来 MVTec AD 91.0→91.9、VisA 93.4→95.5 的变化。
- **Bayes-PFL。** 原文 MVTec AD / VisA 的像素 AUROC/AP/PRO 分别为 91.8/48.3/87.4 与 95.6/29.8/88.9；MoECLIP 同文对照中使用官方预训练权重评测的 AUROC/AP 为 91.9/48.4 与 95.5/29.2。小差异本身不改变强结论，但方向并不完全一致。

这些差异可能来自辅助数据组合、辅助预算、预训练权重、实际输入分辨率、训练轮次、是否重训对比方法、输出后处理、阈值扫描以及权重选择路径。MoECLIP 明确标记其表中带 \(\dagger\) 的 AdaCLIP/AA-CLIP 为统一设置下重新训练，这比直接拼接不同论文数字更可比；但即使统一重训，仍不能替代对数据清洗、随机种子和评测脚本的完整公开。因此本综述应保留“原文报告”“后续论文转引/同文重训”和“本组复测（当前未开展）”三类来源，不把不同来源数字合并后再排序。

## 7.4 AUROC、AP 与 PRO 给出的结论并不相同

在 MoECLIP 的统一同文对照中，MoECLIP 相对 Bayes-PFL 在 MVTec AD 上像素 AUROC +0.6，但像素 AP -2.7；在 VisA 上像素 AUROC +0.1，但像素 AP -3.1。也就是说，在排序质量（高置信预测是否优先命中真实异常）和固定检测预算下的精度–召回质量上，两者的相对优势会翻转。 [D 岗给 E 的比较说明](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/29c703064b808b7b208d541080f4ca533c0c3bb0/D/comparability-for-E.md)

VisA 原始论文也指出，PaDiM 在 VisA 分割上仅有约 10% 的 AU-PR，而 AU-ROC 很高；低 AU-PR 与高 AU-ROC 的落差说明在异常像素高度不平衡时，单看 AUROC 会高估实际可用性。D 岗进一步核实 VisA 官方 `metrics.py` 使用 PR 曲线梯形积分：这与后续 ZSAD 方法的 AP 定义未必相同，不能把 VisA 官方 PR-AUC 直接替换为后续方法 AP。

此外，FE-CLIP 只报告像素 AUROC/PRO，未报告像素 AP；AA-CLIP 主表只报告像素 AUROC。Bayes-PFL 与 FE-CLIP 的 PRO 积分范围、归一化和宏/微平均细节也未完整披露。因此主比较表必须：

1. 以像素级 AUROC 为共同列；
2. 把 AP 与 PRO 分列，未报告写“未报告”；
3. 不把 PRO 与 AP 当成同一指标比较；
4. 在阈值化指标之外补充按缺陷面积、类别和正常图误检量分层的评价。

## 7.5 小结与比较表写作建议

现有证据支持三条相对稳健的判断：

1. 提示学习、异常文本对齐和局部视觉增强分别针对异常语义覆盖、文本—局部匹配和细粒度视觉表示三个不同环节，均能在论文内消融中带来改进。
2. 组件收益具有指标依赖性和配置依赖性：同一提示或视觉模块在 AUROC、AP、PRO 和 max-F1 上的相对幅度不一致，辅助 shot 预算也会系统性改变结果。
3. 当前跨论文结果不足以支持绝对排名。论文主表的选模协议有未说明之处，公开代码又显示了目标标注进入检查点/早停的路径；同一方法在原文和后续重训中已出现明显差异。

因此，第 5–6 节比较表应同时保留“辅助集与预算”“目标数据用于梯度训练”“目标数据用于选模/调参”“结果来源”“指标定义”五个协议字段。第 7 节的作用不是给现有数字排出唯一顺序，而是指出哪些比较在现有证据下成立、哪些排序必须在统一协议复测后才能下结论。

## 核对入口

- [D 岗原文结果表](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/29c703064b808b7b208d541080f4ca533c0c3bb0/D/comparison-table.md)
- [D 岗给 E 的比较说明](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/29c703064b808b7b208d541080f4ca533c0c3bb0/D/comparability-for-E.md)
- [A 岗 AdaCLIP 交接](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/fa9253d24bd3e8721741ba14f1bfda82f9c1463f/A3/adaclip-handoff.md)
- [B 岗 Bayes-PFL 精读](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/4054e8d6441a1cbe5c94c17142b83c197ecd2e9c/B/B-Bayes-PFL-reading.md)
- [C 岗 AA-CLIP 核验](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/b9a4a3fe7f05041d8e765efb4985ebdb19485859/C/C-aa-clip-reading.md)
