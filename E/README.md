# E 岗：综合讨论、未来方向与 AI 使用说明汇总

本目录是 E 岗交付稿，供 A 合稿、D 按“D 查 E”顺序复核。研究范围为 2024–2026 年五篇核心工作的零样本工业缺陷定位，重点关注 MVTec AD 与 VisA 的像素级结果。

## 固定核对版本

| 材料 | 固定提交 | 本岗使用内容 |
| --- | --- | --- |
| main | `079bc44fc69c2e0a7b69fc83b7162f9a1ba32392` | 研究问题、范围、术语、协作与交稿要求 |
| A 分支 | `fa9253d24bd3e8721741ba14f1bfda82f9c1463f` | AdaCLIP 辅助集更正、公开脚本使用目标测试像素掩码选检查点、BibTeX 键 |
| B 分支 | `4054e8d6441a1cbe5c94c17142b83c197ecd2e9c` | Bayes-PFL 原文与公开代码的目标反馈路径 |
| C 分支 | `b9a4a3fe7f05041d8e765efb4985ebdb19485859` | AA-CLIP 目标域使用、逐权重评估与默认超参说明 |
| D 分支 | `29c703064b808b7b208d541080f4ca533c0c3bb0` | 原文结果表、同文重训表、FE 消融、目标数据审计与给 E 的比较说明 |

本目录不重复保存论文 PDF 或大体积原始资料；正文引用指向论文或官方代码固定版本，组内证据使用上述固定提交链接。

## 交付文件

| 文件 | 内容 |
| --- | --- |
| `E-section7-discussion.md` | 第 7 节综合讨论 |
| `E-section8-future.md` | 第 8 节未来方向：3 个可追溯研究问题 |
| `E-moeclip-reading.md` | 核心论文 MoECLIP 精读卡 |
| `E-visa-reading.md` | 补充文献 VisA 精读卡 |
| `E-target-data-audit.csv` | MVTec AD / VisA 两方向的目标数据使用审计 |
| `E-claim-evidence-matrix.csv` | 讨论判断与原文/代码证据、成立条件、限制的追溯矩阵 |
| `E-ai-usage.md` | 第 10 节 AI 辅助使用说明汇总 |
| `latex/sections/07-discussion.tex` | 第 7 节 LaTeX 分节稿 |
| `latex/sections/08-future.tex` | 第 8 节 LaTeX 分节稿 |
| `latex/sections/10-ai-usage.tex` | 第 10 节 AI 使用说明 LaTeX 表格 |

## 向第 7–8 节传递的核心判断

1. 五篇方法在主结果中基本做到“目标类别不进入辅助梯度训练”，但这不是“目标数据只用于最终测试”。AdaCLIP 与 Bayes-PFL 的公开训练脚本存在使用目标 test 标签选择检查点/早停的路径；论文主表是否使用同一路径未说明。AA-CLIP 公开测试逐权重评分但不自动选优；FE-CLIP 与 MoECLIP 的目标基准被用于配置/模块比较，独立选参与最终测试的关系未说明。
2. 同一方法在不同论文/重训中数值不同。AdaCLIP 的 MVTec AD 像素 AUROC 在原文、Bayes-PFL 对照表、MoECLIP 重训中分别为 88.7、86.8、89.7；AA-CLIP 的 VisA 从原文 95.5 变为 MoECLIP 重训 94.7。不能直接拼接不同来源的数字排序。
3. AUROC、AP、PRO 给出不同结论。MoECLIP 相对 Bayes-PFL：MVTec AD AUROC +0.6、AP -2.7；VisA AUROC +0.1、AP -3.1。FE-CLIP 只报告像素 AUROC/PRO，AA-CLIP 只报告像素 AUROC，主表必须保留“未报告”。
4. 三条技术路线不是互斥的：MoECLIP 仍沿用 AA-CLIP 式文本提示与图文匹配，因此文本与局部视觉增益需要因子实验拆分。

## 给 D 的复核请求

- 核对第 7 节是否准确使用 D 的原文结果表、同文对照表和 FE 消融数据；
- 核对 AdaCLIP 辅助集采用作者更正后的 `VisA + ClinicDB → MVTec AD` 与 `MVTec AD + ColonDB → VisA`；
- 核对 PRO 积分范围、AA-CLIP shot 预算、MoECLIP 目标基准配置比较的表述边界；
- 核对第 8 节三个研究问题是否与 D 提供的比较说明一致；
- 在人工确认后填写 AI 使用说明表中的核验人和状态。

## 当前未完成事项

- E 对 A 分支的核验已按固定提交记录；D 对 E 的复核尚未完成。
- 本组没有执行五方法的统一复测；正文中的“复测”均指论文内对比方法重训，不是本组复测。
- 五人的 AI 使用记录仍需本人最终确认；本目录只汇总已有仓库记录，不替任何成员补写未提供的事实。
