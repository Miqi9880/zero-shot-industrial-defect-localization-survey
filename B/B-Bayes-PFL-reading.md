# B 岗精读与核验记录

核心论文为 Qu 等的 Bayes-PFL（CVPR 2025），补读 Zhou 等的 AnomalyCLIP（ICLR 2024）。本记录供第 3 节分类、第 4 节方法、第 6 节实验比较和第 7 节综合讨论使用。PDF 页码从 1 起计，代码固定到 `8f155a07e734913e021c33c469f16a1f75c60e5d`。实验数字为论文原文报告。本次核验查阅了原文、补充材料和静态代码，组员人工复核状态待确认。

## 1. Bayes-PFL 精读卡

| 要点 | 读到的内容 | 核验位置 |
| --- | --- | --- |
| 研究问题 | 手写提示依赖经验，单一形式的可学习提示难以覆盖变化丰富的异常语义。作者希望提示在遇到新产品时，既保留可共享的正常／异常语义，又能利用当前图像的上下文。 | [主文引言与图 1](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=2) |
| 提示库 | 为正常和异常各设一套提示库。提示由上下文、状态、类别三部分组成。上下文和状态用可学习向量表示，类别成分使用对象类别名称。论文默认每库 3 个提示。 | [主文图 2、§3.1–3.2](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=3) |
| 概率提示流 | 上下文分布以当前图像的全局特征为条件。正常和异常的状态分布分别以可学习向量为条件，可跨图像共享。提示流把初始分布变换成用于采样的分布，采样向量与两类提示库融合后送入 CLIP 文本编码器。 | [主文 §3.3、式 (4)–(9)](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=4) · [补充材料算法 1](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Qu_Bayesian_Prompt_Flow_CVPR_2025_supplemental.pdf#page=1) |
| 像素级热图 | 提取多层 CLIP 图像块特征并投影到图文共享空间。残差跨模态注意力（RCA）利用局部视觉特征细化正常、异常文本嵌入。用细化后的文本向量与图像块计算相似度，经上采样、二类 softmax 取异常分量，再对不同图像层、提示项和采样轮次得到的热图求平均。主文默认使用第 6、12、18、24 层，推理采样 10 轮。 | [主文 §3.4–3.5、式 (10)–(12)](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=5) · [补充材料 §A.1](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Qu_Bayesian_Prompt_Flow_CVPR_2025_supplemental.pdf#page=2) |
| 辅助监督与训练目标 | 用辅助数据中的整图标签和像素掩码训练。CLIP 原有图像和文本编码器冻结，学习提示库及提示流、RCA 等新增模块。正交损失鼓励同类提示多样化，提示流损失包括分布正则和监督项。分类采用交叉熵，分割采用 Focal 与 Dice。 | [主文 §3.3、§3.6](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=5) · [补充材料 §A.1](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Qu_Bayesian_Prompt_Flow_CVPR_2025_supplemental.pdf#page=2) |
| 局限与代价 | 多轮推理采样带来额外时延。此局限由作者在补充材料中明确提出，论文表 3 还提供了采样次数与推理时延的对照。局部预测依赖 CLIP 图像块特征的质量。 | [主文表 3](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=8) · [补充材料 §E](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Qu_Bayesian_Prompt_Flow_CVPR_2025_supplemental.pdf#page=7) |

### 给 C 的方法交接段落

Bayes-PFL 的主要改动发生在文本提示的生成环节。它学习正常和异常两套提示库，以图像全局特征生成当前样本的上下文分布，并以两组可学习向量分别构建可共享的正常、异常状态分布。采样结果与提示库融合后形成多组文本嵌入。定位时，RCA 先用图像块特征细化文本嵌入，再将两类文本与局部图像块匹配。不同层、提示组合和采样轮次产生的异常响应共同形成像素级热图。第 4 节可把提示流解释为扩大异常语义覆盖的设计，把 RCA 解释为提高局部匹配的辅助设计。 [Bayes-PFL 图 2 与 §3.1–3.5](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=3)

## 2. AnomalyCLIP 补读与归类依据

AnomalyCLIP 学习不含具体产品类别名的通用正常、异常提示，并用整图和像素级监督学习全局与局部异常语义。Bayes-PFL 的两类提示库包含类别成分，同时对上下文和状态向量建模并采样，再用 RCA 完成局部对齐。两者可按主要改动的环节放入提示学习方向，具体差别是**提示是否依赖产品类别、是否利用当前图像的条件分布、是否多轮采样**。AnomalyCLIP 在本组用作提示学习背景文献。 [AnomalyCLIP §3.1–3.3](https://proceedings.iclr.cc/paper_files/paper/2024/file/d7b50b8ac2c781a12f26155f48310d8d-Paper-Conference.pdf#page=5) · [Bayes-PFL §3.1–3.4](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=3)

## 3. 表 1 的两组像素级结果

| 辅助训练集 → 目标测试集 | 像素级 AUROC (%) | PRO（原文表头，%） | 像素级 AP (%) |
| --- | ---: | ---: | ---: |
| VisA → MVTec AD | 91.8 | 87.4 | 48.3 |
| MVTec AD → VisA | 95.6 | 88.9 | 29.8 |

两行均来自方法原文表 1。共同配置为 OpenAI CLIP ViT-L/14-336，输入 518 × 518。论文说明表格按目标数据集类别汇总，补充材料说明对五次不同随机种子的运行结果取平均。PRO 沿用原文名称，合表时应核对定义与积分范围。 [主文 §4.1、表 1](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=6) · [补充材料 §A.1](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Qu_Bayesian_Prompt_Flow_CVPR_2025_supplemental.pdf#page=2) · [两行可导入 CSV](B-bayes-pfl-results.csv)

### 目标数据用法核验

| 核验项 | 结论及证据位置 |
| --- | --- |
| 梯度训练 | 主文披露 VisA 与 MVTec AD 互为辅助源集和目标测试集。公开代码把 `args.dataset` 送入训练 loader，另建目标验证 loader。 [主文 §4.1](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=6) · [训练数据路径](https://github.com/xiaozhen228/Bayes-PFL/blob/8f155a07e734913e021c33c469f16a1f75c60e5d/train.py#L119-L181) |
| 公开代码中的目标验证划分 | VisA 训练时验证 MVTec AD 的 `bottle`、`hazelnut`、`wood`、`zipper`、`leather`。MVTec AD 训练时验证 VisA 的 `chewinggum`、`cashew`、`pipe_fryum`、`capsules`、`candle`。验证 loader 以 `test` 模式读取目标元数据的 `test` 划分，再按类别过滤。 [两组验证类别](https://github.com/xiaozhen228/Bayes-PFL/blob/8f155a07e734913e021c33c469f16a1f75c60e5d/train.py#L168-L181) · [目标数据读取](https://github.com/xiaozhen228/Bayes-PFL/blob/8f155a07e734913e021c33c469f16a1f75c60e5d/datasets.py#L67-L100) |
| 公开代码中的模型选择与早停 | 每个 epoch 结束后在上述目标子集评估。第 1 阶段按像素级 AP 保存 EMA 检查点状态，并在切换阶段时加载该状态。第 2 阶段按图像级 AP 更新记录的检查点状态并触发早停。AP 评估使用目标像素掩码和整图标签。脚本也按固定频率写出各 epoch 权重。 [阶段切换与保存逻辑](https://github.com/xiaozhen228/Bayes-PFL/blob/8f155a07e734913e021c33c469f16a1f75c60e5d/train.py#L256-L299) · [评估实现](https://github.com/xiaozhen228/Bayes-PFL/blob/8f155a07e734913e021c33c469f16a1f75c60e5d/models/evaluate.py#L17-L81) |
| 论文表 1 的模型选择 | **未说明。** 论文给出了训练源集、默认配置、随机种子数量和聚合方式。公开测试命令要求加载指定检查点，示例路径未填写具体 epoch。公开训练命令的最大 epoch 为 30，论文写 20。现有证据不能把表 1 的五次运行追溯到具体权重与选权重记录。 [论文 §4.1](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=6) · [公开训练命令](https://github.com/xiaozhen228/Bayes-PFL/blob/8f155a07e734913e021c33c469f16a1f75c60e5d/train.sh#L3-L22) · [公开测试命令](https://github.com/xiaozhen228/Bayes-PFL/blob/8f155a07e734913e021c33c469f16a1f75c60e5d/test.sh#L2-L18) |
| 超参数与配置选择 | **目标基准用于超参数比较。** 补充材料 §B.3、图 A.2 在 MVTec AD 和 VisA 上比较提示数 B、流长 K、上下文长度 P 和状态长度 Q，并报告推荐设置。表 A.2 还比较骨干与分辨率，文字将所报最优配置用作默认值。表 1 之前是否使用了与最终测试独立的划分来确定这些设置，文中未说明。 [图 A.2 与 §B.3](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Qu_Bayesian_Prompt_Flow_CVPR_2025_supplemental.pdf#page=4) · [表 A.2 与默认配置说明](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Qu_Bayesian_Prompt_Flow_CVPR_2025_supplemental.pdf#page=5) |
| 测试时适配 | 公开测试代码加载指定权重，通过 `eval()` 和 `no_grad()` 做推理。逐图条件化和重复采样属于前向计算。查到的像素级路径未见用目标标签更新权重。 [公开测试实现](https://github.com/xiaozhen228/Bayes-PFL/blob/8f155a07e734913e021c33c469f16a1f75c60e5d/test.py#L106-L164) |

## 4. 给 D、E 的交接与讨论线索

- **D 的录入口径。** 表 1 两行记「方法原文报告」。主表检查点选择记「未说明」。协议备注分别记录公开实现使用目标测试子集的 AP，以及补充材料在两个工业基准上进行超参数比较。把这些标注带入横向表，尤其是比较相同目标集的指标时。
- **E 的候选判断。** 在 Bayes-PFL 自己表 1 的比较中，相对该表的 AnomalyCLIP，MVTec AD 的像素 AUROC 和 AP 分别高 0.7、13.8 个百分点，VisA 上分别高 0.1、8.5 个百分点。可报告「同一张表中，相对差距随指标变化」。要判断差距是否来自提示流本身，仍须核对各方法的检查点选择、超参流程及复测配置。可用统一的源域选模、同一独立目标测试集，并列报告 AUROC 与 AP 来检验。 [原文表 1](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=6)

## 5. B 的互查与 AI 使用记录

- 当前仓库可见 A 的 PR #6。C 的 Issue #3、公开分支与 PR 中暂无可供核对的 AA-CLIP 精读或实验记录。待 C 提交后，B 将按「主要模块、源与目标划分、指标层级、是否复测、对应图表」逐项回填互查结果。 [A 的 PR #6](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/pull/6) · [C 的 Issue #3](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/issues/3)
- **供第 10 节汇总的草案。** Codex 用于资料提取、初稿整理、公开代码静态核验和原创矢量绘图。已逐项对照原文图 2、表 1、补充材料和固定版本代码。B 岗成员本人理解、组员人工核验和交叉核验待确认，核验人随复核填写。
