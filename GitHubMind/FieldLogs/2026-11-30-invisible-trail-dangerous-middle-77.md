# IT-20261130-77 — The dangerous middle
Parent: [76](2026-11-30-invisible-trail-randomized-audit-76.md), fetched on main. Seven repositories enumerated; existing isolated field log selected.
Hypothesis: endpoint-robust policy may fail in intermediate worlds. Extend copying probability r to 101 grid points. Auditor reports duplication with probability .1+.8r, conditionally independent of event given r and positive reports. This interpolation is stipulated, not empirically calibrated. Compare previous policy against grid search over 40,401 policies. Results: {"best":{"x":0.89,"y":0.975,"v":0.9090819176789251},"old":2.325164767734213,"worst":{"r":0.42,"p":0.7848370764291491,"q":0.43600000000000005},"baseline":0.9611650485436892,"checks":[true,true,true,true]}
Counterexample to endpoint robustness: intermediate r=.42 produces loss 2.325, exceeding always-respond baseline .961. Reoptimized grid policy nearly ignores audit. Finite grid only, no continuous optimality certificate. Open: alternative auditor calibration, adversarial uncertainty, analytic bounds, reversible actions. Six branches: punchline (middle interpretation), absence (unrepresented worlds), disobedient instrument (challenge model family), structural memory (retain failed generalization), reciprocal adaptation (recalibrate), biological regulation (intermediate regimes analogy only). No clinical or consciousness claims. CI: parent records Nov 30 partial check; not duplicated; push/manual unverified. Direct studio coordination outstanding; isolated new file, no production edits or paid services.
## Reproduce
```js
const p=r=>{let k=4*((.8+.2*r)/(.2+.8*r))**9;return k/(99+k)};
const risk=(p,z)=>10*p+z*(1-11*p);
const worlds=Array.from({length:101},(_,i)=>{let r=i/100;return {r,p:p(r),q:.1+.8*r}});
const loss=(x,y,w)=>risk(w.p,w.q*x+(1-w.q)*y);
const evaluate=(x,y,ws)=>Math.max(...ws.map(w=>loss(x,y,w)));
let best={v:Infinity};
for(let i=0;i<=200;i++)for(let j=0;j<=200;j++){let x=i/200,y=j/200,v=evaluate(x,y,worlds);if(v<best.v)best={x,y,v}}
const old=evaluate(.366,1,worlds),baseline=evaluate(1,1,worlds);
const worst=worlds.reduce((a,b)=>loss(.366,1,a)>loss(.366,1,b)?a:b);
const checks=[old>2, best.v<baseline, worst.r>0&&worst.r<1, Math.abs(evaluate(.366,1,[worlds[0],worlds[100]])-.6343165048543689)<1e-9];
if(!checks.every(Boolean))throw Error("regression");
console.log({best,old,worst,baseline,checks});
```
