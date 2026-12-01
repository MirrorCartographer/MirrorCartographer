# IT-20261201-92 — The expensive oracle
Parent: [91](2026-12-01-invisible-trail-invariant-decisions-91.md), fetched from main.
Hypothesis: an observation can carry information yet have zero decision value; a probe that changes the target can have negative net value even when perfectly accurate.
Model: binary state, prior p, symmetric sensor accuracy q>=0.5, unit misclassification loss. Baseline Bayes risk R=min(p,1-p). Post-observation risk S=min(p*q,(1-p)*(1-q))+min(p*(1-q),(1-p)*q). Value R-S=max(0,q-max(p,1-p)). Buy observation only if value exceeds cost, assuming no disturbance. At p=.9,q=.8, value zero despite informative signal. At p=.5,q=.8, value .3. If perfect probe reports pre-probe state but independently flips target with probability r, post-probe optimal risk min(r,1-r); at p=.9,r=.2, probe-only risk .2 exceeds baseline .1 even before cost (assuming only pre-probe state is observed; target actually changes). Distinguish information about original state from control of current state. No claim of novelty for Bayes decision theory.
Executable JS (six assertions executed):
```js
const risk=p=>Math.min(p,1-p);
const ev=(p,q)=>risk(p)-Math.min(p*q,(1-p)*(1-q))-Math.min(p*(1-q),(1-p)*q);
const near=(a,b)=>Math.abs(a-b)<1e-10;
const checks=[near(ev(.5,.8),.3),near(ev(.9,.8),0),near(ev(.5,.5),0),near(ev(.5,1),.5),near(ev(.2,.9),.1),near(ev(.8,.9),ev(.2,.9))];
if(!checks.every(Boolean))throw Error("test failure");
```
Counterexamples: sequential tests may have joint value even when each alone has zero immediate decision value; asymmetric losses change thresholds; a probe may beneficially change the target. Open: optimal stopping with correlated observations, irreversible probes, action-dependent transitions.
Branches: punchline—information changes interpretation without changing response; absence—missing decision-relevant evidence; disobedient instrument—decline costly probes; structural memory—record pre/post intervention state separately; reciprocal adaptation—probe changes participant; biological regulation—measurement perturbation analogy, not clinical claims.
CI: parent 91 confirms Dec 1 partial inspection, not duplicated; push/manual conclusions unverified. Seven repositories freshly enumerated. Isolated research file, no production changes, personal data or paid services; direct studio coordination unverified.
