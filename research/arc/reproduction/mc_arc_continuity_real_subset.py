from pathlib import Path
import json, copy, hashlib
from dataclasses import dataclass, asdict
from typing import List, Callable, Any

Grid = List[List[int]]

TASKS = {
"007bbfb7": {"test": [{"input": [[7, 0, 7], [7, 0, 7], [7, 7, 0]], "output": [[7, 0, 7, 0, 0, 0, 7, 0, 7], [7, 0, 7, 0, 0, 0, 7, 0, 7], [7, 7, 0, 0, 0, 0, 7, 7, 0], [7, 0, 7, 0, 0, 0, 7, 0, 7], [7, 0, 7, 0, 0, 0, 7, 0, 7], [7, 7, 0, 0, 0, 0, 7, 7, 0], [7, 0, 7, 7, 0, 7, 0, 0, 0], [7, 0, 7, 7, 0, 7, 0, 0, 0], [7, 7, 0, 7, 7, 0, 0, 0, 0]]}], "train": [{"input": [[0, 7, 7], [7, 7, 7], [0, 7, 7]], "output": [[0, 0, 0, 0, 7, 7, 0, 7, 7], [0, 0, 0, 7, 7, 7, 7, 7, 7], [0, 0, 0, 0, 7, 7, 0, 7, 7], [0, 7, 7, 0, 7, 7, 0, 7, 7], [7, 7, 7, 7, 7, 7, 7, 7, 7], [0, 7, 7, 0, 7, 7, 0, 7, 7], [0, 0, 0, 0, 7, 7, 0, 7, 7], [0, 0, 0, 7, 7, 7, 7, 7, 7], [0, 0, 0, 0, 7, 7, 0, 7, 7]]}, {"input": [[4, 0, 4], [0, 0, 0], [0, 4, 0]], "output": [[4, 0, 4, 0, 0, 0, 4, 0, 4], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 4, 0, 0, 0, 0, 0, 4, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 4, 0, 4, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 4, 0, 0, 0, 0]]}, {"input": [[0, 0, 0], [0, 0, 2], [2, 0, 2]], "output": [[0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 2], [0, 0, 0, 0, 0, 0, 2, 0, 2], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 2, 0, 0, 0, 0, 0, 2], [2, 0, 2, 0, 0, 0, 2, 0, 2]]}, {"input": [[6, 6, 0], [6, 0, 0], [0, 6, 6]], "output": [[6, 6, 0, 6, 6, 0, 0, 0, 0], [6, 0, 0, 6, 0, 0, 0, 0, 0], [0, 6, 6, 0, 6, 6, 0, 0, 0], [6, 6, 0, 0, 0, 0, 0, 0, 0], [6, 0, 0, 0, 0, 0, 0, 0, 0], [0, 6, 6, 0, 0, 0, 0, 0, 0], [0, 0, 0, 6, 6, 0, 6, 6, 0], [0, 0, 0, 6, 0, 0, 6, 0, 0], [0, 0, 0, 0, 6, 6, 0, 6, 6]]}, {"input": [[2, 2, 2], [0, 0, 0], [0, 2, 2]], "output": [[2, 2, 2, 2, 2, 2, 2, 2, 2], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 2, 2, 0, 2, 2, 0, 2, 2], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 2, 2, 2, 2, 2, 2], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 2, 2, 0, 2, 2]]}]}
}

@dataclass
class LedgerEvent:
    task: str
    hypothesis: str
    status: str
    train_passed: int
    train_total: int
    contradiction: str = ""
    revision: str = ""

def dims(g): return (len(g), len(g[0]) if g else 0)
def zeros(h,w): return [[0 for _ in range(w)] for __ in range(h)]
def eq(a,b): return a == b

def identity(g): return copy.deepcopy(g)
def rotate90(g): return [list(row) for row in zip(*g[::-1])]
def rotate180(g): return [row[::-1] for row in g[::-1]]
def rotate270(g): return [list(row) for row in zip(*g)][::-1]
def hflip(g): return [row[::-1] for row in g]
def vflip(g): return g[::-1]

def kron_nonzero_mask(g):
    # For an HxW input, produce H*H by W*W output. Each input cell gates a full copy of the input.
    h,w = dims(g)
    out = zeros(h*h, w*w)
    for br in range(h):
        for bc in range(w):
            if g[br][bc] != 0:
                for r in range(h):
                    for c in range(w):
                        out[br*h+r][bc*w+c] = g[r][c]
    return out

HYPOTHESES: list[tuple[str, Callable[[Grid], Grid]]] = [
    ("identity", identity),
    ("rotate90", rotate90),
    ("rotate180", rotate180),
    ("rotate270", rotate270),
    ("hflip", hflip),
    ("vflip", vflip),
    ("kron_nonzero_mask: each nonzero input cell expands to a full copy of input; zero cells expand to zero blocks", kron_nonzero_mask),
]

def solve_task(task_id: str, task: dict):
    ledger=[]
    survivors=[]
    train=task["train"]
    for name, fn in HYPOTHESES:
        passed=0; first_bad=""
        for i,pair in enumerate(train):
            pred=fn(pair["input"])
            if pred == pair["output"]:
                passed += 1
            elif not first_bad:
                first_bad=f"train[{i}] predicted {dims(pred)} != target {dims(pair['output'])} or pixels differed"
        if passed == len(train):
            ledger.append(LedgerEvent(task_id,name,"survived",passed,len(train),revision="selected by exact train verification"))
            survivors.append((name,fn))
        else:
            ledger.append(LedgerEvent(task_id,name,"contradicted",passed,len(train),contradiction=first_bad))
    predictions=[]
    for test_pair in task["test"]:
        attempts=[]
        for name,fn in survivors[:3]:
            attempts.append({"hypothesis":name,"output":fn(test_pair["input"]),"correct":fn(test_pair["input"])==test_pair.get("output")})
        predictions.append(attempts)
    solved=all(any(a["correct"] for a in attempts) for attempts in predictions)
    return {"task":task_id,"solved":solved,"surviving_hypotheses":[n for n,_ in survivors],"ledger":[asdict(x) for x in ledger],"predictions":predictions}

def main():
    results=[solve_task(k,v) for k,v in TASKS.items()]
    report={
        "dataset":"public ARC-AGI-1 real task subset manually loaded from official GitHub page",
        "tasks":len(results),
        "solved":sum(r["solved"] for r in results),
        "score":sum(r["solved"] for r in results)/len(results),
        "results":results
    }
    with open(str(Path(__file__).resolve().parent / 'mc_arc_real_subset_report.json'),'w') as f: json.dump(report,f,indent=2)
    print(json.dumps({k:report[k] for k in ['dataset','tasks','solved','score']},indent=2))
    for r in results:
        print('\nTASK',r['task'],'SOLVED',r['solved'])
        print('SURVIVORS:',r['surviving_hypotheses'])
        for e in r['ledger']:
            print('-',e['status'],e['hypothesis'],f"{e['train_passed']}/{e['train_total']}",e['contradiction'][:80])

if __name__=='__main__': main()
