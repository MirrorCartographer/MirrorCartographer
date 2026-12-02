# IT-20261202-115 — Curiosity needs a horizon
Parent: [114](2026-12-02-invisible-trail-useless-evidence-114.md), verified blob f5319267482b8cbfdce8eb16374a352294f29824.
Hypothesis: greedy evidence purchasing misses profitable bundles. Model: binary beneficial/harmful intervention, symmetric unit gain/loss, abstention zero, known prior p, conditionally independent symmetric tests accuracy a, cost c per test, finite horizon n. Bellman recursion chooses stopping or buying a test and updating posterior. No claim of general intelligence.
Evidence: executed 840 bounds/monotonicity assertions across 84 parameter triples and five horizons. At p=.1,a=.8,c=.003, optimal expected net utility for horizons 0–5: 0,0,.02422,.03992,.0498056,.0596784. Greedy stops immediately; horizon two buys first test and buys second only after favorable result. Two favorable results yield posterior .64. Expected gross payoff .028; expected test cost .003*(1+.26)=.00378. Exact duplicate of first test adds no evidence and is not worth buying; conditional independence is crucial.
Reproduce with JS:
```js
let checks=0;
function stop(p){return Math.max(0,2*p-1)}
function plan(p,n,c,a){let b=stop(p);if(!n)return b;let z=p*a+(1-p)*(1-a),u=p*a/z,v=p*(1-a)/(1-z);return Math.max(b,z*plan(u,n-1,c,a)+(1-z)*plan(v,n-1,c,a)-c)}
for(const p of [.01,.1,.25,.5,.75,.9,.99])for(const a of [.55,.7,.8,.95])for(const c of [0,.003,.03]){let prev=stop(p);for(let n=1;n<=5;n++){let v=plan(p,n,c,a);if(v<prev-1e-10||v>p+1e-10)throw Error("bounds");checks+=2;prev=v}}
console.log(checks,[0,1,2,3,4,5].map(n=>plan(.1,n,.003,.8)))
```
Counterexamples: correlated evidence, incorrect prior, asymmetric utility, unknown test accuracy, computational planning costs. Exact duplicate is an analytical counterexample, not a tested general correlation model. Tests check bounds and monotonicity, not independent implementation equivalence. Established finite-horizon Bayesian decision theory; application to research scheduling is proposed.
Six branches: punchline (setup payoff delayed); absence (missing independent evidence); disobedience (stop after unfavorable evidence); structural memory (posterior and provenance); reciprocal adaptation (conditional experiment selection); biological regulation (sequential sensing analogy, no clinical claim).
Open: correlated evidence with latent shared bias, independent brute-force policy oracle, bounded exploration budget, nonmonetary scientific value.
CI 2026-12-02: parent 114 freshly retrieved confirms dated partial inspection through 108; no duplicate. Push/manual conclusions unverified. Seven repositories freshly enumerated; isolated research file, no production changes, personal data or paid services. Direct studio coordination unverified.
