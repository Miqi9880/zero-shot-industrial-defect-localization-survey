# 4. 代表性方法分析

第 3 节按方法在定位流程中主要修改的环节分类。本节沿用提示学习、局部图文对齐、局部视觉特征增强的顺序。五种方法均借助辅助域的异常标注学习适配组件，再对目标数据集进行预测。图像级分数判断整图是否有缺陷，像素级热图则要保留缺陷的位置和范围。两种输出可以共享图像块特征，也可以采用不同的聚合方式。以下分别说明训练时标签怎样进入损失、推理时局部匹配怎样形成热图。目标域用于选权重或调参的证据及性能数值在第 6 节按各自协议比较。

## 4.1 提示学习

这一类方法主要改变正常与异常的语言描述。设某个图像块与两类文本表示分别得到一个相似度。提示改变相似度的参照方向，从而影响同一图像块在热图上的异常响应。普通图像中的正常纹理也可能得到较高异常响应，因此，学习到的表示既要覆盖不同外观的异常，又要保留正常外观的信息。AdaCLIP 通过共享提示与逐图提示实现这种适配。Bayes-PFL 对提示分布建模，融合多个可能的语言解释。

### AdaCLIP

AdaCLIP 在冻结的 CLIP 视觉和文本编码器中插入静态和动态提示。静态提示是在辅助数据上学习的参数，同一组向量可服务于不同输入。动态提示则先由冻结的视觉编码器提取当前图像的全局表示，再由可训练投影生成逐图向量。两类提示分别注入视觉与文本 Transformer，使同一产品类别下的正常和异常表示也能随待测图像变化。可训练部分还包括视觉特征向文本空间对齐的投影。该机制在推理时根据单张输入生成提示，参数更新发生在辅助域训练阶段。 [Cao 等，图 2、§4.1–4.5](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/05096.pdf#page=4)

像素分支从多层提取图像块，将其投影并与正常和异常文本做余弦匹配，对两类响应归一化后取异常通道，恢复空间布局并融合多层热图。源域掩码用于 Focal 和 Dice 损失，分别强调难分像素、约束预测区域与真实缺陷区域的重叠。整图分支使用混合语义融合（HSF）。论文将图像块聚类，依据热图估计各簇的异常程度，再用高分簇的中心构造语义特征，与两类文本匹配得到图像分数，用源域整图标签计算 Focal 损失。投影影响局部匹配，HSF 则在像素图已生成后为整图评分聚合区域信息。 [Cao 等，§4.5–4.7、式 (4)](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/05096.pdf#page=7)

动态提示来自整张图像的全局向量，主文消融按域汇总，难以据此判断微小缺陷是否持续受益。表 3 中混合提示相对仅静态提示的工业域变化在 AUROC 和 max-F1 上幅度不同，说明单一指标不足以表征热图的全部变化。A 岗交接另记录了公开训练脚本以目标测试集像素 max-F1 选权重的行为，主文表 1 的权重是否经过该流程仍未说明。 [Cao 等，§5.3、表 3](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/05096.pdf#page=12) · [A 岗交接](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/7112917c6b0500ccb3c0eb03cd7b62159f4d2c51/A3/adaclip-handoff.md)

### Bayes-PFL

Bayes-PFL 为正常与异常分别建立提示库。每个提示包含上下文、状态和类别名。概率提示流以图像的全局特征为条件产生逐图上下文分布，并用可学习向量分别产生跨图像共享的正常、异常状态分布。采样得到的向量加入提示库，形成多组正常、异常文本。CLIP 原有权重冻结，训练提示库、提示流、残差跨模态注意力（RCA）及相关投影和聚合模块。训练用辅助数据的整图标签计算交叉熵，用像素掩码计算 Focal 和 Dice。提示间的正交约束鼓励同类表示多样化，概率目标中的分布正则约束提示空间，分类和定位损失使采样得到的提示与任务相关。 [Qu 等，图 2、§3.1–3.3 与 §3.6](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=3) · [补充材料 §A.1](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Qu_Bayesian_Prompt_Flow_CVPR_2025_supplemental.pdf#page=2)

组内核验的公开训练脚本还有阶段切换。第一阶段联合优化提示、分类、分割和正则项，第二阶段只更新分类相关的映射与融合组件，以整图分类损失训练。公开脚本用目标子集的像素 AP 选择第一阶段权重，用图像 AP 决定第二阶段选模与早停。主表权重的实际选取流程未说明。 [B 岗核验](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/4054e8d6441a1cbe5c94c17142b83c197ecd2e9c/B/B-Bayes-PFL-reading.md) · [官方训练脚本](https://github.com/xiaozhen228/Bayes-PFL/blob/8f155a07e734913e021c33c469f16a1f75c60e5d/train.py#L231-L299)

定位时，RCA 以投影后的局部图像块为条件细化文本嵌入。对每层、每个提示项和每轮采样，将归一化后两类文本与图像块匹配，上采样并做二类 softmax，最后平均热图。整图分支把原始 CLS 全局特征与多层图像块汇总特征相加，再与采样文本匹配，所得预测与热图最大值相加。AdaCLIP 的逐图投影为每张图生成一组动态提示，Bayes-PFL 则在逐图条件下采多组提示，并用局部视觉特征细化文本。提示覆盖面的增加伴随重复匹配的时间成本，表 3 记录了采样次数与推理耗时的变化。 [Qu 等，§3.4–3.6、式 (10)–(12)](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=5) · [表 3](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=8)

## 4.2 局部图文对齐

### AA-CLIP

CLIP 的整图预训练善于表达物体类别，同类产品的正常和异常文本却可能在嵌入空间内高度相似。AA-CLIP 把训练拆成两个阶段，先建立可区分两种状态的语言参照，再让待定位的图像块向这一参照对齐。两个阶段均保留预训练 CLIP 权重，通过浅层残差适配器及新增投影更新表达。适配器输出先匹配原始特征的范数，再与原特征加权混合。这样可以限制适配幅度。 [Ma 等，图 3–4、§3.1–3.2、式 (1)–(2)](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=4)

第一阶段固定视觉端，更新文本端前三层的残差适配器和文本输出投影。用产品类别、正常与异常状态描述和提示模板构造两组句子，分别编码并聚合成正常和异常锚点。论文用整图标签和像素掩码对齐文本与视觉特征。分类损失采用二元交叉熵，分割损失采用 Focal 和 Dice。解耦正则惩罚两类锚点内积的平方，使其趋向正交，减弱两种状态的混淆。固定版本的公开实现第一阶段实际使用掩码分割损失和解耦正则，图像 CLS 特征加到图像块上参与匹配，第一阶段没有单独的分类损失。 [Ma 等，§3.2、式 (3)–(6)](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=5) · [官方训练实现](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/train.py#L56-L100)

第二阶段固定已学得的文本端，以锚点监督局部视觉适配。论文在视觉编码器前六层加入残差适配器，从第 6、12、18、24 层取图像块特征，经可训练投影对齐到文本维度。整图损失约束全局判别，像素掩码让缺陷位置更接近异常锚点、正常位置更接近正常锚点。论文式 (7) 写的是投影特征求和后匹配，再将分块响应上采样。公开实现中，每层分别匹配，取异常与正常相似度的差构建热图，做高斯平滑和双线性上采样，再把各层热图相加。独立的图像分支将最后一层图像块投影、归一化并平均，与异常锚点匹配。工业评估脚本将这一分数和热图最大值等权融合。 [Ma 等，§3.2、式 (7) 与 §4.1](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=6) · [官方热图函数](https://github.com/Mwxinnn/AA-CLIP/blob/53db195f230442aa118c246876c94ba1c76139cc/forward_utils.py#L196-L216) · [官方实现核验](C-aa-clip-reading.md)

与 Bayes-PFL 在前向推理中用图像块细化文本表示相比，AA-CLIP 在第二阶段用固定的、按类别构造的文本锚点监督视觉适配，把对齐的主要参数更新放在视觉侧。论文表 3 的 VisA 训练、每类 64 样本消融支持文本残差适配和解耦正则在该设置下的收益。图 7 记录同时更新两侧时在 MVTec AD 上的表现下降。论文也指出全量辅助训练出现过拟合迹象，因此增加数据或适配强度的收益仍需按目标域和指标检查。 [Ma 等，§4.4、表 3、图 7、结论](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=7)

## 4.3 局部视觉特征增强

这一类设计主要改变参与图文匹配的视觉特征。工业缺陷可能表现为细微纹理差异，也可能跨越多个图像块。FE-CLIP 强调频率信息和局部纹理，MoECLIP 针对不同图像块分配不同的特征适配，并用邻域聚合纳入空间上下文。

### FE-CLIP

FE-CLIP 在冻结的 CLIP 视觉编码器多个区段的输出中加上两条频率适配路径。频率感知特征提取（FFE）把图像块网格分成互不重叠的窗口，对窗口做离散余弦变换（DCT），再经线性变换与 GELU、逆 DCT 把处理后的特征送回空间域。局部频率统计（LFS）采用滑动窗口 DCT，把各频率响应沿频率组求均值，再经卷积与 GELU 形成局部统计特征。两路结果与原始图像块加权融合。原文 §3.2 还描述了用于局部图文维度对齐的可学习线性投影，§4.2 的训练说明仅列 FFE 与 LFS 为可学习部分，投影是否参加表 2 对应训练待确认。 [Gong 等，图 2–4、§3.2–3.4、式 (2)](https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=4) · [§4.2](https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=5)

文本侧使用固定的正常物体和损坏物体描述。像素分支将各区段的融合图像块映射到文本维度，与两类文本计算余弦相似度和异常概率，再平均各区段异常图。像素训练将异常图上采样，用源域掩码计算 Focal 和 Dice。整图分支使用各区段的 CLS token 和冻结的 CLIP 投影匹配文本，再平均分数，以整图标签计算二元交叉熵。表 3 用卷积适配器以及 FFE、LFS 的单用与合用比较频域设计。作者同时指出，有些形变没有显著的局部频谱差异，频率特征对这类缺陷的帮助可能较弱。 [Gong 等，式 (1)–(5)、表 3、§4.5](https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=7)

### MoECLIP

MoECLIP 在冻结的 CLIP 视觉编码器第 6、12、18、24 层输出加入低秩专家。默认配置有四个专家，线性路由器为每个图像块选权重最高的两个。每位专家在冻结正交特征分离（FOFS）指定的输入子空间上操作，更新低秩矩阵的输出侧。路由加权得到的适配结果先对齐特征范数，再与原特征做残差混合。训练联合更新路由、专家可学习矩阵、图文投影和整图分支适配器。专家输出的等角紧框架（ETF）损失约束输出方向的相似度，负载平衡损失抑制路由长期集中于少数专家。 [Park 等，图 2、§4.2–4.4、式 (4)–(9)](https://openaccess.thecvf.com/content/CVPR2026/papers/Park_MoECLIP_Patch-Specialized_Experts_for_Zero-shot_Anomaly_Detection_CVPR_2026_paper.pdf#page=3)

局部路径用无参数的图像块均值聚合（PAA）处理 1、3、5 三种窗口，将专家适配后的局部特征扩展为不同空间尺度。各层、各尺度经线性投影后，与冻结文本编码器得到的正常和异常提示表示匹配，再经上采样与二类 softmax 得到异常图。整图分支对末层的聚合特征用深度可分离的一维卷积适配器处理，再整体平均并与文本匹配。监督来自辅助集掩码与整图标签，分别采用 Focal 加 Dice 与二元交叉熵，另加上述两个专家正则。FE-CLIP 对所在层的各局部位置应用同一种频率处理，MoECLIP 则按图像块改变专家组合。图 6 中增加专家数量并未带来单调收益，四个专家的选择来自 MVTec AD 的消融，跨目标域的最佳数量仍有待验证。 [Park 等，§4.5–4.7、式 (10)–(16)、§5.4 图 6](https://openaccess.thecvf.com/content/CVPR2026/papers/Park_MoECLIP_Patch-Specialized_Experts_for_Zero-shot_Anomaly_Detection_CVPR_2026_paper.pdf#page=5) · [图 6](https://openaccess.thecvf.com/content/CVPR2026/papers/Park_MoECLIP_Patch-Specialized_Experts_for_Zero-shot_Anomaly_Detection_CVPR_2026_paper.pdf#page=8)

公开实现的工业测试对各层、各尺度的正常和异常相似度取差，平滑并上采样后将热图求和。整图分数在评估时还和热图最大值融合。这里按论文式 (12) 描述训练和模型设计，按固定版本代码记录测试聚合，主表权重与评估代码版本的对应未说明。 [官方推理入口](https://github.com/CoCoRessa/MoECLIP/blob/f9b2574f3527f7b0e6d470cf31df32276f7302c8/test.py#L85-L114) · [相似度图与指标实现](https://github.com/CoCoRessa/MoECLIP/blob/f9b2574f3527f7b0e6d470cf31df32276f7302c8/forward_utils.py#L193-L261)

### 补充对照 DLVP-CLIP

DLVP-CLIP 从原始 CLIP 视觉编码器取得 CLS 注意力，选取注意力最高的局部图像块。多模态局部提示模块将这些局部表示映射为逐图提示并注入视觉和文本 Transformer。高低频分解模块用离散小波变换处理局部特征，将重构后的特征用于逐层像素图文匹配，最终平均各层的异常响应。整图分支融合 CLS 与汇总后的局部嵌入。它与 AdaCLIP 的对照在于逐图提示所依赖的视觉输入从全局扩展为局部，与 FE-CLIP 的对照在于用小波子带显式区分结构和细节。VisA 表 5(a) 的全局 token 与局部选择对照表明，图像级及像素级 AUROC 的变化幅度不同。将这一结果用于讨论局部提示时，应保留对照配置与指标层级。 [Zhang 等，图 2、§3.2–3.4、表 5](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_DLVP-CLIP_Enhancing_Fine-Grained_Zero-Shot_Anomaly_Detection_via_Dynamic_Local_Visual_CVPR_2026_paper.pdf#page=3) · [表 5](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_DLVP-CLIP_Enhancing_Fine-Grained_Zero-Shot_Anomaly_Detection_via_Dynamic_Local_Visual_CVPR_2026_paper.pdf#page=7)

总体来看，提示学习改变像素匹配所依赖的文本参照，两阶段对齐改变文本与局部视觉表示的训练顺序，局部特征增强则改变每个位置实际送去匹配的视觉信息。三条路线都能影响同一张热图，但源域监督、目标域选权重与输出聚合的差异也会改变测得的定位表现。第 6 节据此按评测条件比较数值，第 7 节再用同一论文内的消融分析组件的作用。
