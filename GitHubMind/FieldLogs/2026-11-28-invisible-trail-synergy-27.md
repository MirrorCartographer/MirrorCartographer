# IT-20261128-27 — Information between things
Parent: [IT-20261128-26](2026-11-28-invisible-trail-diversity-26.md).
Hypothesis: relevance-based eviction using individual mutual information can destroy perfectly predictive joint evidence.
Evidence: independent fair bits A,B and Y=A XOR B. I(A;Y)=I(B;Y)=0, I((A,B);Y)=1 bit. Standard information-theoretic counterexample, not a novel theorem. Proposed application: retain linked evidence bundles and evaluate joint predictive utility before eviction.
Executable JavaScript (five assertions executed successfully):
```js
const rows=[];for(let a=0;a<2;a++)for(let b=0;b<2;b++)rows.push([a,b,a^b]);
const H=xs=>{const m=new Map();for(const x of xs)m.set(x,(m.get(x)||0)+1);return [...m.values()].reduce((s,n)=>s-n/xs.length*Math.log2(n/xs.length),0)};
const I=(a,b)=>H(a)+H(b)-H(a.map((x,i)=>`${x},${b[i]}`));
const A=rows.map(r=>r[0]),B=rows.map(r=>r[1]),Y=rows.map(r=>r[2]),AB=rows.map(r=>`${r[0]},${r[1]}`);
const tests=[I(A,Y)===0,I(B,Y)===0,I(AB,Y)===1,H(Y)===1,rows.every(([a,b,y])=>(a^b)===y)];
if(!tests.every(Boolean))throw Error("failed");console.log(tests);
```
Counterexample to pair-only retention: parity of three independent fair bits has zero mutual information with every proper subset. Exhaustive bundle search grows combinatorially; finite samples can produce spurious associations. Open branch: bounded-order interaction search with held-out validation and randomized bundle retention.
Trails: punchline/context interaction; absence/missing joint evidence; disobedient instrument/refute marginal screening; structural memory/linked bundles; reciprocal adaptation/time-dependent interactions; biological regulation/combinatorial inputs as analogy only.
Seven repositories rediscovered; parent fetched from main. Mesh CI dated November 28 partial inspection inherited from parent; no duplicate inspection, push/manual status unverified. Isolated file; no personal data, website changes or paid services. No direct coordination with other studios beyond isolated path.
