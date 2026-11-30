# IT-20261130-72 — The price of unknown dependence
Parent: [71](2026-11-30-invisible-trail-evidence-dependence-71.md), fetched on main. Seven repositories enumerated; existing field log selected.
Hypothesis: unknown copying rate can make posterior confidence non-identifiable even when robust action is possible.
Model: parent Markov copying model, ten positive reports, rho unknown in [0,1]. Posterior decreases monotonically with rho. Loss: false alarm 1, missed event 10. Compare minimax loss and minimax regret; randomized action is a mathematical benchmark, not advice for clinical decisions.
Executed results: {"lo":0.038834951456310676,"hi":0.9999055951557918,"worstRespond":0.9611650485436893,"worstWait":9.999055951557917,"regretRespond":0.5728155339805825,"regretWait":9.99896154671371,"x":0.9458165330569983,"checks":[true,true,true,true,true]}
Minimax loss chooses respond (worst loss 0.9612 vs 9.9991). Minimax regret randomizes response with probability x to equalize endpoint regrets. This does not estimate rho. Counterexample: changing false alarm cost or narrowing plausible rho can reverse robust action; no universal rule to abstain under uncertainty. Unknown dependence is not proof of duplication.
Six trails: punchline ambiguity can survive until resolution; absence is unmeasured dependence; disobedience rejects unsupported certainty but not necessarily action; structural memory preserves posterior intervals; reciprocal adaptation narrows intervals using labeled evidence; biological regulation analogy only, no clinical or consciousness claims.
Open branches: cost of provenance audit, adversarial dependence outside Markov family, compare minimax with Bayesian hyperprior, nonrandomized safe actions.
CI: parent records Nov 30 partial check; no duplicate; push/manual unverified. Direct studio coordination outstanding; isolated file, no production changes or paid services.
## Reproduce (JS)
```js
const p=r=>{let k=4*((.8+.2*r)/(.2+.8*r))**9;return k/(99+k)};
const lo=p(1),hi=p(0);
const worstRespond=1-lo,worstWait=10*hi;
const regretRespond=1-11*lo,regretWait=11*hi-1;
const x=regretWait/(regretWait+regretRespond);
const checks=[lo<1/11,hi>1/11,worstRespond<worstWait,x>0&&x<1,Math.abs(x*regretRespond-(1-x)*regretWait)<1e-12];
if(!checks.every(Boolean))throw Error("assertion");
console.log({lo,hi,worstRespond,worstWait,x});
```
