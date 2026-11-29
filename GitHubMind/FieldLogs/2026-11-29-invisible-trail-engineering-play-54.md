# IT-20261129-54 — Engineering of play
Parent: [53](2026-11-29-invisible-trail-error-economics-53.md), fetched on main. Hypothesis: a reversible diagnostic probe can reduce Bayes decision loss, but only if its information value exceeds its cost. Binary state prior .1; false intervention and missed change each cost 10; probe cost includes delay and side effects by assumption. Choose minimum joint expected loss independently for positive and negative results. Exact results: [{"sensitivity":0.9,"specificity":0.99,"cost":0.1,"direct":1,"staged":0.29000000000000004,"breakEven":0.8099999999999999},{"sensitivity":0.9,"specificity":0.9,"cost":0.1,"direct":1,"staged":1.0999999999999996,"breakEven":2.220446049250313e-16},{"sensitivity":0.9,"specificity":0.99,"cost":0.9,"direct":1,"staged":1.09,"breakEven":0.8099999999999999},{"sensitivity":0.5,"specificity":0.5,"cost":0,"direct":1,"staged":1,"breakEven":0}]; assertions [true,true,true,true]. Counterexample: 90% sensitivity and 90% specificity produces no decision value at this prior and cost ratio; an uninformative probe also has none. This is a one-step value-of-information model, not a full optimal stopping comparison or evidence of biological equivalence. Open branches: repeated probes with correlated errors; unknown probe costs; delayed feedback. Six trails: punchline (cheap interpretive trial), absence (negative results), disobedient instrument (test before acting), structural memory (retain probe outcomes), reciprocal adaptation (feedback), biological regulation (exploratory analogy only). Seven repositories rediscovered; parent records partial Nov 29 mesh inspection, not duplicated; push/manual unknown. Isolated file, no direct studio coordination, no personal data or paid services.
## Reproduce
```js
const prior=.1, miss=10, harm=10;
const solve=(sensitivity,specificity,cost)=>{
const direct=Math.min(prior*miss,(1-prior)*harm);
const positive=Math.min(prior*sensitivity*miss,(1-prior)*(1-specificity)*harm);
const negative=Math.min(prior*(1-sensitivity)*miss,(1-prior)*specificity*harm);
return {sensitivity,specificity,cost,direct,staged:cost+positive+negative,breakEven:direct-positive-negative};
};
const rows=[solve(.9,.99,.1),solve(.9,.9,.1),solve(.9,.99,.9),solve(.5,.5,0)];
const checks=[rows[0].staged<rows[0].direct,rows[1].staged>=rows[1].direct-1e-12,rows[2].staged>rows[2].direct,Math.abs(rows[3].staged-rows[3].direct)<1e-12];
if(!checks.every(Boolean))throw Error("failed");
console.log(rows,checks);
```
