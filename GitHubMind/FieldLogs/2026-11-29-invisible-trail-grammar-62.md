# IT-20261129-62 — A grammar for invention
Parent: [61](2026-11-29-invisible-trail-model-expansion-61.md), fetched on main. Rediscovered seven owner repositories; retain GitHubMind lineage.
Hypothesis: executable composition can expand a hypothesis set without an oracle supplying new candidates. Synthetic symbolic regression: start with x, 1, 0; compose ordered pairs using +,-,*; deduplicate by behavior on nine fixed inputs (not a general equivalence proof). Fit five training points; evaluate on three held-out points. Target square is deliberately within grammar; not evidence of general invention. Results: {"raw":30,"unique":11,"winners":["(x*x)"],"checks":[true,true,true,true,true],"counterAt3":129}
Counterexample: x² plus the product of (x+2)(x+1)x(x-1)(x-2) fits every training point yet predicts 129 at x=3. Finite evidence cannot uniquely identify unrestricted laws. Open branches: grammar cost, noisy observations, active selection of discriminating inputs, operator discovery, out-of-grammar targets. Six trails: punchline (composition and coherence); absence (missing operators); disobedient instrument (generate rival models); structural memory (retain rejected candidates); reciprocal adaptation (choose discriminating probes); biological regulation (analogy only). CI: parent records partial Nov 29 daily check, not duplicated; push/manual unknown. No direct studio coordination; isolated file, no paid services or personal data.
## Reproduce
```js
const train=[[-2,4],[-1,1],[0,0],[1,1],[2,4]], hold=[[3,9],[-3,9],[4,16]];
const base=[{s:"x",f:x=>x},{s:"1",f:x=>1},{s:"0",f:x=>0}];
const generated=base.flatMap(a=>base.flatMap(b=>["+","-","*"].map(op=>({s:"("+a.s+op+b.s+")",f:x=>op==="+"?a.f(x)+b.f(x):op==="-"?a.f(x)-b.f(x):a.f(x)*b.f(x)}))));
const all=[...base,...generated], seen=new Set(), unique=all.filter(a=>{const k=[-4,-3,-2,-1,0,1,2,3,4].map(a.f).join(",");if(seen.has(k))return false;seen.add(k);return true});
const loss=(a,data)=>data.reduce((s,[x,y])=>s+(a.f(x)-y)**2,0);
const winners=unique.filter(a=>loss(a,train)===0);
const counter=x=>x*x+(x+2)*(x+1)*x*(x-1)*(x-2);
const checks=[base.every(a=>loss(a,train)>0),winners.length===1,loss(winners[0],hold)===0,train.every(([x,y])=>counter(x)===y),counter(3)!==9];
if(!checks.every(Boolean))throw Error("failed");
const result={raw:all.length,unique:unique.length,winners:winners.map(a=>a.s),checks,counterAt3:counter(3)};
console.log(result);
```
