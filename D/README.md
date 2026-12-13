# D 岗交付 v1.0

2026-12-13（上海时间）。对应 [Issue #4](https://github.com/Miqi9880/zero-shot-industrial-defect-localization-survey/issues/4)，负责第 5、6 节、FE-CLIP 精读及原创比较表。本稿供组内审阅和合稿；数值来自文献，本组没有重新训练或复测。

## 可直接取用

| 产出 | 文件 | 用途 |
| --- | --- | --- |
| 第 5、6 节 LaTeX | [主文件](latex/main.tex)、[PDF 预览](latex/main.pdf)、[第 5 节](latex/sections/05-datasets-metrics.tex)、[第 6 节](latex/sections/06-results.tex) | 独立编译，或接入 A 的母版 |
| 原创比较表 | [可读表](comparison-table.md)、[完整协议 CSV](results-original.csv) | 五方法、两目标，含 AA-CLIP 四档预算，共 16 行 |
| MoECLIP 同文对照 | [CSV](results-moeclip-comparison.csv) | 8 行，区分作者重训与官方权重评测 |
| FE-CLIP 消融 | [CSV](feclip-ablation.csv) | 8 行，像素 AUROC/PRO |
| FE-CLIP 精读卡 | [精读与给 C 的文字](FE-CLIP-reading.md) | 问题、模块、监督、热图、局限与原文位置 |
| 互查材料 | [C/D/E 交接](cross-check-handoff.md)、[给 E 的比较说明](comparability-for-E.md) | 固定待核对象、结论条件及未披露项 |
| 来源和 AI 记录 | [来源核对](source-audit.md)、[AI 使用](ai-usage.md)、[论文版本清单](paper-source-manifest.json) | 区分原文检查、继承记录及人工核验 |

## 当前完成范围

- [x] 第 5、6 节正文及四张实验表，另有一张数据集表。
- [x] 各篇原文主表的关键数字经 AI 辅助阅读并查看整页表格，未混入图像级 AP。
- [x] FE-CLIP 主文和补充材料核对；与 C 已发布底稿逐项比对，保留 FC 更新范围疑点。
- [x] MoECLIP 原文及补充材料预核对，权重来源单列。
- [x] 可供 C/E 核对的固定 v1.0 材料及 AI 使用记录。
- [ ] C 对本版 D 材料的正式人工互查与反馈回填。
- [ ] E 提交具体 MoECLIP 记录版本后，D 对 E 完成逐项互查。
- [ ] A 合稿后的表号、引文、正式格式与篇幅确认。

用户转来的 A 岗消息说明其独立材料及相关交叉核验已完成。D 本次取用的是 PR #6 固定提交的参考文献键与 AdaCLIP 记录；不替 A 改写其文件内部历史状态，也不据此把 D 自己的人工互查标成完成。

## 编译与合稿

进入 D/latex，以 XeLaTeX 或 Tectonic 编译 main.tex。标准流程：

~~~sh
xelatex main.tex
bibtex main
xelatex main.tex
xelatex main.tex
~~~

本次 Tectonic 编译成功，预览为正文 5 页、参考文献 1 页；已逐页查看中文、公式、表格和分页。正式篇幅以 A 合稿后的母版为准。

本稿使用 ctexart、Fandol 中文字体、natbib、amsmath、booktabs、tabularx、array、hyperref、xurl。参考文献键沿用 A/PR #6 的 references.bib；本目录中的副本用于独立编译，合稿时优先使用 A 维护的文献库，避免重复导入相同键。

如 A 的主文件位于仓库根目录，可在导言区加入本稿使用的宏包及 Y 列类型，再接入：

~~~tex
\providecommand{\Dtablepath}{D/latex/tables}
\newcolumntype{Y}{>{\raggedright\arraybackslash}X}
% 在前四节之后：
\input{D/latex/sections/05-datasets-metrics}
\input{D/latex/sections/06-results}
~~~

不要把独立预览的标题页、setcounter 或 bibliography 命令重复粘入全文。表号与引用编号由母版统一生成；如 Y 已定义，无需重复定义。

表格数字从 CSV 生成，修改数值时先改对应 CSV，再运行：

~~~sh
python D/scripts/build_tables.py
python D/scripts/verify_materials.py
~~~

已保留未说明项；它们是比较的证据边界，不以推测填满。Issue #4 暂不自动关闭，待人工互查与合稿验收后确认。
