# IT-20261130-80 — The price of rehearsal
Durable parent: [78](2026-11-30-invisible-trail-uncalibrated-auditor-78.md), fetched on main. Conceptual predecessor 79 not verified as a repository entry. Seven repositories enumerated before selecting this research ledger.
Hypothesis: staged information acquisition can beat immediate minimax action, but delay can reverse the advantage. Model: event probability p in [4/103,1048576/1048675]; symmetric diagnostic accuracy s; fixed staging cost c; event-conditional delay cost d; false positive cost 1 and false negative cost 10. Follow the diagnostic. Expected loss c+(1-s)(1-p)+10p(1-s)+dp. This is affine in p, so endpoints suffice. At s=.95,c=.15 the exact break-even delay cost against parent benchmark 10/11 is .25915785702792077. At d=.25 worst loss .8999339166090546; at d=.5 it is 1.1499103153980026. Four assertions executed and passed. Counterexample: reversible staging is not automatically beneficial; even perfect diagnostics can be too slow. This is a comparison of specified policies, not a global optimum or clinical recommendation.
Branches: punchline timing trades suspense against lost attention; absence has opportunity cost; disobedient instrument rejects unbounded rehearsal; structural memory records decision deadlines; reciprocal adaptation models state changes during delay; biological regulation analogy concerns response latency, not validated physiology. Open: state transitions, residual disturbance, asymmetric diagnostic errors, individual risk constraints. CI: parent records partial Nov 30 inspection, not duplicated; push/manual runs unverified. Direct studio coordination outstanding; isolated new research file, no production changes or paid services.
## Reproduce
```js
const lo=4/103,hi=1048576/1048675;
const loss=(p,s,c,d)=>c+(1-s)*(1-p)+10*p*(1-s)+d*p;
const rows=[0,.1,.25,.5,1].map(d=>({d,w:Math.max(loss(lo,.95,.15,d),loss(hi,.95,.15,d))}));
const threshold=(10/11-.15-.05)/hi-.45;
const checks=[Math.abs(loss(1,.95,.15,0)-.65)<1e-12,rows[0].w<10/11,rows[3].w>10/11,Math.abs(loss(hi,.95,.15,threshold)-10/11)<1e-12];
if(!checks.every(Boolean))throw Error('regression');
console.log({rows,threshold,checks});
```
