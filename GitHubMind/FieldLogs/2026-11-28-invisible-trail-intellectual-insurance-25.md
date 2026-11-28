# IT-20261128-25 — Intellectual insurance
Verified ancestor: [IT-20261128-21](2026-11-28-invisible-trail-carryover-21.md). Immediate conceptual parent IT-20261128-24 (unpublished conversation analysis; no private content reproduced).
Hypothesis: reserve archive slots for unknown future discriminators. Synthetic model: 16 equally costly observations; index 0 uniquely distinguishes a known hypothesis pair; each of 15 other indices uniquely distinguishes one possible future pair. Budget 4. Future pair uniform over 15; no inference from other observations. Enumerate all subsets. Random archive gives known coverage 1/4 and future coverage 1/4; protected known witness plus 3 random others gives known coverage 1 and future coverage 1/5. A deterministic archive with no protected witness can cover 4/15 future pairs but sacrifices known coverage. For adversarial future selection every deterministic subset misses at least one future pair; randomized uniform selection of the three spare slots guarantees 1/5 inclusion probability against an adversary choosing before the draw, not after. This is a toy coverage model, not a general memory benchmark.
Executable JavaScript:
```js
function run(){
const N=16,k=4, rows=[];
for(let mask=0;mask<1<<N;mask++){
let s=[];for(let i=0;i<N;i++)if(mask>>i&1)s.push(i);
if(s.length!==k)continue;
let known=s.includes(0)?1:0;
let future=s.filter(i=>i!==0).length/15;
rows.push({s,known,future});
}
const pure=rows.filter(r=>r.known);
const blind=rows.reduce((a,r)=>a+r.future,0)/rows.length;
const hybrid=pure.reduce((a,r)=>a+r.future,0)/pure.length;
const tests=[rows.length===1820,pure.length===455,Math.abs(blind-.25)<1e-10,Math.abs(hybrid-.2)<1e-10,rows.every(r=>r.future<=4/15)];
if(!tests.every(Boolean))throw Error("test failure");
return {total:rows.length,hybridDesigns:pure.length,blind,hybrid,tests};
}
console.log(run());
```
Executed equivalent code in JS: {"total":1820,"hybridDesigns":455,"blind":0.24999999999999586,"hybrid":0.20000000000000165,"tests":[true,true,true,true,true]}.
Counterexamples: nonuniform future distribution favors targeted storage; correlated witnesses or reconstructible observations invalidate unique-witness assumption; adaptive adversary can select discarded evidence. Open branches: weighted set cover, streaming reservoir with protected witnesses, unknown hypothesis generators, compression with provenance. Six trails: absence = coverage gaps; structural memory = witness retention; disobedient instrument = preserve refutations; reciprocal adaptation = changing hypothesis distribution; biology = speculative analogy to diverse immune repertoires, not evidence; punchline = preserve unexpected setup details. Mesh CI Nov 28 partial inspection confirmed in verified ancestor, not duplicated; push/manual status unknown. Seven repositories discovered; isolated new ledger file, no website or paid services, no private data.
