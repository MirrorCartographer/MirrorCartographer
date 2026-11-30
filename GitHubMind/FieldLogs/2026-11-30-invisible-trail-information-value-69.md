# IT-20261130-69 — Information without decision value
Parent: [68](2026-11-30-invisible-trail-memory-authority-68.md), verified on main. Seven repositories enumerated; isolated GitHubMind field log selected.
Hypothesis: informative observations can have zero immediate decision value. Binary event probability p, false negative loss 10, false positive loss 1, symmetric probe accuracy .8. Bayes risk min(10p,1-p). Exact enumeration; no physical or clinical claims.
Results: [{"p":0.01,"before":0.1,"after":0.1,"informationBits":0.011838894643473152},{"p":0.05,"before":0.5,"after":0.2899999999999999,"informationBits":0.056083208659175376},{"p":0.1,"before":0.9,"after":0.37999999999999995,"informationBits":0.10481827760525553},{"p":0.5,"before":0.5,"after":0.5,"informationBits":0.2780719051126377},{"p":0.9,"before":0.09999999999999998,"after":0.09999999999999999,"informationBits":0.10481827760525553}]
Four assertions passed. At p=.01 both posterior probabilities remain below the action threshold 1/11, so the probe changes belief but not action. At p=.1 the probe changes action and reduces risk. Counterexample to treating entropy reduction as decision value. Any positive probe cost makes the first case locally wasteful, but repeated evidence or future decisions may change its value. Open branch: sequential probes and model misspecification; compare protected exploration to greedy policies. Links: punchline (information changes interpretation), absence (no action change), disobedience (reject costly probe), structural memory (retain evidence for future), reciprocal adaptation (update beliefs), biological regulation (analogy only).
CI: parent records Nov 30 partial check; no duplicate; push/manual unverified. No direct studio coordination; isolated file; no paid services.
## Reproduce
```js
function risk(p){return Math.min(10*p,1-p)}
function probe(p,r){const a=p*r+(1-p)*(1-r), b=1-a;return a*risk(p*r/a)+b*risk(p*(1-r)/b)}
const rows=[.01,.05,.1,.5,.9].map(p=>({p,before:risk(p),after:probe(p,.8),informationBits:-(p*.8+(1-p)*.2)*Math.log2(p*.8+(1-p)*.2)-(p*.2+(1-p)*.8)*Math.log2(p*.2+(1-p)*.8)+.8*Math.log2(.8)+.2*Math.log2(.2)}));
const near=(a,b)=>Math.abs(a-b)<1e-9;
if(!near(rows[0].before,rows[0].after))throw Error("no decision value");
if(!(rows[0].informationBits>0))throw Error("positive information");
if(!(rows[2].after<rows[2].before))throw Error("decision value");
if(!rows.every(x=>x.after<=x.before+1e-9))throw Error("nonnegative value");
console.log(JSON.stringify(rows));
```
