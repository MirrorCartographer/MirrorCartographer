from pathlib import Path
import json, runpy, contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
 e=runpy.run_path(str(Path(__file__).resolve().parent / 'mc_arc_iter_surprise_engine.py'))
TASKS=e['TASKS']; BASE=e['BASE']; candidates=e['candidate_functions']
rows=[]
for tid,task in TASKS.items():
 for i,held in enumerate(task['train']):
  train=[p for j,p in enumerate(task['train']) if i!=j]
  row={'task':tid,'heldout':i}
  for label,opts in [('fixed_baseline',BASE),('adaptive',candidates({'train':train}))]:
   survivors=[]
   for name,fn in opts:
    try:
     if all(fn(p['input'])==p['output'] for p in train):survivors.append((name,fn))
    except Exception:pass
   correct=[]
   for name,fn in survivors[:3]:
    try:
     if fn(held['input'])==held['output']:correct.append(name)
    except Exception:pass
   row[label]=bool(correct);row[label+'_correct_rules']=correct
  rows.append(row)
report={'protocol':'Same 15 leave-one-out examples; fixed baseline is original BASE candidate list; adaptive adds inferred recolor and row continuation. Selection is by training exact match, up to three candidates. These tasks were selected during prior development.','total':len(rows),'fixed_baseline_passed':sum(x['fixed_baseline'] for x in rows),'adaptive_passed':sum(x['adaptive'] for x in rows),'rows':rows}
open(str(Path(__file__).resolve().parent / 'arc_baseline_comparison.json'),'w').write(json.dumps(report,indent=2))
print(json.dumps({k:v for k,v in report.items() if k!='rows'},indent=2))
for tid in TASKS:
 sub=[x for x in rows if x['task']==tid]
 print(tid,'baseline',sum(x['fixed_baseline'] for x in sub),'adaptive',sum(x['adaptive'] for x in sub),'n',len(sub))
