"""Generate LaTeX and readable comparison tables from the three canonical CSVs."""
from pathlib import Path
import csv

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'latex'/'tables'
OUT.mkdir(parents=True,exist_ok=True)
def read(name):
 return list(csv.DictReader((ROOT/name).open(encoding='utf-8-sig',newline='')))
def tex(s):
 return str(s).replace('&',r'\&').replace('_',r'\_').replace('%',r'\%')
def value(s):
 return r'\textemdash' if s=='未报告' else f'{float(s):.1f}'
original=read('results-original.csv')
moe=read('results-moeclip-comparison.csv')
ablation=read('feclip-ablation.csv')
def table(name,caption,label,columns,header,body,note=''):
 text='\\begin{table}[htbp]\n\\centering\\small\n'
 text+=f'\\caption{{{caption}}}\n\\label{{{label}}}\n'
 text+=f'\\begin{{tabularx}}{{\\linewidth}}{{{columns}}}\n\\toprule\n'
 text+=' & '.join(header)+r'\\'+'\n\\midrule\n'
 text+='\n'.join(' & '.join(row)+r'\\' for row in body)+'\n'
 text+='\\bottomrule\n\\end{tabularx}\n'
 if note: text+='\\par\\smallskip\\raggedright\\footnotesize '+note+'\n'
 text+='\\end{table}\n'
 (OUT/name).write_text(text,encoding='utf-8')
full=[r for r in original if r['方法']!='AA-CLIP' or r['辅助预算']=='full']
body=[]
for r in full:
 body.append([tex(r['方法']),tex(r['辅助集'])+('$^{*}$' if r['方法']=='AdaCLIP' else ''),tex(r['目标集'])]+[value(r[k]) for k in ['AUROC_pct','AP_pct','PRO_pct','max_F1_pct']])
table('original-results.tex','五篇方法各自原文报告的像素级结果（\\%），不作统一协议排名','tab:d-original','lYlrrrr',['方法','辅助集','目标集','AUROC','AP','PRO','max-F1'],body,
 r'数值来自各篇主表：AdaCLIP、Bayes-PFL、AA-CLIP、MoECLIP 表~1，FE-CLIP 表~2。AA-CLIP 为 full-shot。\textemdash 表示该主表未报告。$^{*}$保留 AdaCLIP 作者更正，刊载搭配及证据见正文与 CSV。')
aa=[]
for budget in ['2','16','64','full']:
 vals=[next(r['AUROC_pct'] for r in original if r['方法']=='AA-CLIP' and r['辅助预算']==budget and r['目标集']==t) for t in ['MVTec AD','VisA']]
 aa.append([budget]+[value(v) for v in vals])
table('aa-budget.tex','AA-CLIP 原文表 1 的辅助预算与像素 AUROC（\\%）','tab:d-aa-budget','Yrr',['源域每类样本数','VisA 源 $\\to$ MVTec AD','MVTec AD 源 $\\to$ VisA'],aa,'预算指辅助集每类样本，不是目标域参考图数量。')
body=[]
for m in ['AdaCLIP','AA-CLIP','Bayes-PFL','MoECLIP']:
 records=[next(r for r in moe if r['方法']==m and r['目标集']==t) for t in ['MVTec AD','VisA']]
 body.append([m]+[value(r[k]) for r in records for k in ['AUROC_pct','AP_pct']]+[{'AdaCLIP':'该文重训','AA-CLIP':'该文重训','Bayes-PFL':'官方权重评测','MoECLIP':'作者原文'}[m]])
table('moe-comparison.tex','MoECLIP 表 1 的像素级同文对照（\\%）','tab:d-moe','lrrrrY',['方法','M-AUROC','M-AP','V-AUROC','V-AP','来源'],body,'M、V 分别表示 MVTec AD、VisA；执行者均为 MoECLIP 论文作者。本组未复测，FE-CLIP 未纳入该原表。')
body=[]
for m in ['Conv Adapter','FFE','LFS','FFE+LFS']:
 records=[next(r for r in ablation if r['组件']==m and r['目标集']==t) for t in ['MVTec AD','VisA']]
 body.append([tex(m)]+[value(r[k]) for r in records for k in ['AUROC_pct','PRO_pct']])
table('fe-ablation.tex','FE-CLIP 表 3 的像素级模块消融（\\%）','tab:d-fe-ablation','Yrrrr',['组件','M-AUROC','M-PRO','V-AUROC','V-PRO'],body,'M、V 分别表示 MVTec AD、VisA。保留 PRO 原文名称。')
md=['# 原创比较表 v1.0','',
 '数值以 results-original.csv 为主记录；本表由脚本生成。各行均是该方法原文报告，未作统一协议排名。完整源划分、目标数据用途、代码证据及人工互查状态见 CSV。','',
 '| 行 ID | 方法 | 源域 | 目标 | 辅助预算/类 | 像素 AUROC (%) | AP (%) | PRO (%) | max-F1 (%) | 出处 |',
 '| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |']
for r in original:
 md.append('| '+' | '.join([r['行ID'],r['方法'],r['辅助集'],r['目标集'],r['辅助预算']]+[r[k] for k in ['AUROC_pct','AP_pct','PRO_pct','max_F1_pct']]+[f"[{r['论文位置']}]({r['原文链接']})"])+' |')
md+=['','AdaCLIP 源域采用作者更正；刊载值另列保存。AA-CLIP 的 shot 指辅助数据预算。FE-CLIP 实际输入与两篇 PRO 的积分口径未说明。','',
 '同文对照见 results-moeclip-comparison.csv；频率消融见 feclip-ablation.csv。缺失指标记“未报告”，不得填零。']
(ROOT/'comparison-table.md').write_text('\n'.join(md)+'\n',encoding='utf-8')
print(f'Generated 4 LaTeX tables and Markdown view from {len(original)}/{len(moe)}/{len(ablation)} rows.')
