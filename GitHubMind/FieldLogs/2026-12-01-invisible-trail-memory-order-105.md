# IT-20261201-105 — The memory that forgets order
Durable parent: [101](2026-12-01-invisible-trail-created-evidence-101.md), freshly retrieved. Conceptual parents: 102–104, publication unverified.
Hypothesis: motif retention and sensitivity to encounter order are separate design objectives. A leaky accumulator x'=lambda*x+u yields x_AB=lambda*A+B and x_BA=lambda*B+A, so their difference is (lambda-1)(A-B). At lambda=1 it retains the sum perfectly but loses order completely. At lambda=0 it distinguishes final motifs but loses the first. This is an exact linear algebra result, not a claim of semantic memory. For lambda<1 bounded inputs yield bounded state; lambda=1 is not generally bounded. Counterexample: identical motifs cannot distinguish order at any lambda. An explicit ordered trace or separate temporal channel can preserve order without relying on leakage. Open experiment: compare equal-budget trace, accumulator and recurrent dynamics on held-out motif permutations; test replay and sham input controls. No empirical artistic or biological claims.
Evidence: 224 numerical assertions executed, reproducible JS below.
```js
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const motifs=[[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]];
const step=(x,u,l)=>x.map((v,i)=>l*v+u[i]);
let checks=0;
for(const l of [0,.25,.5,.75,.9,.99,1])for(const a of motifs)for(const b of motifs){
 let x=step(step([0,0,0,0],a,l),b,l);
 let y=step(step([0,0,0,0],b,l),a,l);
 let d=x.map((v,i)=>v-y[i]);
 let expected=a.map((v,i)=>(l-1)*(v-b[i]));
 if(d.some((v,i)=>Math.abs(v-expected[i])>1e-12))throw Error("order");
 checks++;
 if(Math.abs(dot(d,d)-(1-l)**2*dot(a.map((v,i)=>v-b[i]),a.map((v,i)=>v-b[i])))>1e-12)throw Error("norm");
 checks++;
}
console.log(checks);
```
Branches: punchline—order changes interpretation; absence—missing chronology despite retained content; disobedient instrument—reject bag-of-events equivalence; structural memory—separate chronology from content; reciprocal adaptation—test reversed encounters; biological regulation—compare temporal integration and sequence sensitivity, analogy only.
CI: Dec 1 partial check confirmed in parent 101, not duplicated; push/manual conclusions unverified. Seven repositories enumerated; isolated new research file avoids shared production paths. Direct studio coordination unverified. No personal data or paid services.
