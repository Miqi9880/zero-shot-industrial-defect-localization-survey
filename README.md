# 基于视觉语言模型的零样本工业缺陷定位综述

计算机视觉期末课程论文 · 五人协作

**研究问题**　面对训练阶段未见过的工业产品，视觉语言模型怎样从判断一张图是否有缺陷，进一步做到指出缺陷在哪里？局部视觉特征、异常提示和图文对齐各能解决什么问题？

**综述范围**　聚焦二维工业图像中的像素级缺陷定位，主要比较 MVTec AD 和 VisA。本文采用跨数据集的零样本设定，允许使用其他数据集进行辅助训练。核验时分别记录目标数据是否用于训练、模型选择、调参或测试时适配。图像级指标用于补充说明整图检测性能。

**理论基础**　从 CLIP 的图文对比预训练和基于文本提示的零样本分类出发，再说明后续方法如何将图像块与正常、异常文本匹配，以生成像素级缺陷热图。[Radford 等，*Learning Transferable Visual Models From Natural Language Supervision*（ICML 2021）][clip]

## 五人分工

每人精读一篇核心论文，核对一篇补充文献，并主责一项跨论文的产出。下面用 A–E 指代五位成员。

| 成员 | 主责章节 | 核心论文 | 交付与验收 |
| --- | --- | --- | --- |
| **A · 选题与统稿** | 第 1、2、9 节，维护第 10 节参考文献 | [AdaCLIP（ECCV 2024）][adaclip] | 写清像素级定位任务、零样本定义与文献选择依据。第 2 节从 [CLIP 原论文][clip] 和早期基线 [WinCLIP][winclip] 讲起。精读时说明静态提示和动态提示各自的作用。维护提纲和 `references.bib`，最后统一术语、图表引用和总结。 |
| **B · 方法分类** | 第 3 节 | [Bayes-PFL（CVPR 2025）][bayes] | 自己绘制方法分类图，标明各方法改动的环节、使用的信号和想解决的问题。五篇核心论文都能落到图中。补读 [AnomalyCLIP][anomalyclip]。 |
| **C · 代表性方法分析** | 第 4 节 | [AA-CLIP（CVPR 2025）][aaclip] | 用五人的精读材料写成按方法路线组织的正文。说明代表方法的核心结构、更新的参数、训练目标和热图生成方式。用 AA-CLIP 的两阶段设计说明异常文本表示如何用于图像块定位。补读 [DLVP-CLIP][dlvp]。 |
| **D · 数据集与实验比较** | 第 5、6 节 | [FE-CLIP（ICCV 2025）][feclip] | 写数据集与指标，汇总全组原创比较表。逐行核对数据集、训练条件、目标数据的使用方式、指标与结果来源。摘录一组 FE-CLIP 的频率模块消融结果供讨论使用。补读 [MVTec AD][mvtec]。 |
| **E · 综合讨论与未来方向** | 第 7、8 节，汇总第 10 节 AI 辅助使用说明 | [MoECLIP（CVPR 2026）][moeclip] | 结合比较表和消融实验，分析目标数据的使用方式、原文与复测的差异是否会影响方法比较。提出 2–3 个能追溯到文献证据的研究问题，汇总五人的 AI 使用和人工核验记录。补读 [VisA][visa]。 |

分类图初稿可以从三条路线入手。**提示学习**涵盖 AdaCLIP 与 Bayes-PFL，**异常文本与图像块对齐**以 AA-CLIP 为代表，**局部视觉特征增强**涵盖 FE-CLIP 与 MoECLIP。分类依据是各论文的主要改动，跨分支的组件可以在图注或正文中标注。

## 共享文献表与核验

在同一张共享表里维护精读卡和实验记录。各人负责录入自己论文的内容，再由另一位成员核对。

1. **一张精读卡。** 记录研究问题、核心改动、训练目标、热图生成方式和一条有依据的局限。附原文的章节、图号或表号，并提供一段可供第 4 节整合的文字。
2. **两组实验记录。** 优先摘录 MVTec AD 和 VisA 的像素级结果。每行记录方法、辅助训练集及其标注、目标测试集、骨干与输入分辨率、指标与数值、目标数据的使用方式、结果来源及页码或表号。
3. **一条讨论判断。** 写清观察、证据和成立条件。例如同一方法在 AUROC 和 AP 上的相对表现是否一致，或小缺陷定位的改进是否有分组结果或消融证据。

**目标数据的使用方式。** 核对目标数据是否用于选择模型或检查点、决定早停轮次、选择提示、调阈值或其他超参数，以及测试时是否有额外适配。对每项记“使用”“明确未使用”或“未说明”。若有使用，记录所用数据划分、是否利用标注、实际用途及原文位置。核验尚未完成的字段标为“待核对”。

