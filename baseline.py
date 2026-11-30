from pathlib import Path
import csv,json
BASE=Path(__file__).resolve().parent
with (BASE/'data/employees.csv').open() as f:rows=list(csv.DictReader(f))
train=[r for r in rows if r['Split']=='train'];p=(sum(r['Attrition']=='Yes' for r in train)+1)/(len(train)+2)
metrics={s:{'n':len(g),'exits':sum(r['Attrition']=='Yes' for r in g),'brier':sum((p-int(r['Attrition']=='Yes'))**2 for r in g)/len(g)} for s in ['validation','test'] for g in [[r for r in rows if r['Split']==s]]}
(BASE/'baseline_metrics.json').write_text(json.dumps(metrics,indent=2));print('Constant training-rate baseline evaluated.')
