# 给 E 的比较说明 v1.0

本文件提供第 7、8 节可用的论点与边界。对应 D 第 6 节；所有差值均为百分点，未做显著性检验。

| 判断 | 文献与位置 | 成立条件 | 不能推出的结论 |
| --- | --- | --- | --- |
| AUROC 更高不保证 AP 更高 | MoECLIP 表 1：对 Bayes-PFL，MVTec AD 的 AUROC +0.6、AP -2.7；VisA 的 AUROC +0.1、AP -3.1 | 同文评测，仍保留官方权重与自训练来源差异 | 某种具体缺陷尺寸、所有类别或部署阈值上一定更优 |
| FE 两路频率表示合用有收益 | FE-CLIP 表 3：Conv→完整，MVTec AD AUROC/PRO +3.6/+3.2；VisA +1.1/+3.0 | 仅限该文消融；无误差条，不声称统计显著 | 频率模块普遍优于所有跨论文方法 |
| 增加辅助预算会改变结果 | AA-CLIP 表 1：2/16/64/full，MVTec AD 91.0/91.2/91.6/91.9；VisA 93.4/93.8/94.0/95.5 | shot 指源域每类样本；目标仍零样本 | 目标域 few-shot 效果，或每个增量均统计显著 |
| 原文与重训结果应各自保留 | AA-CLIP 原文 full：MVTec AD/VisA 91.9/95.5；MoECLIP 作者重训：91.6/94.7 | 两套来源与条件不同，差值只作描述 | 仅凭差值归因于某个组件，或宣称原文数值错误 |
| 目标标注选模需与纯评价区分 | A/B 固定公开代码核验；AA 脚本为逐权重评分 | 代码路径确实存在；主表与脚本对应关系未说明 | 全部论文主表都有同样流程，或已量化其偏差 |

## 可用的综合讨论文字

所选方法的主要差别不仅在提示端或局部特征端，也体现在辅助数据与评价反馈的使用方式。同文对照显示，像素排序质量与异常像素召回时的预测精度可能形成不同排序；频率消融提供了组件作用的内部证据，但不能代替跨方法受控实验。因此，论证一种局部表示的优势时，应同时说明源域预算、目标数据用途和像素指标，而将缺少独立选模流程的部分保留为证据限制。

## 可检验的后续问题

1. 统一辅助源、训练预算、实际输入、随机种子集合和目标测试清单，以源域独立验证选择检查点，再比较五种方法。另设使用目标标注验证的对照，用相同独立目标测试集评价，才能量化目标反馈的影响。
2. 在保持 AUROC/AP 总体评价的同时，按缺陷面积、类别和正常图像误检量报告结果；预先固定分组与阈值选择规则，检验频率或局部专家是否主要改善特定尺度。
3. 对 FC 更新范围、PRO 积分上限、归一化及宏/微平均公开脚本与配置，使同文对照中的指标差异可复核。

这是 D 提供的候选证据和设计建议，E 仍需结合自己的精读卡确认第 7、8 节采用哪些判断。D 不代写或宣称 E 已完成岗位任务。

原文入口：[AA-CLIP](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=7)、[FE-CLIP](https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=7)、[MoECLIP](https://openaccess.thecvf.com/content/CVPR2026/papers/Park_MoECLIP_Patch-Specialized_Experts_for_Zero-shot_Anomaly_Detection_CVPR_2026_paper.pdf#page=6)。
