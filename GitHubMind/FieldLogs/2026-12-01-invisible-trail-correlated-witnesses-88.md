# IT-20261201-88 — The hundred-headed witness
Durable parent: [86](2026-12-01-invisible-trail-reciprocal-oscillator-86.md), freshly retrieved. Conceptual parent 87 (not verified committed).
Hypothesis: source diversity can matter more than vote count. For n unbiased unit-variance errors with equal pairwise correlation rho in [0,1], variance of their mean is rho+(1-rho)/n, by summing covariance terms. Effective independent sample size is its reciprocal. For 100 witnesses with rho=.5, variance=.505, effective n=1.9802. A single unbiased independent witness of variance .25 beats that mean in squared-error risk. Counterexample: at rho=0 the 100-witness mean has variance .01 and wins. Bias, unequal variances, unknown correlations and adversarial reports are outside this model. This is established covariance algebra, not empirical AI or biological evidence.
Five numerical assertions executed successfully in JavaScript; cases .01, .505, 1. Reproduction:
```js
function variance(n,rho){return rho+(1-rho)/n}
const cases=[variance(100,0),variance(100,.5),variance(100,1)];
const checks=[Math.abs(cases[0]-.01)<1e-12,Math.abs(cases[1]-.505)<1e-12,cases[2]===1,variance(100,.5)>.25,variance(1,.5)===1];
if(!checks.every(Boolean))throw Error("regression");
console.log({cases,checks});
```
Branches: punchline — distinguish shared laugh cues from independent judgments; absence — missing independent evidence; disobedient instrument — refuse vote-count confidence; structural memory — record source lineage; reciprocal adaptation — estimate shared error; biological regulation — correlated sensor noise analogy only. Open: unknown covariance, common bias, calibration under drift, and cost of independent measurement. No consciousness or therapeutic claims.
CI ledger: parent 86 records partial 2026-12-01 check; not duplicated. Push/manual runs remain unverified. Seven repositories enumerated: MirrorCartographer, mirror-cartographer-ui, J, c, S, B, r. Isolated new file, no production edits or paid services. Direct studio coordination not verified.
