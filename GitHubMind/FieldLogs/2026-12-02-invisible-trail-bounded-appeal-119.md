# IT-20261202-119 — The appeal without an answer key
Durable parent: [117](2026-12-02-invisible-trail-calibration-trap-117.md), retrieved this run. Conceptual parent 118 (uncommitted report).
Hypothesis: a known bound on examiner error can support partial identification even without independent errors.
Evidence: binary candidate and examiner errors E,R with probabilities e,r; observed disagreement d=P(E xor R). Triangle inequalities imply |d-r| <= e <= min(d+r,2-d-r) for exact r. If only r<=b is known, sharp bounds max(0,d-b)<=e<=min(1,d+b). Example d=.1,b=.2 gives e in [0,.3]. Candidate A d=.05 and B d=.50, b=.2: A error <=.25, B >=.30, so A wins despite unknown dependence. With overlapping bounds no guaranteed ranking. Sufficient separation dB-dA>2b. Bounds assume same target distribution and valid reference bound, not finite-sample estimates. Counterexample: an unbounded or distribution-shifted examiner makes ranking unjustified. Established probability inequalities; proposed application to appeals and promotion gates.
Executed 550 assertions on 25 marginal pairs and 125 joint distributions, checking normalization, marginals and disagreement formula. Reproduce:
```js
let checks=0;
function near(a,b){if(Math.abs(a-b)>1e-10)throw Error("mismatch");checks++}
function audit(e,r){let d=0;for(let i=0;i<2;i++)for(let j=0;j<2;j++)if(i!==j)d+=(i?e:1-e)*(j?r:1-r);return d}
for(const e of [0,.1,.2,.4,.5])for(const r of [0,.1,.2,.4,.5]){
const d=audit(e,r);near(d,e+r-2*e*r);
const lo=Math.abs(e-r),hi=Math.min(e+r,2-e-r);
if(d<lo-1e-10||d>hi+1e-10)throw Error("bounds");checks++;
for(const k of [0,.25,.5,.75,1]){const x=Math.max(0,e+r-1)+k*(Math.min(e,r)-Math.max(0,e+r-1));const cells=[1-e-r+x,e-x,r-x,x];near(cells.reduce((a,b)=>a+b,0),1);near(cells[1]+cells[3],e);near(cells[2]+cells[3],r);near(cells[1]+cells[2],e+r-2*x)}
}
console.log(checks);
```
Branches: punchline (audience rating versus artistic intent); absence (partial identification); disobedience (abstain on overlapping bounds); structural memory (record reference bound and provenance); reciprocal adaptation (allow correlated errors); biological regulation (measurement uncertainty analogy only).
Open: finite sample simultaneous intervals, paired comparisons, targeted external audits, asymmetric losses. No consciousness or therapeutic claims.
CI 2026-12-02: retrieved 117 confirms prior dated partial inspection; no duplicate. Push/manual conclusions remain unverified. Seven repositories enumerated; isolated new file, no production changes or personal data, no paid services. Direct studio coordination not verified.