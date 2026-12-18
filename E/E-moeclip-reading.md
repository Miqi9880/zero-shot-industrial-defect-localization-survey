# MoECLIP 精读卡（核心论文）

论文：Jun Yeong Park 等，*MoECLIP: Patch-Specialized Experts for Zero-shot Anomaly Detection*，CVPR 2026。

## 研究问题

CLIP 适配式零样本异常检测通常对所有图像块施加同一变换。MoECLIP 将这一设计称为 patch-agnostic：异常块、物体主体与背景共享同一适配器，导致细粒度异常模式被平均。论文要解决的是：在目标类别不参与辅助训练的前提下，让不同图像块选择不同的专家组合，并防止多个专家学成近似函数。

## 核心改动

- 在冻结 CLIP 视觉编码器第 6、12、18、24 层加入 Mixture-of-LoRA-Experts；路由器为每个图像块选择 Top-2 专家，按路由权重加权。
- Frozen Orthogonal Feature Separation（FOFS）在输入侧对特征空间做正交分离，迫使专家处理不同子空间。
- Simplex equiangular tight frame（ETF）损失约束专家输出方向，减少专家输出冗余；另有负载平衡损失抑制路由塌缩。
- Patch Average Aggregation（PAA）在训练和推理阶段聚合 1、3、5 窗口的邻域上下文，缓解固定图像块尺寸对小缺陷不敏感的问题。
- 图像级分支使用 Depth-wise Adapter 聚合并与正常/异常文本匹配。

## 训练目标与热图生成

- 像素分支使用 Focal Loss + Dice Loss；图像级分支使用二元交叉熵；总目标还包含 ETF 正则与专家负载平衡损失。
- CLIP 主干冻结，训练 LoRA 专家、路由器、局部投影、PAA 后投影和整图分支适配器。
- 每个尺度、每一层的图像块特征经投影后，与正常文本特征、异常文本特征分别计算余弦相似度，经二类 softmax 得到异常图；多层、多尺度异常图汇总为最终热图。
- 图像级分数由末层聚合特征经 Depth-wise Adapter 和全局平均池化后，与文本特征匹配得到。

## 原文报告结果

- MVTec AD：像素级 AUROC/AP = 92.5/45.7；图像级 AUROC/AP = 93.9/96.8。
- VisA：像素级 AUROC/AP = 95.6/26.1；图像级 AUROC/AP = 83.6/86.2。
- 论文统一设置下，MoECLIP 相比第二名平均像素 AUROC +1.1、平均像素 AP +1.7（主文表 1，PDF 第 6 页）。

## 关键消融

- 去掉 FOFS 与 ETF 损失时，MVTec AD 和 DTD-Synthetic 的像素 AUROC 从完整模型的 92.5/98.8 降至 91.6/97.8（表 2，PDF 第 8 页）。
- 去掉 PAA 后，ColonDB 像素 AUROC 从 85.4 降至 81.9，说明多尺度上下文对部分域外场景重要。
- 专家数 K 从 1 到 8 比较时性能并非单调增加；论文在 MVTec AD 上选择 K=4（图 6，PDF 第 8 页）。

## 有依据的局限

1. **目标反馈风险。** K=4 的配置选择使用了 MVTec AD 测试集结果；当 MVTec AD 是目标集时，目标测试集参与了专家数选择。论文没有给出独立验证集以隔离这一过程，其他目标基准上的配置比较与最终评测是否独立也未说明。
2. **AP 排序与 AUROC 不一致。** 在 MoECLIP 统一设置的同表对照中，MoECLIP 相对 Bayes-PFL 在 MVTec AD 上 AUROC +0.6、AP -2.7，在 VisA 上 AUROC +0.1、AP -3.1（表 1，PDF 第 6 页）。因此不能仅凭 AUROC 宣称定位全面领先。
3. **论文式 (12) 与公开实现存在评估差异。** C 岗核对公开实现时记录：工业测试把层/尺度相似度差平滑上采样求和，整图分数在评估时还与热图最大值融合。论文主表权重与公开评估代码版本的对应关系未说明。因此引用主表数值和复现实验时应分栏。

## 可直接用于第 4 节的整合段落

> MoECLIP 将零样本异常定位中的适配单位从整幅图像推进到每个图像块。其关键不只是增加 LoRA 专家数量，而是通过路由器、FOFS 与 ETF 损失共同形成“选择—分离—多样化”的约束：路由器决定图像块走向哪些专家，FOFS 减少专家输入空间重叠，ETF 损失拉开专家输出方向。局部路径再通过 PAA 聚合多尺度上下文，使热图能够覆盖不同尺寸的异常。消融说明专家冗余确实会降低定位表现：去掉 FOFS 与 ETF 后，MVTec AD 像素 AUROC 从 92.5 降至 91.6。但同一组结果也显示，MoECLIP 的 AP 并不总高于 Bayes-PFL，且专家数 K 使用了 MVTec AD 测试集选择，因此其“全面 SOTA”应限定在论文指标与配置证据边界内。
