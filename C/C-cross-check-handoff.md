# C 岗交叉核验与章间交接

截至 2026-12-10。组内依据为 [Issue #3](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/issues/3)、[A 的 PR #6](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/pull/6)、[B 的 PR #7](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/pull/7) 和 [D 的 Issue #4](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/issues/4)。

## 给 D 的 FE-CLIP 回填核验

已独立对照 FE-CLIP 刊载正文。仓库当前只有 `main` 和 A、B 分支，D 的 Issue 没有附件或评论，未找到 D 版精读卡或共享表。因此以下为可直接回填的核验底稿。逐项比对 D 原稿及在共享表回填，待 D 提供版本和链接后完成。

| 核验项 | 可回填结论 | 原文位置 |
| --- | --- | --- |
| 结构 | 冻结 CLIP。FFE 对不重叠局部窗口做 DCT、线性变换与 GELU、逆 DCT。LFS 从滑动 DCT 提取频率局部均值，经卷积及 GELU。两路与原特征融合。局部图用文本匹配后在四个区段平均。整图使用 CLS、冻结的 CLIP 投影和跨区段平均。 | [图 2–4、§3.2–3.4、式 (1)–(3)](https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=4) |
| 更新范围 | §3.2 写局部图文匹配使用单个可学习的 FC，§4.2 写仅 FFE/LFS 参数可学习。共享表建议同时保留两处的描述，实际 FC 在主表训练中是否更新待核验。 | [§3.2](https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=4) · [§4.2](https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=5) |
| 监督与配置 | 源域整图标签用于 BCE，源域像素掩码用于上采样异常图的 Focal 与 Dice。骨干 CLIP ViT-L/14@336px，主文未说明实际训练及推理 resize；336px 是所报骨干的配置名。Adam 9 epochs、学习率 5e-4、总 batch size 16，结果平均五次，再按数据集子集汇总。 | [§3.5、§4.2、式 (4)–(5)](https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=5) |
| VisA → MVTec AD | 使用 VisA test 作辅助训练。方法原文报告像素 **AUROC 92.6%、PRO 88.3%**。目标定位用可获得掩码的评估数据，主表未列目标划分清单。 | [§4.2、表 2](https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=6) |
| MVTec AD → VisA | 使用 MVTec AD test 作辅助训练。方法原文报告像素 **AUROC 95.9%、PRO 92.8%**。目标定位用可获得掩码的评估数据，主表未列目标划分清单。 | [§4.2、表 2](https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=6) |
| 指标名称 | 表 1 的 AP 属图像层级。表 2 的像素指标只有 AUROC 和 PRO，像素 AP 未报告。PRO 保留原文写法，积分范围和归一化协议未说明。 | [§4.1、表 1–2](https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=6) |
| 目标信息 | 两个方向均以另一数据集作训练源。检查点选择和早停、提示选择过程、阈值和其他超参涉及目标数据的情况均未说明。主文描述固定通用提示及前向计算流程，未披露额外测试时适配步骤。两工业目标用于论文内模块与变换对照，主表配置与独立调参划分关系未说明。 | [§3.2、§4.2、表 3–4](https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=7) |

## 给 B 的归类核对

采用 PR #7 固定版本的顺序和名称。4.1 提示学习（AdaCLIP、Bayes-PFL），4.2 局部图文对齐（AA-CLIP），4.3 局部视觉特征增强（FE-CLIP、MoECLIP）。DLVP-CLIP 只作为 4.3 的局部提示和频率处理补充。Bayes-PFL 的 RCA、AdaCLIP 的分层投影可标在对齐节点，AA-CLIP 的第一阶段锚点连接文本端，MoECLIP 的 PAA 连接多尺度图像块。AA-CLIP 公开代码在阶段一未使用整图分类损失，图注宜注明论文结构与公开实现的证据层次。等 B 回看分类名称与图中标签、各核心论文精读人确认对应段落。 [PR #7 的分类初稿](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/4054e8d6441a1cbe5c94c17142b83c197ecd2e9c/B/B-section3-draft.md) · [第 4 节正文](C-section4-methods.md)

## 给 D、E 的证据与讨论判断

| 观察 | 条件与结论边界 | 依据 |
| --- | --- | --- |
| AA-CLIP 文本残差和解耦改善平均定位。 | VisA 每类 64 样本训练的表 3，加入文本适配后 91.3→92.1%，加解耦后 92.1→92.7%，均为平均像素 AUROC。图 7 同步单阶段训练在 MVTec AD 得 90.1% 像素 AUROC，图标注下降 1.8 个百分点。图 6 的热图可作为漏检与定位对照示例，欠缺按尺度分组和对假阴性频率的定量统计。 | [表 3、图 6–7](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=7) |
| FE-CLIP 频率分支在该组实验中互补。 | 表 3 的卷积对照、FFE、LFS、双分支分别为 MVTec AD 89.0/85.1、90.6/86.2、91.5/87.1、92.6/88.3，VisA 94.8/89.8、95.1/91.3、95.5/91.8、95.9/92.8。每对数值为像素 AUROC/PRO（%）。合用对比 LFS 单用，两目标集 AUROC 分别增 1.1、0.4 个百分点，PRO 增 1.2、1.0 个百分点。DCT 与 FFT 在表 4 的相对高低随数据集和指标变化。§4.5 给出频谱差异不足的形变例作为可能的失效条件，该例是作者的说明，未报告实际失败率。 | [表 3–4、§4.5](https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=7) |
| MoECLIP 的专家分离与邻域聚合有同论文消融支持。 | MVTec AD 表 2，完整模型 92.5% 像素 AUROC，去 FOFS 与 ETF 为 91.6%，去 PAA 为 92.1%。图 6 的专家数消融也使用 MVTec AD，须记录目标数据用于配置对照，独立调参划分未说明。补充表 15 可列定位困难类，例如 VisA macaroni2 像素 AUROC 96.6% 但 AP 1.7%，二者刻画不同性质。 | [表 2、图 6](https://openaccess.thecvf.com/content/CVPR2026/papers/Park_MoECLIP_Patch-Specialized_Experts_for_Zero-shot_Anomaly_Detection_CVPR_2026_paper.pdf#page=8) · [补充 §C.1、表 15](https://openaccess.thecvf.com/content/CVPR2026/supplemental/Park_MoECLIP_Patch-Specialized_Experts_CVPR_2026_supplemental.pdf) |
| 同一张表中，像素 AUROC 更高的方法不一定有更高 AP。 | MoECLIP 表 1，MVTec AD 上 MoECLIP 为 92.5/45.7，作者重训的 AA-CLIP 为 91.6/45.4；VisA 上二者为 95.6/26.1 与 94.7/24.2。同表 Bayes-PFL 的 AP 分别为 48.4、29.2，均高于 MoECLIP，AUROC 则分别为 91.9、95.5。三者需标注各自权重来源。重训者为论文作者，只有 † 的 AdaCLIP、AA-CLIP 是该文按设置重训；Bayes-PFL 使用官方权重。AA-CLIP CVPR 2025 原文表 1 和 MoECLIP 的 AA-CLIP 重训使用各自的结果标签及配置，尤其保留两篇 VisA 的 95.5 和 94.7。 | [MoECLIP 表 1](https://openaccess.thecvf.com/content/CVPR2026/papers/Park_MoECLIP_Patch-Specialized_Experts_for_Zero-shot_Anomaly_Detection_CVPR_2026_paper.pdf#page=6) · [补充 §B.2](https://openaccess.thecvf.com/content/CVPR2026/supplemental/Park_MoECLIP_Patch-Specialized_Experts_CVPR_2026_supplemental.pdf) |
| 目标数据的打分和选权重须逐项登记。 | A、B 的固定脚本核验发现 AdaCLIP、Bayes-PFL 有目标域标签参与检查点选择的路径。AA-CLIP 公开脚本对每个权重评分，主表选权重流程未说明。三种情形分别保留。若要量化影响，应在相同源域、骨干和预设预算下，比较仅源域选模和带标注目标验证选模，并用同一独立目标测试集评价；现有代码不足以给出偏差数值。 | [A 岗交接](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/7112917c6b0500ccb3c0eb03cd7b62159f4d2c51/A3/adaclip-handoff.md) · [B 岗核验](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/blob/4054e8d6441a1cbe5c94c17142b83c197ecd2e9c/B/B-Bayes-PFL-reading.md) · [AA-CLIP 核验](C-aa-clip-reading.md) |

## DLVP-CLIP 补读

- **方法与监督。** SLFS 读取原始视觉编码器 CLS 对图像块的注意力并取 Top-K 局部块。MLoP 用不同线性投影得到视觉、文本提示，逐层注入双编码器。HFD 用 DWT 拆出低频近似和高频细节，分别投影后逆变换并残差融合。分层局部特征与正常、异常文本匹配，上采样并做 softmax 得到定位图。整图把多层局部汇总特征和 CLS 相加再匹配。训练用整图 BCE 和逐层掩码 Focal、Dice。 [图 2、§3.2–3.5、式 (3)–(17)](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_DLVP-CLIP_Enhancing_Fine-Grained_Zero-Shot_Anomaly_Detection_via_Dynamic_Local_Visual_CVPR_2026_paper.pdf#page=3)
- **支持的论点。** 在 VisA 上，表 5(a) 用全局 token 的 I/P-AUROC 为 85.6/95.6，SLFS 为 87.9/95.7。同表 5(b) 的 Sobel 对照为 86.7/95.2，HFD 为 87.9/95.7。表 4 不用 HFD 到使用 HFD，MVTec AD 像素 AUROC 89.5→90.4%，VisA 为 95.3→95.7%。图 4 显示了有无 DLVP 的边界差异，注意力对未覆盖位置的依赖可由表 6 的 Top-K 对照说明。主文 §4.1 明确 MVTec AD 以 VisA 为辅助源、VisA 以 MVTec AD 为辅助源。补充 §C 进一步说明使用的 test 数据，检查点选择仍未披露。 [主文 §4.1、表 2–6、图 4](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_DLVP-CLIP_Enhancing_Fine-Grained_Zero-Shot_Anomaly_Detection_via_Dynamic_Local_Visual_CVPR_2026_paper.pdf#page=7) · [补充 §A、§C](https://openaccess.thecvf.com/content/CVPR2026/supplemental/Zhang_DLVP-CLIP_Enhancing_Fine-Grained_CVPR_2026_supplemental.pdf)

本材料已供第 4 节引用。GitHub 交接链接、D 原稿互查、B 和各论文负责人回看，以及 E 汇总仍需相应成员和独立操作授权。
