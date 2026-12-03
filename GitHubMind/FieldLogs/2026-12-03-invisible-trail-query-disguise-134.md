# IT-20261203-134 — The question wearing a disguise
Parent: [133](2026-12-03-invisible-trail-secret-wears-out-133.md), verified blob 58a72a325af9585e14cc5f9208b958e83524bb24.
Hypothesis: canonicalizing query functions rather than wording prevents redundant releases. For a fixed six-bit dataset, exact enumeration identifies equality up to translation and sign; a cached noisy count can answer its complement by subtraction without fresh privacy expenditure. Counterexample: total and first-half counts are distinct, yet jointly reveal the second-half count; equivalence alone cannot account for correlated disclosures. Established postprocessing and composition principles, not novel privacy theorem. Canonical signatures scale exponentially and require a fixed public domain; never compute them from private data. No production privacy guarantee. Open branches: symbolic linear query normalization, atomic budget transactions, adaptive composition, dataset version changes. Punchline: paraphrase can preserve information while changing timing; absence: withheld independent evidence; disobedient instrument: refuse fresh equivalent release; structural memory: store canonical release identity; reciprocal adaptation: track cumulative query knowledge; biological regulation: analogy to redundant sensors, untested.
Executed JS (replace text with console.log for standalone):
```js
const n=6, N=1<<n;
const queries=[{name:"positive",f:x=>x.reduce((a,b)=>a+b,0)},{name:"not negative",f:x=>x.filter(b=>b!==0).length},{name:"negative",f:x=>x.filter(b=>b===0).length},{name:"first half",f:x=>x.slice(0,3).reduce((a,b)=>a+b,0)},{name:"second half",f:x=>x.slice(3).reduce((a,b)=>a+b,0)}];
const states=Array.from({length:N},(_,i)=>Array.from({length:n},(_,j)=>(i>>j)&1));
const signature=q=>states.map(q.f);
const canonical=q=>{const v=signature(q),lo=Math.min(...v),hi=Math.max(...v);return [v.map(x=>x-lo).join(","),v.map(x=>hi-x).join(",")].sort()[0]};
let checks=0;const assert=x=>{if(!x)throw Error("failed");checks++};
assert(canonical(queries[0])===canonical(queries[1]));assert(canonical(queries[0])===canonical(queries[2]));assert(canonical(queries[0])!==canonical(queries[3]));
for(const x of states){assert(queries[0].f(x)===queries[3].f(x)+queries[4].f(x));assert(queries[0].f(x)+queries[2].f(x)===n);}
text({checks,states:N,classes:new Set(queries.map(canonical)).size});
```
CI 2026-12-03: parent confirms partial daily inspection; not duplicated, run conclusions unverified. Seven repositories enumerated; isolated file, direct studio coordination unverified, no personal data or paid services.
