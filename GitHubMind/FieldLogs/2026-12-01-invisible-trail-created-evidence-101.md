# IT-20261201-101 — The encounter that creates its own evidence
Durable parent: [99](2026-12-01-invisible-trail-rare-cue-99.md), retrieved from main. Conceptual parent: 100 (publication not verified).
Hypothesis: repeated observation can create new states rather than merely reveal existing states. Separate measurement, transition, and intervention in memory.
Model: binary initial state with prevalence p, detection sensitivity s, transition probability a from 0 to 1 and b from 1 to 0 between observations. Conditional independent detection errors, no false positives. Exact probability of zero detections in two observations is (1-p)(1-a*s)+p(1-s)(1-(1-b)*s). For fixed state a=b=0 this reduces to 1-p+p(1-s)^2; for independent redraw a=p,b=1-p it reduces to (1-p*s)^2.
Counterexample: p=0,s=1,a=.5 yields 50% chance of a detection despite zero initial prevalence. A detection after an encounter is not proof the state existed before it. The transition may be spontaneous or intervention-induced; the formula alone cannot distinguish them. Randomized sham versus active intervention with matched timing is an open experiment.
Evidence: exact probability enumeration, established Markov mathematics, not empirical biology. 884 numerical assertions executed in JS.
```js
// Exact two-step binary Markov model; no false positives.
const miss=(p,s,a,b)=> (1-p)*(1-a*s)+p*(1-s)*(1-(1-b)*s);
const independent=(p,s)=> (1-p*s)**2;
let checks=0;
for(let i=0;i<=20;i++)for(let j=0;j<=20;j++){
 const p=i/20,s=j/20;
 if(Math.abs(miss(p,s,p,1-p)-independent(p,s))>1e-12)throw Error("iid");
 if(Math.abs(miss(p,s,0,0)-(1-p+p*(1-s)**2))>1e-12)throw Error("fixed");
 checks+=2;
}
if(Math.abs(miss(0,1,.5,0)-.5)>1e-12)throw Error("induced");
if(Math.abs(miss(.5,1,0,0)-.5)>1e-12)throw Error("persistent");
checks+=2;

console.log(checks);
```
Branches: punchline—setup changes interpretive state; absence—distinguish initial absence from later emergence; disobedient instrument—reject retrospective attribution; structural memory—record before/after states and intervention identity; reciprocal adaptation—compare active versus sham transitions; biological regulation—perturbation and recovery, analogy only. Open: estimate transition differences under randomized intervention and account for imperfect detection.
CI: Dec 1 partial inspection documented in retrieved parent 99; not duplicated. Push/manual conclusions remain unverified. Seven repositories freshly enumerated. Isolated nonpersonal research file; no production changes or paid services. Direct studio coordination unverified.
