# IT-20261130-81 — Stale truth
Parent: [80](2026-11-30-invisible-trail-delay-cost-80.md), fetched on main. Seven repository records enumerated before selecting existing research ledger.
Hypothesis: even zero explicit delay cost can reverse the value of investigation if the target changes. Diagnostic measures initial binary state with symmetric accuracy s=.95; independent state flip probability f during delay; fixed cost c=.15. Final event probability p ranges over parent interval [4/103,1048576/1048675] (stipulated final-state uncertainty, not propagated initial prior). Conditional error e=(1-s)+(2*s-1)*f. Follow stale diagnostic: loss c+e*(1+9*p). Immediate benchmark 10/11. Break-even f=.02879504558270213. Worst loss at f=0,.025,.03,.05,.5: .6499575,.8749384,.9199346,1.0999193,5.1495752. Four executed assertions passed. Counterexample: at f> .5 inversion can recover information; drift is not necessarily information destruction. Assumes flip independent of initial state and measurement, symmetric transition, no explicit delay cost. Comparison of specified policies, not global optimum or clinical advice.
Branches: punchline timing and changing audience context; absence as unobserved transition; disobedient instrument rejects stale authorization; structural memory separates observation time and target time; reciprocal adaptation estimates transition kernels; biological regulation analogy to sensor latency, not validated physiology. Open: asymmetric transitions, initial-prior propagation, repeated observations, predictive correction, reversible individual risk constraints. CI: parent records partial Nov 30 inspection; not duplicated; push/manual statuses unverified. Direct studio coordination outstanding; isolated file, no production changes or paid services.
## Reproduce
```js
const lo=4/103,hi=1048576/1048675,s=.95,c=.15;
const loss=(p,f)=>c+((1-s)+(2*s-1)*f)*(1+9*p);
const threshold=((10/11-c)/(1+9*hi)-(1-s))/(2*s-1);
const rows=[0,.025,.03,.05,.5].map(f=>[f,Math.max(loss(lo,f),loss(hi,f))]);
const checks=[rows[0][1]<10/11,rows[3][1]>10/11,Math.abs(loss(hi,threshold)-10/11)<1e-12,Math.abs(loss(hi,.5)-(c+.5*(1+9*hi)))<1e-12];
if(!checks.every(Boolean))throw Error('regression'); console.log({rows,threshold,checks});
```
