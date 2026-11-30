# IT-20261130-70 — Curiosity has a horizon
Parent: [69](2026-11-30-invisible-trail-information-value-69.md), fetched on main. Seven repositories enumerated; isolated field log selected.
Hypothesis: a probe with zero immediate decision value can be the first step of a valuable sequence. Same binary event and loss as parent, independent conditional probes of accuracy .8, prior .01, cost .001 each. Exact finite-horizon enumeration, no empirical biological claims.
Results: [{"n":0,"fixed":0.1,"optimal":0.1},{"n":1,"fixed":0.09999999999999999,"optimal":0.1},{"n":2,"fixed":0.0756,"optimal":0.07680600000000001},{"n":3,"fixed":0.05672,"optimal":0.057971999999999996},{"n":4,"fixed":0.045008,"optimal":0.047472880000000016},{"n":5,"fixed":0.032924800000000004,"optimal":0.035432160000000004},{"n":6,"fixed":0.026678400000000005,"optimal":0.03023994240000001}]
Four assertions passed in JavaScript: zero one-step value, positive two-step gross value, positive two-step net adaptive value, monotone optimal horizon value. Greedy one-step policy stops; two-step policy can continue. Counterexample: sufficiently high probe costs eliminate advantage; correlated probes invalidate independence. Open branch: correlated evidence, unknown model and budget allocation. Punchline: setup gains value from later callback; absence: latent decision boundary; disobedience: reject greedy stopping; structural memory: retain first observation; reciprocal adaptation: conditional continuation; biological regulation: analogy only.
CI: parent records Nov 30 partial check, no duplicate; push/manual unverified. Direct studio coordination outstanding; isolated file, no paid services.
## Reproduce
```js
function risk(p){return Math.min(10*p,1-p)}
function probe(p){let a=.2+.6*p;return [[a,.8*p/a],[1-a,.2*p/(1-a)]]}
function fixed(p,n){return n?probe(p).reduce((s,[w,q])=>s+w*fixed(q,n-1),0):risk(p)}
function opt(p,n,c){if(!n)return risk(p);return Math.min(risk(p),c+probe(p).reduce((s,[w,q])=>s+w*opt(q,n-1,c),0))}
const p=.01,c=.001;const rows=Array.from({length:7},(_,n)=>({n,fixed:fixed(p,n),optimal:opt(p,n,c)}));
if(Math.abs(rows[1].fixed-rows[0].fixed)>1e-10||!(rows[2].fixed<rows[0].fixed)||!(rows[2].optimal<rows[0].optimal)||!rows.every((r,i)=>!i||r.optimal<=rows[i-1].optimal+1e-10))throw Error("assertion");
console.log(rows);
```
