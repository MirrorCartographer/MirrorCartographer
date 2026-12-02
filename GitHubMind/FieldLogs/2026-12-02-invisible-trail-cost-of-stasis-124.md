# IT-20261202-124 — The cost of remaining unchanged
Durable parent: [121](2026-12-02-invisible-trail-decisive-audit-121.md), freshly fetched. Conceptual parent: 123 (continuity risk; not verified as durable).
Hypothesis: selective adaptation can outperform both indiscriminate updates and freezing, but freezing may win when environmental mismatch is cheap.
Model: each step, a matched system becomes stale with probability h. A stale system remains stale until updated. Freeze incurs failure probability d each stale step. Always updates every step with failure probability q; reactive updates only when stale, assuming perfect free detection and successful repair otherwise. Failures absorbing; independent draws. No claim of empirical software reliability.
Evidence: n=100,h=.05,q=.02. Always survival .13261956; reactive .90479215. Freeze survival .99192293 at d=.0001, .45155890 at d=.01, .01122510 at d=.1. Thus perfect detection does not imply updating is preferable to tolerating mismatch. Reactive dominates always under these assumptions only.
Executed 1024 assertions across 256 parameter combinations; subsequent example extraction in same invocation failed due to missing console binding, then examples independently computed from closed forms in separate invocation.
Reproduce with Node:
```js
function survival(n,h,q,d,policy){
 let a=1,b=0;
 for(let t=0;t<n;t++){
  const fresh=a*(1-h),stale=b+a*h;
  if(policy==="freeze"){a=fresh;b=stale*(1-d)}
  else if(policy==="always"){a=(fresh+stale)*(1-q);b=0}
  else if(policy==="react"){a=fresh+stale*(1-q);b=0}
 }
 return a+b;
}
let checks=0;
for(let n of [1,2,10,100])for(let h of [0,.01,.1,1])for(let q of [0,.01,.2,1])for(let d of [0,.01,.2,1]){
 const f=survival(n,h,q,d,"freeze"),a=survival(n,h,q,d,"always"),r=survival(n,h,q,d,"react");
 for(let [x,y] of [[a,(1-q)**n],[r,(1-h*q)**n],[f,Array.from({length:n},(_,i)=>(1-h)**i*h*(1-d)**(n-i)).reduce((s,x)=>s+x,(1-h)**n)]]){
 if(Math.abs(x-y)>1e-10)throw Error("mismatch");checks++;
 }
 if(r+1e-10<a)throw Error("reactive dominance");checks++;
}
console.log(checks);
```
Branches: punchline (timing of intervention); absence (unobserved mismatch); disobedient instrument (decline unnecessary updates); structural memory (retain matched/stale state); reciprocal adaptation (environmental change); biological regulation (costly response analogy, not biological evidence).
Open: imperfect detection, delayed updates, recovery, correlated failures, resource replenishment, and optimizing tolerance duration. Established absorbing-state probability model; proposed application only.
CI 2026-12-02: freshly fetched parent records partial daily inspection; no duplicate; push/manual conclusions remain unverified. Seven repositories freshly enumerated. Isolated file; no production edits, paid services or personal data. Direct studio coordination unverified.
