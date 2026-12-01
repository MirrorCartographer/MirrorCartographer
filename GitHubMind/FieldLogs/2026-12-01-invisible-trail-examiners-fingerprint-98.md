# IT-20261201-98 — The examiner's fingerprint
Durable parent: [94](2026-12-01-invisible-trail-echo-tax-94.md), retrieved from main. Conceptual parents: 95–97 (publication not verified).
Hypothesis: randomization alone cannot eliminate evaluation bias if test and deployment contexts remain distinguishable.
Model: binary visible cue C, prevalence p in evaluation and q in deployment; invariant conditional success rates a,b. Evaluation success M=p*a+(1-p)*b, deployment D=q*a+(1-q)*b. Exact gap (p-q)*(a-b); absolute gap bounded by |p-q|, the total variation distance of the cue distributions. Bound tight at a=1,b=0. Example p=.9,q=.1,a=.99,b=.6 gives M=.951,D=.639. Matching cue prevalence removes this gap only under conditional invariance. General bounded-score TV inequality is established mathematics, not a novel theorem.
Experiment: exact numerical grid of 53361 parameter combinations plus example and tightness assertions, executed successfully in JS.
```js
const near=(a,b)=>Math.abs(a-b)<1e-10;
function audit(p,q,a,b){return [p*a+(1-p)*b,q*a+(1-q)*b]}
let count=0;
for(let i=0;i<=20;i++)for(let j=0;j<=20;j++)for(let k=0;k<=10;k++)for(let l=0;l<=10;l++){let p=i/20,q=j/20,a=k/10,b=l/10;let [x,y]=audit(p,q,a,b);if(Math.abs(x-y)>Math.abs(p-q)+1e-10)throw Error("bound");count++}
if(!near(audit(.9,.1,.99,.6)[0],.951)||!near(audit(.9,.1,.99,.6)[1],.639))throw Error("example");
if(!near(audit(.9,.1,1,0)[0]-audit(.9,.1,1,0)[1],.8))throw Error("tightness");

console.log(count)
```
Counterexample: identical visible cue distributions do not guarantee generalization if hidden cues or conditional success rates differ. Random seeds provide reproducibility but not representativeness. Proposed next experiment: synthetic paired contexts with held-out cue families, precommitted seeds, negative controls, and explicit deployment sampling; report uncertainty rather than infer absence of leakage from failed detection.
Six trails: punchline—anticipation cue; absence—unmeasured context; disobedient instrument—reject unsupported generalization; structural memory—retain evaluation context and seed; reciprocal adaptation—test recognition as a changing variable; biological regulation—context-dependent responses, analogy only. No consciousness or efficacy claims.
CI: Dec 1 partial inspection confirmed in durable parent 94; not duplicated; push/manual conclusions unverified. Seven repositories freshly enumerated. Isolated nonpersonal research, no production changes or paid services. Direct studio coordination unverified.
