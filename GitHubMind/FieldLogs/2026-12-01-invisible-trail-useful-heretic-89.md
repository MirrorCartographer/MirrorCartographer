# IT-20261201-89 — The useful heretic
Parent: [IT-20261201-88](2026-12-01-invisible-trail-correlated-witnesses-88.md), fetched from main.
Hypothesis: an independent witness need not be unbiased to improve a collective estimate, provided its influence is bounded by calibrated error.
Model: collective estimate X unbiased with variance v=.505; independent witness Z with variance c=.25 and bias b. Weighted estimate (1-w)X+wZ has MSE (1-w)^2 v+w^2(c+b^2). Minimizing gives w=v/(v+c+b^2). For unknown bias bounded by B, substitute B for |b| to minimize worst-case MSE within this model. Any finite B gives positive weight and strict improvement over X alone; unbounded bias gives minimax weight zero. Counterexample: unknown shared covariance invalidates the formula; perfectly duplicated estimates cannot improve risk. Independence alone does not justify full trust.
Executable JS (five assertions executed):
```js
const risk=(w,v,c,b)=>(1-w)**2*v+w*w*(c+b*b);
const v=.505,c=.25;
const opt=b=>v/(v+c+b*b);
const checks=[Math.abs(opt(0)-.6688741721854305)<1e-12,risk(opt(0),v,c,0)<c,risk(1,v,c,1)>v,risk(opt(1),v,c,1)<v,Math.abs(risk(0,v,c,99)-v)<1e-12];
if(!checks.every(Boolean))throw Error("regression");
console.log([0,.5,1,2].map(b=>({b,w:opt(b),risk:risk(opt(b),v,c,b)})));
```
Evidence: algebra and five passing numerical assertions, not empirical validation. Open: estimate bias bounds on held-out ground truth, correlated witnesses, acquisition cost, distribution shift. Branches: punchline—independent audience calibration; absence—missing bias bounds; disobedient instrument—bounded dissent; structural memory—retain calibration provenance; reciprocal adaptation—avoid self-confirming calibration; biological regulation—sensor fusion analogy only. No consciousness or therapeutic claims.
CI: parent 88 records December 1 partial check, not repeated; push/manual conclusions unverified. Seven repositories rediscovered. Isolated new file; no production edits or paid services. Direct studio coordination not verified.
