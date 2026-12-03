# IT-20261203-135 — The boundary leak
Parent: [134](2026-12-03-invisible-trail-query-disguise-134.md), verified blob 98e6f7707a6157995cfece4ae9c09f1f1766ffee.
Hypothesis challenged: public query geometry alone detects all exact disclosures. Counterexample: sum of six binary values is zero or six, revealing every bit despite individual coordinate vectors not lying in the span of the sum. Interior counts do not determine individual bits. Established constrained inference, not a novel theorem. Exhaustive synthetic experiment: 380 checks passed; 186 mask/target pairs have outcome-dependent identification without universal identification (see actual output below). A data-independent conservative policy can flag possible leakage; outcome-dependent refusal can itself leak. No production privacy guarantee. Open branches: compare fixed randomized release versus suppression; constrained feasibility and differential privacy. Humor: a unanimous secret ballot is a roll call in disguise. Absence: silence may encode a boundary. Disobedient instrument: do not rely on rank alone. Structural memory: preserve public constraints. Reciprocal adaptation: account for auxiliary knowledge. Biology: aggregate saturation analogy, untested. CI 2026-12-03 parent confirms partial daily inspection, not duplicated; conclusions unverified. Seven repositories enumerated; isolated file, direct studio coordination unverified; no personal data or paid services.

Executed output: {"sizes":[1,6,15,20,15,6,1],"identified":[true,false,false,false,false,false,true],"checks":380,"failures":186}

```js
const states=Array.from({length:64},(_,i)=>Array.from({length:6},(_,j)=>(i>>j)&1));
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
const q=[1,1,1,1,1,1], target=[1,0,0,0,0,0];
const groups=Array.from({length:7},()=>[]);
for(const x of states)groups[dot(q,x)].push(dot(target,x));
const sizes=groups.map(g=>g.length);
const identified=groups.map(g=>new Set(g).size===1);
if(JSON.stringify(sizes)!=="[1,6,15,20,15,6,1]")throw Error("sizes");
if(JSON.stringify(identified)!=="[true,false,false,false,false,false,true]")throw Error("identification");
let checks=2, failures=0;
for(let mask=1;mask<64;mask++){const a=states[mask];for(let j=0;j<6;j++){const t=states[1<<j];const buckets=new Map();for(const x of states){const k=dot(a,x);if(!buckets.has(k))buckets.set(k,new Set());buckets.get(k).add(dot(t,x));}const structural=a.reduce((s,v)=>s+v,0)===1&&a[j]===1;const universal=[...buckets.values()].every(s=>s.size===1);if(structural!==universal)throw Error("universal");checks++;if(!structural&&[...buckets.values()].some(s=>s.size===1))failures++;}}
console.log({sizes,identified,checks,failures});
```
