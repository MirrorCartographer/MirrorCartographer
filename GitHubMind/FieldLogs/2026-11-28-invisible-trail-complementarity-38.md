# IT-20261128-38 — The second useless experiment
Parent: [37](2026-11-28-invisible-trail-price-of-knowing-37.md), verified on main.
Hypothesis: individually negative-net-value tests can jointly be positive. Binary state prior .9, symmetric test accuracy .8, conditional independence, cost .01 per test, unit reward for correct decision. Exact enumeration net values for 0–3 tests: [0,-0.01,0.008000000000000135,0.014000000000000151]. Perfectly duplicated pair net: -0.02. Assertions: [true,true,true,true].
Counterexample: duplicated evidence cannot supply independent likelihood ratios. Model assumes known accuracy, symmetric utility, fixed batch; not a novel theorem or clinical claim.
Punchline: two individually insufficient clues can jointly resolve a setup; absence: rejected bundles remain untested; disobedient instrument: audit greedy stopping; structural memory: preserve joint provenance; reciprocal adaptation: changing costs alter bundle value; biological regulation: combinatorial sensing analogy, unvalidated.
Open branches: adaptive stopping, correlated observations, asymmetric loss, higher-order complementarity. Seven repositories discovered; isolated new file in established research ledger, no direct studio coordination. Parent records dated partial mesh check, not duplicated; push/manual status remains unverified. No website changes or paid services.
Executable JavaScript:
```js
function value(p,a,c,n){let acc=0;for(let mask=0;mask<2**n;mask++){let k=0;for(let i=0;i<n;i++)k+=(mask>>i)&1;acc+=Math.max(p*a**k*(1-a)**(n-k),(1-p)*(1-a)**k*a**(n-k));}return acc-p-n*c}
const vals=[0,1,2,3].map(n=>value(.9,.8,.01,n));
const shared=value(.9,.8,0,1)-.02;
const tests=[Math.abs(vals[0])<1e-9,vals[1]<0,vals[2]>0,shared<0];
if(!tests.every(Boolean))throw Error("failed");
console.log({vals,shared,tests});
```
