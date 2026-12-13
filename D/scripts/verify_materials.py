"""Focused consistency checks for the submitted evidence, not model tests."""
import csv,re
from decimal import Decimal
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def read(name):
 return list(csv.DictReader((R/name).open(encoding='utf-8-sig',newline='')))
a=read('results-original.csv');m=read('results-moeclip-comparison.csv');f=read('feclip-ablation.csv')
assert (len(a),len(m),len(f))==(16,8,8)
assert len({r['行ID'] for r in a})==16
assert len({(r['方法'],r['目标集'],r['辅助预算']) for r in a})==16
assert {r['方法'] for r in a}=={'AdaCLIP','Bayes-PFL','AA-CLIP','FE-CLIP','MoECLIP'}
for target in ['MVTec AD','VisA']:
 assert {r['辅助预算'] for r in a if r['方法']=='AA-CLIP' and r['目标集']==target}=={'2','16','64','full'}
for row in a:
 assert row['原文链接'].startswith('https://')
 for k in ['AUROC_pct','AP_pct','PRO_pct','max_F1_pct']:
  assert row[k]=='未报告' or 0<=Decimal(row[k])<=100
 assert row['目标梯度训练'] and row['目标选模早停'] and row['目标提示阈值其他调参'] and row['目标测试时适配']
 assert row['结果来源']=='该方法原文报告'
fe=[r for r in a if r['方法']=='FE-CLIP']
assert [(r['AUROC_pct'],r['PRO_pct'],r['AP_pct']) for r in fe]==[('92.6','88.3','未报告'),('95.9','92.8','未报告')]
for target,expected in [('MVTec AD',('3.6','3.2')),('VisA',('1.1','3.0'))]:
 base=next(r for r in f if r['组件']=='Conv Adapter' and r['目标集']==target)
 full=next(r for r in f if r['组件']=='FFE+LFS' and r['目标集']==target)
 assert tuple(str(Decimal(full[k])-Decimal(base[k])) for k in ['AUROC_pct','PRO_pct'])==expected
assert {r['方法'] for r in m}=={'AdaCLIP','AA-CLIP','Bayes-PFL','MoECLIP'}
for r in m:
 assert ('重训' in r['结果来源'])==(r['方法'] in ['AdaCLIP','AA-CLIP'])
tex='\n'.join(p.read_text('utf-8') for p in (R/'latex').rglob('*.tex'))
bib=(R/'latex'/'references.bib').read_text('utf-8')
keys=set(re.findall(r'@\w+\{([^,]+),',bib))
for group in re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}',tex):
 assert set(group.split(','))<=keys
labels=re.findall(r'\\label\{([^}]+)\}',tex)
assert len(labels)==len(set(labels))
assert set(re.findall(r'\\ref\{([^}]+)\}',tex))<=set(labels)
print('PASS: 16 original, 8 same-paper comparison, 8 ablation rows; budgets, provenance, deltas, citation keys and labels consistent.')
