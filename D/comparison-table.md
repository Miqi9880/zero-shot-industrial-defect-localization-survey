# 原创比较表 v1.0

数值以 results-original.csv 为主记录；本表由脚本生成。各行均是该方法原文报告，未作统一协议排名。完整源划分、目标数据用途、代码证据及人工互查状态见 CSV。

| 行 ID | 方法 | 源域 | 目标 | 辅助预算/类 | 像素 AUROC (%) | AP (%) | PRO (%) | max-F1 (%) | 出处 |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| A1 | AdaCLIP | VisA + ClinicDB | MVTec AD | 未说明（未单列每类样本预算） | 88.7 | 未报告 | 未报告 | 43.4 | [主文表1，PDF第10页](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/05096.pdf#page=10) |
| A2 | AdaCLIP | MVTec AD + ColonDB | VisA | 未说明（未单列每类样本预算） | 95.5 | 未报告 | 未报告 | 37.7 | [主文表1，PDF第10页](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/05096.pdf#page=10) |
| B1 | Bayes-PFL | VisA | MVTec AD | 未说明（未单列每类样本预算） | 91.8 | 48.3 | 87.4 | 未报告 | [PDF 第 6 页 §4.1 与表 1；补充 §A.1、§B.3](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=6) |
| B2 | Bayes-PFL | MVTec AD | VisA | 未说明（未单列每类样本预算） | 95.6 | 29.8 | 88.9 | 未报告 | [PDF 第 6 页 §4.1 与表 1；补充 §A.1、§B.3](https://openaccess.thecvf.com/content/CVPR2025/papers/Qu_Bayesian_Prompt_Flow_Learning_for_Zero-Shot_Anomaly_Detection_CVPR_2025_paper.pdf#page=6) |
| C1 | AA-CLIP | VisA | MVTec AD | 2 | 91.0 | 未报告 | 未报告 | 未报告 | [主文表1，PDF第7页](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=7) |
| C2 | AA-CLIP | VisA | MVTec AD | 16 | 91.2 | 未报告 | 未报告 | 未报告 | [主文表1，PDF第7页](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=7) |
| C3 | AA-CLIP | VisA | MVTec AD | 64 | 91.6 | 未报告 | 未报告 | 未报告 | [主文表1，PDF第7页](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=7) |
| C4 | AA-CLIP | VisA | MVTec AD | full | 91.9 | 未报告 | 未报告 | 未报告 | [主文表1，PDF第7页](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=7) |
| C5 | AA-CLIP | MVTec AD | VisA | 2 | 93.4 | 未报告 | 未报告 | 未报告 | [主文表1，PDF第7页](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=7) |
| C6 | AA-CLIP | MVTec AD | VisA | 16 | 93.8 | 未报告 | 未报告 | 未报告 | [主文表1，PDF第7页](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=7) |
| C7 | AA-CLIP | MVTec AD | VisA | 64 | 94.0 | 未报告 | 未报告 | 未报告 | [主文表1，PDF第7页](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=7) |
| C8 | AA-CLIP | MVTec AD | VisA | full | 95.5 | 未报告 | 未报告 | 未报告 | [主文表1，PDF第7页](https://openaccess.thecvf.com/content/CVPR2025/papers/Ma_AA-CLIP_Enhancing_Zero-Shot_Anomaly_Detection_via_Anomaly-Aware_CLIP_CVPR_2025_paper.pdf#page=7) |
| F1 | FE-CLIP | VisA | MVTec AD | 未说明（未单列每类样本预算） | 92.6 | 未报告 | 88.3 | 未报告 | [主文§4.2、表2，PDF第5–6页](https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=6) |
| F2 | FE-CLIP | MVTec AD | VisA | 未说明（未单列每类样本预算） | 95.9 | 未报告 | 92.8 | 未报告 | [主文§4.2、表2，PDF第5–6页](https://openaccess.thecvf.com/content/ICCV2025/papers/Gong_FE-CLIP_Frequency_Enhanced_CLIP_Model_for_Zero-Shot_Anomaly_Detection_and_ICCV_2025_paper.pdf#page=6) |
| M1 | MoECLIP | VisA | MVTec AD | 未说明（未单列每类样本预算） | 92.5 | 45.7 | 未报告 | 未报告 | [主文§5.1、表1，PDF第6页；补充§B.1–B.3](https://openaccess.thecvf.com/content/CVPR2026/papers/Park_MoECLIP_Patch-Specialized_Experts_for_Zero-shot_Anomaly_Detection_CVPR_2026_paper.pdf#page=6) |
| M2 | MoECLIP | MVTec AD | VisA | 未说明（未单列每类样本预算） | 95.6 | 26.1 | 未报告 | 未报告 | [主文§5.1、表1，PDF第6页；补充§B.1–B.3](https://openaccess.thecvf.com/content/CVPR2026/papers/Park_MoECLIP_Patch-Specialized_Experts_for_Zero-shot_Anomaly_Detection_CVPR_2026_paper.pdf#page=6) |

AdaCLIP 源域采用作者更正；刊载值另列保存。AA-CLIP 的 shot 指辅助数据预算。FE-CLIP 实际输入与两篇 PRO 的积分口径未说明。

同文对照见 results-moeclip-comparison.csv；频率消融见 feclip-ablation.csv。缺失指标记“未报告”，不得填零。
