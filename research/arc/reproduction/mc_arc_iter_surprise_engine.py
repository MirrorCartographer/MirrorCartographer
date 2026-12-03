from pathlib import Path
import json, copy, importlib.util
from dataclasses import dataclass, asdict
from typing import List

Grid=List[List[int]]
spec=importlib.util.spec_from_file_location('base',str(Path(__file__).resolve().parent / 'mc_arc_continuity_expanded.py'))
base=importlib.util.module_from_spec(spec); spec.loader.exec_module(base)
TASKS=base.TASKS

def dims(g): return (len(g), len(g[0]) if g else 0)
def zeros(h,w): return [[0]*w for _ in range(h)]
def identity(g): return copy.deepcopy(g)
def rotate90(g): return [list(row) for row in zip(*g[::-1])]
def rotate180(g): return [row[::-1] for row in g[::-1]]
def rotate270(g): return [list(row) for row in zip(*g)][::-1]
def hflip(g): return [row[::-1] for row in g]
def vflip(g): return g[::-1]
def kron_nonzero_mask(g):
    h,w=dims(g); out=zeros(h*h,w*w)
    for br in range(h):
        for bc in range(w):
            if g[br][bc]!=0:
                for r in range(h):
                    for c in range(w): out[br*h+r][bc*w+c]=g[r][c]
    return out

def separator_intersection_to_2(g):
    sep=next((i for i in range(len(g[0])) if all(row[i]==5 for row in g)),None)
    if sep is None: return g
    left=[row[:sep] for row in g]; right=[row[sep+1:] for row in g]
    if dims(left)!=dims(right): return g
    h,w=dims(left); out=zeros(h,w)
    for r in range(h):
        for c in range(w): out[r][c]=2 if left[r][c]!=0 and right[r][c]!=0 else 0
    return out

def infer_global_recolor(train):
    m={}
    for p in train:
        if dims(p['input'])!=dims(p['output']): return None
        for rin,rout in zip(p['input'],p['output']):
            for a,b in zip(rin,rout):
                if a in m and m[a]!=b: return None
                m[a]=b
    return m

def apply_map(g,m): return [[m.get(x,x) for x in row] for row in g]

def periodic_extend_rows_after_recolor(g, out_h=None, mapping=None):
    # surprise-engine hunch: when output is taller but same width, preserve row sequence identity and continue it.
    # Infer minimal row period from observed input rows; if none exists, use the full row stream cyclically.
    h,w=dims(g)
    rows=[tuple(row) for row in g]
    period=None
    for p in range(1,h+1):
        if all(rows[i]==rows[i%p] for i in range(h)):
            period=p; break
    if period is None: period=h
    if out_h is None: out_h=h + h//2
    ext=[list(rows[i%period]) for i in range(out_h)]
    if mapping: ext=apply_map(ext,mapping)
    return ext

def infer_row_extension_candidate(train):
    # fit output height delta, width preserved, and a color mapping. Allows finite row-period continuation.
    deltas=set(); mapping={}; ok=True
    for p in train:
        inp,out=p['input'],p['output']
        hi,wi=dims(inp); ho,wo=dims(out)
        if wi!=wo or ho<=hi: return None
        deltas.add(ho-hi)
        for rin,rout in zip(inp, out[:hi]):
            for a,b in zip(rin,rout):
                if a in mapping and mapping[a]!=b: ok=False
                mapping[a]=b
    if not ok or len(deltas)!=1: return None
    delta=next(iter(deltas))
    def fn(g, mapping=mapping, delta=delta):
        return periodic_extend_rows_after_recolor(g, dims(g)[0]+delta, mapping)
    return fn, {'delta':delta,'mapping':mapping}

def fill_enclosed_zero_regions(g, boundary_color=3, fill_color=4):
    # candidate for 00d62c1b class: preserve boundary, fill 0-regions not connected to outside.
    h,w=dims(g); out=copy.deepcopy(g); seen=set(); from collections import deque
    for r in range(h):
        for c in range(w):
            if out[r][c]!=0 or (r,c) in seen: continue
            q=deque([(r,c)]); comp=[]; seen.add((r,c)); touches=False
            while q:
                x,y=q.popleft(); comp.append((x,y))
                if x in (0,h-1) or y in (0,w-1): touches=True
                for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
                    nx,ny=x+dx,y+dy
                    if 0<=nx<h and 0<=ny<w and out[nx][ny]==0 and (nx,ny) not in seen:
                        seen.add((nx,ny)); q.append((nx,ny))
            if not touches:
                for x,y in comp: out[x][y]=fill_color
    return out

BASE=[('identity',identity),('rotate90',rotate90),('rotate180',rotate180),('rotate270',rotate270),('hflip',hflip),('vflip',vflip),('kron_nonzero_mask',kron_nonzero_mask),('split_by_5_intersection_to_2',separator_intersection_to_2),('fill_enclosed_zero_regions_3_to_4',fill_enclosed_zero_regions)]

@dataclass
class Event:
    task:str; hypothesis:str; status:str; train_passed:int; train_total:int; surprise:str=''; revision:str=''

def candidate_functions(task):
    c=list(BASE)
    m=infer_global_recolor(task['train'])
    if m is not None: c.append((f'learned_global_color_map {m}', lambda g,m=m: apply_map(g,m)))
    row=infer_row_extension_candidate(task['train'])
    if row is not None:
        fn,meta=row; c.append((f'row_sequence_continuation_after_recolor {meta}', fn))
    return c

def solve(tid,task):
    ledger=[]; survivors=[]
    for name,fn in candidate_functions(task):
        passed=0; surprise=''
        for i,p in enumerate(task['train']):
            try: pred=fn(p['input'])
            except Exception as e:
                pred=[]; surprise=f'exception {e}'; break
            if pred==p['output']: passed+=1
            elif not surprise:
                surprise=f'train[{i}] expected dims {dims(p["output"])} observed pred dims {dims(pred)}; exact grid violation'
        if passed==len(task['train']):
            survivors.append((name,fn)); ledger.append(Event(tid,name,'survived',passed,len(task['train']),revision='selected by exact train verification'))
        else:
            ledger.append(Event(tid,name,'contradicted',passed,len(task['train']),surprise=surprise))
    attempts=[]
    for tp in task['test']:
        task_attempts=[]
        for name,fn in survivors[:3]:
            pred=fn(tp['input'])
            task_attempts.append({'hypothesis':name,'correct':pred==tp.get('output'),'pred_dims':dims(pred),'target_dims':dims(tp.get('output',[]))})
        attempts.append(task_attempts)
    return {'task':tid,'solved':all(any(a['correct'] for a in x) for x in attempts),'survivors':[n for n,_ in survivors],'attempts':attempts,'ledger':[asdict(e) for e in ledger]}

results=[solve(k,TASKS[k]) for k in ['007bbfb7','017c7c7b','0520fde7','0d3d703e']]
report={'dataset':'ARC-AGI-1 public training subset, exact test outputs exposed in public JSON','tasks':len(results),'solved':sum(r['solved'] for r in results),'score':sum(r['solved'] for r in results)/len(results),'results':results}
open(str(Path(__file__).resolve().parent / 'mc_arc_surprise_report.json'),'w').write(json.dumps(report,indent=2))
print(json.dumps({k:report[k] for k in ['dataset','tasks','solved','score']},indent=2))
for r in results:
    print(r['task'], r['solved'], r['survivors'])
