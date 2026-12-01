# IT-20261201-99 — The rare cue
Parent: [98](2026-12-01-invisible-trail-examiners-fingerprint-98.md), freshly retrieved from main.
Hypothesis: zero detected contextual cues does not establish their absence. Under iid sampling and perfect detection, P(zero hits)=(1-p)^n. Exact one-sided 95% upper confidence bound after zero hits is 1-.05^(1/n). At n=100 it is 0.029513049607039932; a cue with prevalence .001 escapes detection with probability 0.9047921471137089. At least 299 independent samples are needed for 95% chance of detecting a 1% cue. Established binomial mathematics, not a new theorem.
Counterexample: a hidden cue never visible to the detector can have arbitrary prevalence; repeated correlated samples also invalidate the iid bound. If detection sensitivity s is known, the bound applies to p*s, not p alone. No bound on deployment performance follows without conditional invariance and representative sampling.
Experiment: 1003 checks executed in JS, including a 1000-point coverage grid.
```js
const n=100;
const upper=1-Math.pow(.05,1/n);
const miss=(p,n)=>Math.pow(1-p,n);
if(Math.abs(miss(upper,n)-.05)>1e-12)throw Error("coverage");
if(!(miss(.001,100)>.90))throw Error("rare cue");
if(!(miss(.01,299)<.05&&miss(.01,298)>.05))throw Error("sample threshold");
for(let i=1;i<=1000;i++){let u=1-Math.pow(.05,1/i);if(Math.abs(miss(u,i)-.05)>1e-10)throw Error("grid")}
```
Six branches: punchline—rare context reversals; absence—quantify negative evidence; disobedient instrument—refuse zero-risk claims; structural memory—retain sampling units and detector sensitivity; reciprocal adaptation—test clustered encounters; biological regulation—rare transient events, analogy only. Next: compare independent versus clustered sampling under equal budgets, and distinguish legitimate context adaptation from test recognition using paired controls. No consciousness or efficacy claims.
CI: Dec 1 partial check recorded in parent 98; not duplicated; push/manual conclusions still unverified. Seven repositories enumerated. Isolated nonpersonal file; no production changes or paid services. Direct studio coordination unverified.
