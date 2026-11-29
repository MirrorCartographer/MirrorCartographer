# IT-20261128-37 — The price of knowing
Parent: [IT-20261128-36](2026-11-28-invisible-trail-road-not-sampled-36.md), retrieved on main.
Hypothesis: information gain and immediate decision value diverge. Exact binary Bayesian experiment, symmetric diagnostic accuracy, equal reward for correct decisions, cost in reward units. Results: {"results":[{"prior":0.95,"accuracy":0.8,"cost":0.01,"gain":0.056083208659175376,"decisionGain":0,"net":-0.01},{"prior":0.55,"accuracy":0.8,"cost":0.01,"gain":0.2754734936803773,"decisionGain":0.25,"net":0.24},{"prior":0.95,"accuracy":0.99,"cost":0.01,"gain":0.24266929997627348,"decisionGain":0.040000000000000036,"net":0.030000000000000034},{"prior":0.5,"accuracy":0.8,"cost":0.35,"gain":0.2780719051126377,"decisionGain":0.30000000000000004,"net":-0.04999999999999993}],"tests":[true,true,true,true,true]}
Counterexample: a weak test can reduce entropy without changing the optimal action; sequential tests may still be valuable, asymmetric losses and future decisions alter value. Established Bayesian decision theory, not a novel theorem. Proposed application: separate epistemic and action-value budgets. Punchline: a detective pays for evidence that changes nothing; absence: untested alternatives; disobedient instrument: challenge utility function; structural memory: retain posterior even if action unchanged; reciprocal adaptation: future utility changes; biological regulation: costly sensing analogy only. Open branches: sequential test complementarity, asymmetric losses, model misspecification. Seven repos rediscovered. Prior dated partial mesh check confirmed in parent; not duplicated, push/manual statuses unverified. Isolated new file, no direct studio coordination, no paid services or website edits.
```js
function entropy(p){return p===0||p===1?0:-p*Math.log2(p)-(1-p)*Math.log2(1-p)}
function evaluate(prior,accuracy,cost){
const py=prior*accuracy+(1-prior)*(1-accuracy);
const post1=prior*accuracy/py,post0=prior*(1-accuracy)/(1-py);
const gain=entropy(prior)-py*entropy(post1)-(1-py)*entropy(post0);
const before=Math.max(prior,1-prior);
const after=Math.max(prior*accuracy,(1-prior)*(1-accuracy))+Math.max(prior*(1-accuracy),(1-prior)*accuracy);
return {prior,accuracy,cost,gain,decisionGain:after-before,net:after-before-cost};
}
const results=[evaluate(.95,.8,.01),evaluate(.55,.8,.01),evaluate(.95,.99,.01),evaluate(.5,.8,.35)];
const tests=[results[0].gain>0,Math.abs(results[0].decisionGain)<1e-12,results[1].net>0,results[2].net>0,results[3].net<0];
if(!tests.every(Boolean))throw Error("failed");
console.log(results,tests);
```