**结果来源。** 每个数值标记为“该方法原文报告”“后续论文转引”或“复测”。转引尽量追溯到原始表格。复测注明执行者、权重来源（官方权重或重新训练）和实际评测配置。

| 方法 | 辅助训练集 → 目标测试集 | 像素级 AUROC | 像素级 AP | 目标数据用于模型选择或调参 | 结果来源 |
| --- | --- | ---: | ---: | --- | --- |
| Bayes-PFL | MVTec AD → VisA | 95.6% | 29.8% | 待核对 | 方法原文报告，[表 1 与实验设置][bayes-table] |

主比较表以**像素级 AUROC**为共同指标，按论文报告情况补充像素级 AP 或区域重叠指标。D 和 E 可以先核对 [MoECLIP 表 1][moe-table] 中采用统一设置的对照，再检查 [FE-CLIP 表 2][fe-table] 的评测条件。直接比较和排序应建立在评测协议可比的基础上。第 7 节可以追问两个问题：哪些方法用目标域数据选检查点或调参，使用的是哪个数据划分？对同一组方法采用统一协议复测时，原文报告的性能差距是否仍然成立？协议细节缺失时，在结论里注明证据限制。

## 一周协作安排

| 时间 | 一起完成的事 | 交付 |
| --- | --- | --- |
| **第 1 天** | 确定研究问题、零样本定义、五篇核心论文和共享表字段。选用 LaTeX 时，由 A 建立 `main.tex` 与 `references.bib`，每位成员维护各自的章节文件。 | 提纲、分工表、共享表样例行 |
| **第 2–3 天** | 各自精读并填表。按 **A 查 B、B 查 C、C 查 D、D 查 E、E 查 A** 的顺序互查方法描述、训练设置、目标域模型选择与调参，以及实验数字的来源。 | 五张核验过的精读卡、实验记录、讨论素材 |
| **第 4 天** | B 带分类草图，D 带比较表初稿，E 带讨论提纲。全组确认分类依据、可比的结果，以及正文要论证的两三条结论。 | 分类图方案、可比结果、讨论提纲 |
| **第 5–6 天** | 各负责人写正文，交叉检查方法分类、实验结果和讨论结论之间的引用。每人同步记录 AI 辅助用途和人工核验方式。 | 全文初稿与 AI 使用记录 |
| **第 7 天** | A 合稿并统一术语和引用。全组通读分类图、比较表和综合讨论，逐项核对证据、参考文献与附表。 | 可提交的论文终稿 |

## 交稿检查

- [ ] 论文结构覆盖课件要求的十节。
- [ ] 核心论文至少 5 篇，覆盖 2024–2026 年的相关会议工作，参考文献总数至少 10 篇。
- [ ] 分类图由小组自行设计，各方法的归类有明确依据。
- [ ] 比较表由小组自行整理，每个实验结果都标明出处、评测条件、目标数据的使用方式，以及是原文报告、转引还是复测。
- [ ] 综合讨论比较方法核心区别、评测公平性和共同瓶颈，并提出 2–3 个有证据的未来研究问题。
- [ ] 附上 AI 辅助使用说明表，记录使用环节、用途、人工核验方式与核验人。

[clip]: https://proceedings.mlr.press/v139/radford21a.html
[adaclip]: https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/05096.pdf
[bayes]: https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf
[aaclip]: https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf
[feclip]: https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf
[moeclip]: https://openaccess.thecvf.com/content/CVPR2026/papers/Park_MoECLIP_Patch-Specialized_Experts_for_Zero-shot_Anomaly_Detection_CVPR_2026_paper.pdf
[winclip]: https://openaccess.thecvf.com/content/CVPR2023/papers/Jeong_WinCLIP_Zero-Few-Shot_Anomaly_Classification_and_Segmentation_CVPR_2023_paper.pdf
[anomalyclip]: https://proceedings.iclr.cc/paper_files/paper/2024/hash/d7b50b8ac2c781a12f26155f48310d8d-Abstract-Conference.html
[dlvp]: https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_DLVP-CLIP_Enhancing_Fine-Grained_Zero-Shot_Anomaly_Detection_via_Dynamic_Local_Visual_CVPR_2026_paper.pdf
[mvtec]: https://openaccess.thecvf.com/content_CVPR_2019/papers/Bergmann_MVTec_AD_--_A_Comprehensive_Real-World_Dataset_for_Unsupervised_Anomaly_CVPR_2019_paper.pdf
[visa]: https://www.ecva.net/papers/eccv_2022/papers_ECCV/html/2149_ECCV_2022_paper.php
[bayes-table]: https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=6
[moe-table]: https://openaccess.thecvf.com/content/CVPR2026/papers/Park_MoECLIP_Patch-Specialized_Experts_for_Zero-shot_Anomaly_Detection_CVPR_2026_paper.pdf#page=6
[fe-table]: https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=6
