# IT-20261202-127 — The shadow observer
Durable parent: [124](2026-12-02-invisible-trail-cost-of-stasis-124.md), freshly retrieved. Conceptual parent: 126, not verified durable.
Hypothesis: randomized inspection with a common independent endpoint detector can separate natural disturbances from inspection-induced disturbances under a monotone binary model.
Model: baseline event probability p; active inspection causes an event with probability q conditional on no baseline event. Common detector sensitivity s, zero false positives, no interference between trials. Random assignment independent of baseline. Active rate A=s*(p+(1-p)*q); control rate C=s*p. With known s, p=C/s and q=(A-C)/(s-C), except p=1. A-C is identifiable as an observed causal contrast even without known s, but q is not.
Evidence: worlds (p=.335,q=0) and (p=.05,q=.3) have identical active rate .335 with perfect detector; control rates .335 and .05 distinguish them. Counterexample: unequal detector sensitivities can mimic intervention effect: p=.2,q=0, active sensitivity 1 and control sensitivity .5 produce rates .2 and .1. Randomization alone cannot fix differential measurement. No empirical claim.
Executed 210 exact numerical assertions over 75 parameter combinations in JavaScript:
```js
let checks=0;
for(const p of [0,.05,.2,.5,1])for(const q of [0,.1,.3,.8,1])for(const s of [.2,.5,1]){
 const active=s*(p+(1-p)*q), passive=s*p;
 if(Math.abs(passive/s-p)>1e-12)throw Error("p");checks++;
 if(p<1){if(Math.abs((active-passive)/(s-passive)-q)>1e-12)throw Error("q");checks++}
 if(active+1e-12<passive)throw Error("monotonic");checks++;
}
console.log(checks);
```
Branches: punchline (asking for ratings can change experience); absence (randomized nonintervention); disobedient instrument (challenge observer causality); structural memory (store assignment and endpoint provenance); reciprocal adaptation (carryover and interference); biological regulation (measurement perturbation analogy only).
Open: finite samples, common detector validation, carryover, dynamic feedback, false positives, prevention as well as induction. Established causal inference, proposed application.
CI 2026-12-02: parent ledger confirms partial inspection; no duplicate; push/manual conclusions remain unverified. Seven repositories enumerated. Isolated research file; direct studio coordination unverified; no paid services, personal data or production changes.
