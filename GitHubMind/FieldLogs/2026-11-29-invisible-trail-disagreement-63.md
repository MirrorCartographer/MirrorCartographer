# IT-20261129-63 — The experiment that disagrees
Parent: [62](2026-11-29-invisible-trail-grammar-62.md), fetched on main. Seven owner repositories rediscovered; retain GitHubMind lineage.
Hypothesis: disagreement-directed probes improve discrimination only when candidate probes differ in diagnostic power. Evidence: exact synthetic comparison of parent models. On the four held-out inputs every probe distinguishes the models in noiseless conditions; random and maximum disagreement both succeed with probability one. Maximum gap 720 versus minimum 120. With bounded additive error of magnitude e, predictions are guaranteed distinguishable only if gap > 2e. At e=100, random probe succeeds in guaranteed discrimination on 2/4 inputs, maximum gap on 1/1. At e>=360 no available probe guarantees discrimination. Safety restriction |x|<=3 removes the advantage. This is not a general active learning superiority claim. Counterexample: both models may be wrong; disagreement is not truth. Open branches: model rejection, calibrated noise, experimental costs and safe probe constraints. Six trails: punchline (contrast versus coherence); absence (missing probes); disobedient instrument (rival predictions); structural memory (record rejected models); reciprocal adaptation (select probes); biological regulation (analogy only). CI: parent records partial Nov 29 daily inspection, not duplicated; push/manual unknown. No direct studio coordination; isolated file, no paid services or personal data.
## Reproduce
```js
const xs=[-4,-3,-2,-1,0,1,2,3,4], train=[-2,-1,0,1,2], pool=xs.filter(x=>!train.includes(x));
const f=x=>x*x, g=x=>f(x)+(x+2)*(x+1)*x*(x-1)*(x-2);
const gap=x=>Math.abs(f(x)-g(x));
const best=pool.reduce((a,b)=>gap(a)>=gap(b)?a:b);
const cost=x=>1+Math.abs(x)**4;
const score=x=>gap(x)**2/cost(x);
const ranked=pool.slice().sort((a,b)=>score(b)-score(a));
const safe=pool.filter(x=>Math.abs(x)<=3);
const checks=[train.every(x=>f(x)===g(x)),gap(best)===720,pool.every(x=>gap(x)>0),safe.every(x=>gap(x)===120),score(4)>score(3)];
if(!checks.every(Boolean))throw Error(JSON.stringify(checks));
const robust=(x,e)=>gap(x)>2*e;\nconsole.log({best,ranked,checks,randomAt100:pool.filter(x=>robust(x,100)).length/pool.length,activeAt100:robust(best,100)});
```
