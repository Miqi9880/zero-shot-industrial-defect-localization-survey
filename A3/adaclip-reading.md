# AdaCLIP 核心论文精读记录

2026-12-08 · A3 小组研究草案。已完成 AI 辅助原文及公开代码核验。本人理解、人工核验及组内交叉核验尚未全部完成，候选讨论判断尚未冻结。全文页码按 ECVA 主文 PDF 从 1 起计，补充材料单独计页。代码固定到 `b762ac40c3f33c77e7e513e48cb436f059d456da`。下文把原文可核事实、作者归因和 AI 辅助分析分别标明。实验数字摘自论文原文报告，本阶段没有进行复现实验。见 [adaclip-results.csv](adaclip-results.csv)。

[主文](<https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/05096.pdf>) · [补充材料](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/05096-supp.pdf#page=1) · [固定版本官方实现](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/README.md)

## 研究问题与机制

| 项目 | 原文事实及定位 |
| --- | --- |
| 1. 任务与动机 | 工业质检冷启动时，新产品类别可能缺少正常样本，带掩码的缺陷样本更难收集。作者希望借助其他类别的带标注异常数据，将正常和异常模式迁移到未见类别，同时输出整图分数 $S$ 和像素级异常图 $M$。主文 pp.1–3 §1、图 1 及 p.5 §3。 |
| 2. 原始 CLIP 的不足 | 原始对比预训练对齐全局图像和文本，自然图文预训练缺少专门的异常语义和局部定位监督。直接取得的图像块特征与文本向量维度也未对齐。主文 pp.2, 4, 7 §1、§2.2、§4.4。WinCLIP 原文 pp.19607, 19609–19610 §1、§4.2 和表 8 提供局部特征的独立证据。 |
| 3. 整体结构 | 两个 CLIP 编码器的输入序列接受混合提示；图像流输出分层图像块特征并做可学习投影，文本流产生正常／异常文本嵌入。两路相似度形成像素级分数，HSF 利用异常区域信息构造整图表示。主文 pp.5–8 图 2、§4.1–4.7。 |
| 4. 静态提示 | 两条流各有按层学习的提示向量，在辅助训练中优化，跨输入共享。浅层使用可学习提示，后续层保留传播后的提示表示。论文默认深度 $J=4$、长度 $M=5$。主文 pp.6, 8–9 §4.2–4.3、式 (2)、§5.1。代码中静态向量按分支、层各自初始化。[提示层](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/method/adaclip.py#L35-L88)。 |
| 5. 动态提示 | DPG 用冻结的原始 CLIP 图像编码器取得当前图像的全局类词元表示，再分别映射成视觉、文本两路的动态提示向量，与对应静态提示逐元素相加。投影参数在辅助训练时学习。测试图像参与这一次前向计算。主文 pp.6–7 §4.3、式 (3) 与补充材料 pp.3–4 §2.1、图 1。[两路 DPG](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/method/adaclip.py#L389-L416)。 |
| 6. 图像与文本交互 | 图像编码器使用第 6、12、18、24 层的图像块表示；文本编码器接收包含目标类别名的正常／异常描述。样本的图像特征先通过 DPG 条件化文本流，两路随后通过归一化嵌入的相似度交互。公开实现还在每种状态内集成多个模板，池化并归一化文本特征。主文 pp.5–8 图 2、§4.1–4.5、§5.1。[文本模板与嵌入](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/method/adaclip.py#L146-L232)。 |
| 7. 冻结与更新 | 主文保留原 Transformer 权重，学习提示向量、DPG 的线性映射和带偏置的视觉投影。公开实现用 AdamW 更新 `text_prompter`、`visual_prompter` 中的可学习参数、`patch_token_layer`、`cls_token_layer` 和两个 `dynamic_*_prompt_generator`。原 CLIP 权重不在 optimizer 参数列表，DPG 首次图像编码也在 `no_grad` 中。主文 pp.5–7 图 2、§4.2–4.4。[优化器和保存项](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/method/trainer.py#L68-L98) · [新增模块](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/method/adaclip.py#L369-L416)。 |
| 8. 辅助训练与损失 | 源数据提供正常／异常图像、整图标签与像素掩码。图像级用 focal loss；像素级用 focal loss 和 Dice loss。公开训练代码对每层图分别计算像素 focal，并分别对异常通道与掩码、正常通道与补掩码计算 Dice，相加后与整图 focal 联合优化。来源搭配及更正见下节。主文 p.5 §3、pp.7–8 §4.5、§4.7。[训练损失](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/method/trainer.py#L103-L139) · [Focal 与 Dice 实现](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/loss.py#L21-L106)。 |
| 9. 图像级评分 | 论文 HSF 对图像块特征聚类，利用异常热图计算簇的平均异常程度，再从高异常簇提取质心并形成语义丰富的整图嵌入。与正常、异常文本做余弦相似度和二类 softmax，取异常分数。主文 pp.7–8 §4.6–4.7、图 2；补充材料 pp.3–5 §2.2、图 2 与表 3。 |
| 10. 像素级热图 | 将各层图像块投影到与文本一致的维度，以两个状态的余弦相似度作二类 softmax，取异常分量，恢复空间网格并插值，最后融合多层地图。主文 p.7 §4.4–4.5、式 (4)。公开实现在训练时逐层 softmax；数据集评估先对各层双线性插值后的 logits 取均值，再 softmax，随后用 $\sigma=4$ 高斯平滑。[相似度与空间融合](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/method/adaclip.py#L512-L548) · [评估平滑](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/method/trainer.py#L178-L200)。 |

代码中 HSF 自注与论文版有差异。该版本先按跨层异常分数取前 $\min(L,5K)$ 个位置，将这些位置的多层投影特征拼接后做逐图 K-means，汇总各簇质心，再将聚合向量与已投影的类词元按 0.2/0.8 融合后评分。论文图示和代码流程应各自引用。逐图聚类、提示生成和状态文本重编码都在当前样本的评分流程中，数据集评估为 `eval()` 与 `no_grad()`，没有执行参数更新或建立跨图目标域模型。[当前 HSF](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/method/adaclip.py#L235-L288) · [整图融合](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/method/adaclip.py#L515-L530) · [评估路径](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/method/trainer.py#L152-L188)。

## 关键消融与局限

| 实验/证据 | 原文报告 | 可支持的解读 |
| --- | --- | --- |
| 静态、动态、混合提示 | 主文 pp.11–12 §5.3、表 3。工业域像素级（AUROC，max-F1）依次为无提示（92.8，45.9）、仅静态（94.1，48.2）、仅动态（93.5，46.1）、混合（94.2，50.2），单位均为 %。图 4 给出定性例子。 | 作者认为两类提示互补。AI 辅助分析：相对仅静态，混合的像素 AUROC 提高 0.1 个百分点，max-F1 提高 2.0 个百分点。增益随指标变化，表中未给出该差异的不确定性，结论限于这些设置的工业域平均。 |
| 双分支提示 | 补充材料 p.4 表 2。工业域像素级 AUROC 仅视觉 93.9%、仅文本 93.5%、双分支 94.2%。 | 支持论文条件下双分支的比较优势，幅度依比较对象而异。 |
| HSF | 主文 p.12 表 4。工业域图像级 AUROC 86.0% → 90.2%，像素级 AUROC 93.8% → 94.2%。医学域像素级 AUROC 85.7% → 85.3%。作者在正文解释图像级提升，并在补充材料 §2.2 对簇数 K 做实验，默认 K=20。 | AI 辅助分析：HSF 的机制证据和较大增益集中在图像级。该消融对像素级收益的支持有限。公开实现中 HSF 参加整图分支，训练联合损失可能经共享特征间接影响像素分数。 |
| 提示规模与辅助数据 | 主文 pp.11–13 §5.3、图 5、表 5 和图 6。增大提示深度和长度时，性能无单调改善。表 5 的源数据多样性对照主要在医学目标集进行。 | 作者将提示变大后的下降解释为辅助数据过拟合风险，并认为更多样的辅助数据有助于迁移。不能从医学目标消融量化工业目标上的净收益。 |
| 显式局限和案例 | 主文 p.14 §6 与补充材料 p.9 §7.1、图 3。远离辅助域的测试图像可能失败，作者举出缺少明显外观偏差、依赖位置或上下文规则的逻辑异常。 | 原文支持存在该类失败。AI 辅助分析：可把「局部外观异常」和「结构关系异常」分组评测；当前证据是定性案例，缺少分组误差和比例。 |
| 掩码优化提示的演示 | 主文 p.14 §5.4 使用对应样本的真实掩码优化提示，展示于 p.12 图 4 最后两列。 | 这是有真实掩码的单图分析。常规动态提示由 DPG 前向生成，主表结果应沿常规实验协议阅读。 |

## 实验协议与公开实现

### 论文明确披露

- §3、§5.1（pp.5, 8–9）要求辅助和测试类别分离，采用 ViT-L/14@336px 骨干，训练和评估输入都改为 **518×518**，默认训练 5 个 epoch，学习率 0.01。主文 p.10 表 1 只有像素级 AUROC、max-F1 两个主表定位指标。补充材料 p.1 §1、表 1 说明使用各数据集的测试部分，分别列样本数；§6 表 9、10 给出 MVTec AD 与 VisA 的类别级结果。
- 刊载的 §5.1 与补充材料 §1 写的是 **VisA + ColonDB → MVTec AD** 和 **MVTec AD + ClinicDB → VisA**。作者仓库 `Corrections` 与 `Train` 更正为 **VisA + ClinicDB → MVTec AD** 和 **MVTec AD + ColonDB → VisA**。`Weight Preparation` 表仍显示刊载搭配，但 `test.sh` 与作者公开权重文件名采用更正后的搭配。两条记录保留刊载文字和更正两套出处。[作者 README](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/README.md) · [公开测试脚本](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/test.sh#L1-L23) · [权重文件目录](https://huggingface.co/spaces/Caoyunkang/AdaCLIP/tree/main/weights)。
- 主文 §5.3 图 5 报告提示深度／长度的域级消融并给出默认值，未交代两条主表结果各自的目标划分是否参与默认设置选择。主表未披露具体的选权重准则、检查点编号、选择集隔离情况或冻结的部署阈值。在固定预测上用目标掩码计算 max-F1 是报告指标；同一指标若回流到 checkpoint 比选，目标标签参与了模型选择。

### 公开代码实际执行

1. `train.sh` 用更正后的两种辅助搭配，明确分别向 `--testing_data` 传入 MVTec AD 或 VisA。源数据 loader 用于训练优化，目标 loader 用于评价。各数据集训练／评估 loader 都读本数据集 `meta.json` 的 `test` 键，`training` 区分训练增强路径。工业数据源和目标划分细节见 CSV。[公开训练命令](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/train.sh#L3-L11) · [两种 loader](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/train.py#L67-L89) · [加载划分](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/dataset/base_dataset.py#L32-L49) · [MVTec AD 元数据](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/data_preprocess/mvtec.py#L21-L47) · [VisA 1cls 元数据](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/data_preprocess/visa.py#L14-L46)。
2. `evaluation` 用目标像素掩码计算各类别的 max-F1。代码将同类别所有评估图上的像素展开，用 PR 曲线找最大 F1，再按类别算术平均。默认每个 epoch 评估一次，若 `metric_dict['Average']['f1_px']` 刷新最佳值则保存 `_best.pth`，并写对应指标 CSV。初始公开提交已有同样逻辑。[像素 F1 与跨类平均](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/tools/metrics.py#L14-L51) · [掩码与类别评估](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/method/trainer.py#L178-L224) · [选择检查点](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/train.py#L96-L127) · [默认验证频率](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/train.py#L154-L161) · [初始版本训练脚本](https://github.com/caoyunkang/AdaCLIP/blob/ba1043b954ac6f3d8b1ab2b51361503c121249b5/train.py#L96-L127)。
3. `test.sh` 分别加载 `pretrained_visa_clinicdb.pth` 和 `pretrained_mvtec_colondb.pth` 后评估对应工业目标集。数据集评分时用于计算 max-F1 的各类最佳阈值未写回模型或部署配置。公开 `train.sh` 还列有包含两个目标数据集的全数据演示命令，该配置独立于上述两条。[加载后评估](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/test.py#L68-L111) · [两个固定权重文件名](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/test.sh#L1-L23) · [全数据演示](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/train.sh#L13-L18)。

### 证据边界

- **两种公开训练命令均使用目标域进行模型选择。** 使用目标数据集的测试部分及像素标注，准则是类别平均像素级 max-F1。目标掩码没有参与这两条命令的梯度训练；但它们影响保存哪个模型，因此影响同一检查点报告的其他指标。
- **论文主表的选权重方式为「未说明」。** README 明示公开权重的结果可与论文数字有版本差异；公开资料支持权重名称和辅助搭配，但缺少逐行关联表 1 的训练日志、checkpoint 标识或其他可追溯映射。不能把公开脚本的选择路径直接归给表 1，也不能从名称确认发布权重具体在哪个 epoch、用哪一轮运行得到。两条主表数据先保留为原文报告，并附该协议注释。[作者 README 的 Train、Test、Main Results](https://github.com/caoyunkang/AdaCLIP/blob/b762ac40c3f33c77e7e513e48cb436f059d456da/README.md) · [论文表 1](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/05096.pdf#page=10)。
