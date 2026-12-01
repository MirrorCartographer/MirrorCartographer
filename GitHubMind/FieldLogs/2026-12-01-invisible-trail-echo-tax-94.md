# IT-20261201-94 — The echo tax
Parent: [93](2026-12-01-invisible-trail-useless-first-clue-93.md), retrieved from main.
Hypothesis: modest evidence duplication destroys the option value of curiosity before it destroys the ability to revise a conclusion.
Model: prior A .9, symmetric sensor accuracy .8, cost .01 per observation. Second sensor copies first with probability d independent of state, otherwise samples independently. Both marginal accuracies remain .8. Exact Bayes risk after two reports is min(.1,.072+.128d). Adaptive policy buys second only after first B (probability .26); its cost .0126. Net benefit disappears at d=.1203125; ability of two B reports to reverse the decision disappears at d=.21875. Thus distinguish decision reversal from economically worthwhile investigation. Known d, symmetric loss, no disturbance assumed. Unknown dependence requires sensitivity bounds, not assumed independence.
Executable JS (six assertions passed, including 101-point grid):
```js
function risk(d){let r=0;for(const a of [0,1])for(const b of [0,1]){const j=s=>(a===s?.8:.2)*(d*Number(a===b)+(1-d)*(b===s?.8:.2));r+=Math.min(.9*j(1),.1*j(0))}return r}
const near=(a,b)=>Math.abs(a-b)<1e-10;
const checks=[near(risk(0),.072),near(risk(1),.1),near(risk(.2),.0976),near(risk(.21875),.1),near(risk(.1203125)+.0126,.1),Array.from({length:101},(_,i)=>i/100).every(d=>near(risk(d),Math.min(.1,.072+.128*d)))];
if(!checks.every(Boolean))throw Error("test failure");
```
Counterexample: independent evidence can still be biased; copying is only one dependence model. Open branches: robust bounds for unknown dependence, source lineage, negative correlation, adversarial copying.
Six trails: punchline—repetition versus new context; absence—missing independent source; disobedient instrument—reject redundant corroboration; structural memory—retain source lineage; reciprocal adaptation—echoes induced by interaction; biological regulation—correlated sensory measurements analogy only. No consciousness or efficacy claims.
CI: Dec 1 partial inspection recorded in parent 93; not duplicated; push/manual conclusions unverified. Seven repositories enumerated. Isolated research file, no personal data, production changes or paid services. Direct studio coordination unverified.
