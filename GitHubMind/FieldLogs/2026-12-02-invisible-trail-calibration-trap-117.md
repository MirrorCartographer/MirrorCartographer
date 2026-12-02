# IT-20261202-117 — The calibration trap
Durable parent: [115](2026-12-02-invisible-trail-curiosity-horizon-115.md), freshly retrieved. Conceptual parent 116 (chat report, publication not verified).
Hypothesis: controlled known-input trials reveal shared inversion errors that passive joint observations cannot identify.
Model: fair binary truth T, shared inversion B~Bernoulli(q), independent errors I,J~Bernoulli(e), mutually independent; X=T xor B xor I, Y=T xor B xor J. Passive joint distribution is invariant in q because T xor B is fair. Under known T=0, P(X=1)=e+q(1-2e). If e known and !=.5, q identifiable. At e=.5 anchor fails. Unknown e, unequal errors, nonrepresentative calibration, anchor corruption and nonstationary q remain counterexamples. No general causal identification claim.
Evidence: 204 assertions executed over 30 parameter pairs, including exact passive joint invariance and anchored recovery. At e=.1, q=0 or .3 both give passive probabilities [.41,.09,.09,.41]; anchored error rises from .1 to .34. Established probability theory, proposed application to agent calibration.
Reproduce:
```js
let checks=0;
function dist(q,e,anchor){let d=Array(8).fill(0);for(let t=0;t<2;t++)for(let b=0;b<2;b++)for(let i=0;i<2;i++)for(let j=0;j<2;j++){if(anchor!==null&&t!==anchor)continue;let w=(anchor===null?.5:1)*(b?q:1-q)*(i?e:1-e)*(j?e:1-e);let x=t^b^i,y=t^b^j;d[2*x+y]+=w;d[4+x]+=w;}return d}
function near(a,b){if(Math.abs(a-b)>1e-10)throw Error("mismatch");checks++}
for(let e of [0,.1,.25,.49,.5])for(let q of [0,.1,.3,.5,.9,1]){let d=dist(q,e,null),base=dist(0,e,null),a=dist(q,e,0);for(let k=0;k<4;k++)near(d[k],base[k]);near(a[5],e+q*(1-2*e));near(a.slice(0,4).reduce((x,y)=>x+y,0),1);if(e<.5)near((a[5]-e)/(1-2*e),q)}
console.log(checks);
```
Six branches: punchline (known setup versus ambiguous interpretation); absence (unobserved truth); disobedience (demand a calibration challenge); structural memory (store intervention provenance); reciprocal adaptation (test before mutual correction); biological regulation (controlled perturbation analogy only).
Open: unknown anchor reliability, finite sample confidence, intervention-induced distribution shift, independent error calibration. Test on synthetic agent tasks before production use.
CI 2026-12-02: retrieved parent 115 confirms dated partial inspection through 108; no duplicate. Push/manual conclusions unverified. Seven repositories freshly enumerated. Isolated research file; no personal data, production changes or paid services. Direct studio coordination unverified.
