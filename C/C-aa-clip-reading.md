# AA-CLIP 精读与公开实现核验

Ma 等，CVPR 2025。本文中的实验记录源于论文和作者发布的日志。代码为固定提交 `53db195f230442aa118c246876c94ba1c76139cc` 的静态核验。 [主文](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf) · [补充材料](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Ma_AA-CLIP_Enhancing_Zero-Shot_CVPR_2025_supplemental.pdf) · [官方实现](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/README.md)

## 精读卡

| 要点 | 核验后的内容 | 依据 |
| --- | --- | --- |
| 研究问题 | 通用 CLIP 的正常和异常描述容易混在一起，整图层面的图文匹配也难以直接给出准确的缺陷位置。 | [图 1–3、§3.1](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=4) |
| 训练阶段一 | 固定视觉侧，在文本侧前三层加残差适配器并训练输出投影。按产品类别构造两类提示，分别编码、归一化并平均成两类锚点。原文将整图 BCE、掩码 Dice 与 Focal 以及锚点内积平方写入训练目标。 | [图 4、式 (3)–(6)、补充材料表 5](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=5) · [补充材料 §A.4](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Ma_AA-CLIP_Enhancing_Zero-Shot_CVPR_2025_supplemental.pdf#page=2) |
| 训练阶段二 | 保持文本端固定。在视觉端前六层加残差适配器，把第 6、12、18、24 层的图像块输出经投影后与锚点匹配。原文采用式 (4) 的整图分类和像素分割目标。两个阶段的参数优化都在辅助域进行。 | [图 4、式 (4)、(7)、§4.1](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=6) |
| 局部与整图输出 | 原文先聚合投影后的局部特征，再与锚点打分，得分图重排、上采样。公开代码逐层匹配再融合热图。整图分支从末层图像块提取全局分数，公开工业评估另和热图峰值融合。 | [式 (3)、(7)](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=6) · [模型与工业汇总](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/model/adapter.py#L89-L112) · [评估函数](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/forward_utils.py#L233-L261) |
| 局限 | 辅助源的异常分布和适配强度影响迁移。论文结论观察到全量训练的过拟合迹象，补充图 10 表明残差比例过大或适配层过多会恶化结果。主表仅报告像素 AUROC，缺少像素 AP 和按缺陷尺寸的系统评价。 | [主文表 1](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=7) · [补充 §B.2、图 10](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Ma_AA-CLIP_Enhancing_Zero-Shot_CVPR_2025_supplemental.pdf#page=3) |

**给第 4 节的归类依据。** 训练先从同类物体的正常、异常描述中形成两个锚点，再冻结文本侧，用这组参照教会不同层的视觉图像块在共享空间中区分两类状态。将 AA-CLIP 归入 B 的「局部图文对齐」路线，文本解耦是对齐得以发挥作用的前置步骤。 [图 4 与 §3.2](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=5) · [第 4 节正文](C-section4-methods.md)

## 论文和公开实现的差异

| 核验项 | 论文 | 固定版本实现 |
| --- | --- | --- |
| 阶段一监督 | 整图 BCE、像素 Dice 与 Focal，外加解耦正则。 | 只有掩码分割损失与解耦正则。冻结视觉特征提取用修改注意力后的图像块，并加归一化的原 CLIP CLS；代码逐层重置 `loss`，最后仅对末次循环的损失反传。解耦项先取批内锚点内积的均值，再平方。优化器只更新 `text_adapter`，它包含输出投影。 [训练实现](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/train.py#L56-L100) · [文本适配模块](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/model/adapter.py#L41-L45) · [优化器](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/train.py#L262-L272) |
| 阶段二监督 | 固定先前锚点，对齐损失按式 (4) 定义。 | 锚点在 `no_grad` 中预计算。视觉优化器只更新 `image_adapter`（残差适配器、分层分割投影、独立整图投影）。整图采用二类交叉熵，另累加各层的 Focal、正常通道 Dice 和异常通道 Dice。 [阶段切换](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/train.py#L319-L356) · [训练循环](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/train.py#L130-L159) · [视觉模块](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/model/adapter.py#L27-L39) · [分割损失](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/forward_utils.py#L223-L227) |
| 像素推理 | 式 (7) 先汇总投影后的图像块特征，再进行图文匹配。 | 按层将归一化图像块与两类锚点点乘并缩放 100 倍，重排网格，取 `(异常响应 + 1 − 正常响应) / 2`，工业域用 7×7、σ=1 的高斯平滑，双线性上采样，各层热图相加。softmax 出现在训练分支。 [像素图函数](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/forward_utils.py#L196-L216) · [测试融合](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/test.py#L77-L94) |
| 整图推理 | 式 (3) 用全局图像特征与两类文本匹配。 | 末层图像块经独立投影后归一化并平均，取与异常锚点点乘后的分数。指标函数按类归一化得分，将其与热图峰值作 0.5、0.5 融合。按类使用所有该类目标样本的分数极值，是评估后处理，未见使用标签更新参数。 [模型](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/model/adapter.py#L103-L112) · [测试](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/test.py#L79-L85) · [指标函数](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/forward_utils.py#L233-L267) |

## MVTec AD、VisA 的实验记录

| 辅助训练 → 目标测试 | 2-shot | 16-shot | 64-shot | full |
| --- | ---: | ---: | ---: | ---: |
| VisA → MVTec AD | 91.0% | 91.2% | 91.6% | 91.9% |
| MVTec AD → VisA | 93.4% | 93.8% | 94.0% | 95.5% |

以上为 CVPR 主文表 1 的像素级 AUROC。OpenCLIP ViT-L/14，实际输入为 518×518，公开实现加载 OpenAI 预训练权重（ViT-L/14-336）。shot 是辅助集每个类别的样本数，论文 §4.1 写明有限样本按正常与异常 1:1 随机取样。补充 §A.2 说明采用数据集 test 划分。公开 full-shot 元数据人工可复查：MVTec AD 15 类，467 正常、1,258 异常，所有图像路径位于官方 `test`；VisA 12 类，962 正常、1,200 异常。公开评估脚本对每个类别展平像素后计算指标，再求类别平均。导入用表按两个方向、四种训练配置分八行保存。 [主文 §4.1、表 1](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=7) · [补充 §A.2](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Ma_AA-CLIP_Enhancing_Zero-Shot_CVPR_2025_supplemental.pdf#page=2) · [测试汇总](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/test.py#L202-L249) · [实验 CSV](C-aa-clip-results.csv)

**作者日志另存证据。** 固定提交的 MVTec 段显示 epoch 15 的类别均值 pixel AUC 91.882、pixel AP 45.274。日志中的 AUC 四舍五入与论文 full 数值一致。日志没有给出训练元数据、检查点标识和选取准则，也不含 VisA 结果。主表 AP 仍记「未说明」，作者日志 AP 单独保留，不能填为论文主表数值或本组复测。 [作者日志](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/results/test.log#L1-L69)

## 目标域数据使用

| 核验项 | MVTec AD 为目标 | VisA 为目标 |
| --- | --- | --- |
| 梯度训练 | 明确未使用 MVTec AD，源集为 VisA。 | 明确未使用 VisA，源集为 MVTec AD。 |
| 检查点选择、早停 | 主表未说明。脚本按 epoch 保存权重，再用目标掩码和标签逐个评估并记录。没有按目标指标自动保留最佳权重的路径。最终报告使用的 epoch 如何选择未说明。 | 主表未说明。相同的公开评估代码可用于 VisA。官方示例脚本主要复现以 VisA 为源的实验，未列以 VisA 为目标的命令。 |
| 提示、阈值及其他调参 | 对该目标的主表选择流程未说明。补充表 5–7 展示固定模板及其他目标集上的模板和描述词实验。作者 README 说默认超参来自 VisA 训练设置，参与选参的数据划分和标注未说明。主表 AUROC 无需固定阈值。 | VisA 是否作为目标集进入主表调参未说明。作者提到以 VisA **训练**所得结果设定默认值，无法从这句话确定 MVTec AD → VisA 行的调参数据及标注。 |
| 测试时适配 | 按冻结权重做前向，公开代码在 `eval()` 与 `no_grad()` 中推理，明确未执行目标域梯度更新或支持集更新。评估函数按类使用目标预测分数的极值做归一化。 | 同左。类别名用于构造锚点。按类分数归一化与掩码计分应分别记录。 |

[主文 §4.1](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=6) · [补充 §A.2、§B.1–B.2](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Ma_AA-CLIP_Enhancing_Zero-Shot_CVPR_2025_supplemental.pdf#page=2) · [官方 README](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/README.md#L36-L49) · [训练保存](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/train.py#L160-L173) · [逐权重评估](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/test.py#L161-L249) · [示例命令](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/scripts.sh)

**给 E 的讨论判断。** 表 3 的 VisA 64-shot 消融中，视觉残差方案的平均像素 AUROC 为 91.3%，加入文本残差后为 92.1%，再加入解耦损失为 92.7%。可以据此说文本侧改进在这一组辅助训练和跨域评测中提高了平均定位分数。样本数、适配幅度和局部可视化的证据见图 5、图 6、图 7。表 3 的汇总不能推导每类或每种缺陷尺寸的收益，也无法排除选模协议的影响。 [表 3、图 5–7](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=7)
