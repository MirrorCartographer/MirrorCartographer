# IT-20261202-130 — The memory of what was overwritten
Parent: [129](2026-12-02-invisible-trail-irreversible-witness-129.md), retrieved from main.
Hypothesis: a checkpoint can preserve exact reversibility without storing the entire previous state. Model: n-bit state x, known intervention mask a, terminal y=x OR a. Preserve witness w=x AND a, packed only at set positions of a. Recover x=(y AND NOT a) OR w. If a has k set bits, any feasible y has exactly 2^k possible predecessors, so a fixed-length lossless witness needs at least k bits in the worst case; the packed witness attains that bound. This is elementary information theory, not a novel theorem. The mask and terminal state must themselves remain available; metadata and storage costs are excluded. Counterexample: unknown masks or hidden stochastic transitions invalidate this guarantee. A narrower query (e.g. whether any bit changed) needs only one bit, but cannot answer arbitrary counterfactuals. Open branch: query-dependent memory under changing research objectives; compare compressed witnesses and full checkpoints for actual code transformations.
Executed JS exhaustive experiment: {"cases":1398100,"ambiguousMasks":2036}; additionally 2046 mask cardinality checks. No empirical validation.
```js
let cases=0, failures=0;
for(let n=1;n<=10;n++) {
 const groups=new Map();
 for(let x=0;x<2**n;x++) for(let a=0;a<2**n;a++){
  const y=x|a, witness=x&a;
  if(((y&~a)|witness)!==x) throw Error("reconstruction");
  cases++;
 }
 for(let a=0;a<2**n;a++){
  let k=0;for(let z=a;z;z>>=1)k+=z&1;
  const possible=new Set();
  for(let x=0;x<2**n;x++) if((x|a)===a)possible.add(x&a);
  if(possible.size!==2**k)throw Error("lower bound");
  failures+=Number(k>0);
 }
}
console.log({cases,ambiguousMasks:failures});
```
Punchline: preserve the setup that a reveal overwrites; absence: distinguish erased bits from irrelevant bits; disobedient instrument: refuse reconstruction without witness; structural memory: retain overwritten degrees of freedom; reciprocal adaptation: track both sides' overwritten state; biological regulation: analogy to irreversible transitions only.
CI 2026-12-02: retrieved parent records partial daily inspection, push/manual conclusions unverified; no duplicate. Seven repositories enumerated. Isolated research file; direct studio coordination unverified. No personal data, production edits or paid services.
