# D 岗来源核对 v1.0

核对日期：2026-12-13（上海时间）。这是来源及检查范围记录，不是人工验收。

## 组内版本

| 材料 | 固定提交 | 本次使用 |
| --- | --- | --- |
| main README | 079bc44fc69c2e0a7b69fc83b7162f9a1ba32392 | 范围、D 验收、互查顺序 |
| A PR #6 | fa9253d24bd3e8721741ba14f1bfda82f9c1463f | 术语、第 1/2 节衔接、BibTeX 键、AdaCLIP 两行及代码证据 |
| B PR #7 | 4054e8d6441a1cbe5c94c17142b83c197ecd2e9c | Bayes-PFL 两行、选模与早停代码核验 |
| C PR #8 | b9a4a3fe7f05041d8e765efb4985ebdb19485859 | AA-CLIP 八行、FE 原文核验底稿 |

本次通过 Git 远程引用与已登录 GitHub API 核对：上述三项 PR 仍开放、未合并，B/C 为 Draft；Issue #4 开放，E 的 Issue #5 待认领。A 的最新用户转述为其独立交付与相关交叉核验已完成；D 保留这一状态说明，不覆盖 A 源文件的历史标记。

## 原文复核范围

| 来源 | 本次直接检查的位置 | 结论用途 |
| --- | --- | --- |
| MVTec AD 2019 | 主文 §3、表 1 | 15 类、5354 图像及训练/测试计数 |
| VisA 2022 | 论文数据集和评价说明；官方 1cls.csv、metrics.py | 总量与原始划分；核对 PR-AUC 采用 trapezoid 实现 |
| AdaCLIP | 表 1，PDF 第 10 页，查看整页图像 | 88.7/43.4、95.5/37.7；协议与作者更正沿用 A 固定记录 |
| Bayes-PFL | 主文 §4.1、表 1，第 6 页，查看整页；补充设置与全文关键词检索 | 91.8/87.4/48.3、95.6/88.9/29.8，顺序 AUROC/PRO/AP；PRO 积分定义仍未说明 |
| AA-CLIP | 表 1，第 7 页，查看整页；§4.1 | 两方向四档辅助预算；划分及代码结论沿用 C 记录 |
| FE-CLIP | 主文 §3.2–3.5、§4.1–4.5、表 2–4；补充表 1、3–5 | 两目标定位数值、八行消融、更新范围矛盾与超参对照 |
| MoECLIP | 主文 §5.1、表 1，第 6 页；补充 §B.1–B.3，查看设置整页 | 两目标像素值、辅助方向、输入与基线权重来历；配置选择边界参考图 6、补充配置分析 |

十份下载论文的来源 URL、页数与 SHA-256 在 paper-source-manifest.json；原文 PDF 与截图仅保存在本地核验目录，不重复上传仓库。引文仍指向论文或官方来源。

VisA 官方 [1cls.csv](https://github.com/amazon-science/spot-diff/blob/main/split_csv/1cls.csv) 本次逐行统计：train/normal=8659，test/normal=962，test/anomaly=1200；和为 10821。[metrics.py](https://github.com/amazon-science/spot-diff/blob/main/utils/metrics.py) 使用 PR 曲线梯形积分，不把这一结果替换成后续方法的 AP。

## 仍未说明或未核清

1. FE-CLIP 的实际 resize、目标侧逐图清单、FC 实际更新范围、主表检查点/早停。
2. FE-CLIP 与 Bayes-PFL 所报 PRO 的积分上限和归一化。
3. 各方法主表权重与公开选模脚本之间的确切对应；不能用脚本事实推定所有刊载数值来源。
4. 对目标基准配置对照与独立最终测试的隔离关系；MoECLIP 同表逐基线的完整预处理与训练预算。
5. C 对 D v1.0 的人工互查、E 的具体材料及 D 对 E 的互查。

## 构建检查

表格由三份 CSV 生成；verify_materials.py 检查行唯一性、指标范围、预算覆盖、关键表值及差值，已通过。该脚本验证材料内部一致性，不代替原文阅读，也不检验模型性能。

Tectonic 对 latex/main.tex 编译成功（退出码 0），最终 PDF 为 6 页：正文 5 页，参考文献 1 页。最终编译日志没有未定义引文、未定义交叉引用、缺字或 overfull/underfull 提示。使用 Poppler 渲染最终六页并逐页检查，中文、公式、五张表和参考文献无裁切、重叠或意外空白页。运行时出现 Fontconfig 缺少默认配置的非致命诊断，所用 Fandol 与 Latin Modern 字体正常渲染。内置编译调用未返回完成结果，因此此处编译结论依据独立终端 Tectonic 实际成功记录。
