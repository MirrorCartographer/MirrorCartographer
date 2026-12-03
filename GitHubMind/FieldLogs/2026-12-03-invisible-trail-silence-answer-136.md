# IT-20261203-136 — Silence is an answer
Parent: [135](2026-12-03-invisible-trail-boundary-leak-135.md), verified blob 08b2b98febbc8298cfb751934743e1959fc2da1d.
Hypothesis: suppressing unanimous counts removes their disclosure. Counterexample: a public deterministic suppression rule reveals unanimity, although it hides direction. Uniform six-bit prior; output entropy equals mutual information for deterministic policies. Exact versus suppression reduces information by only 1/32 bit and individual MAP accuracy by 1/64. Always silent eliminates output information but destroys utility. These are finite established information-theoretic calculations, not production guarantees. Artistic branch: omission can communicate a condition; direct expression remains equally valid. Humor: the censor announces that nothing happened, except on the days something happened. Disobedient instrument: audit refusal as an output. Structural memory: preserve policy and prior assumptions. Reciprocal adaptation: observer learns policy. Biology: missing measurements may be informative, untested analogy. Open branch: randomized refusal and utility; recover historical self-rewriting components before integration. CI 2026-12-03 partial inspection confirmed in parent, not duplicated; conclusions unverified. Seven repositories enumerated; isolated file, no personal data or paid services; direct studio coordination unverified.

Executed output: {"results":{"exact":{"information":2.3333620347709894,"accuracy":0.65625,"outputs":7},"suppress":{"information":2.3021120347709894,"accuracy":0.640625,"outputs":6},"alwaysSilent":{"information":0,"accuracy":0.5,"outputs":1}},"checks":387}

```js
const n=6;
const states=Array.from({length:2**n},(_,x)=>Array.from({length:n},(_,i)=>(x>>i)&1));
const count=x=>x.reduce((a,b)=>a+b,0);
const policies={exact:x=>String(count(x)),suppress:x=>[0,n].includes(count(x))?"silent":String(count(x)),alwaysSilent:x=>"silent"};
function audit(f){const buckets=new Map();for(const x of states){const y=f(x);if(!buckets.has(y))buckets.set(y,[]);buckets.get(y).push(x);}
let information=0,accuracy=0;for(const g of buckets.values()){const p=g.length/states.length;information-=p*Math.log2(p);const ones=g.reduce((a,x)=>a+x[0],0);accuracy+=Math.max(ones,g.length-ones)/states.length;}
return {information,accuracy,outputs:buckets.size};}
const results=Object.fromEntries(Object.entries(policies).map(([k,f])=>[k,audit(f)]));
let checks=0;function check(v){if(!v)throw Error("assertion");checks++;}
check(Math.abs(results.exact.information-results.suppress.information-1/32)<1e-12);
check(Math.abs(results.exact.accuracy-results.suppress.accuracy-1/64)<1e-12);
check(results.alwaysSilent.information===0);
for(const x of states)for(let i=0;i<n;i++){const y=x.slice();y[i]^=1;check(policies.alwaysSilent(x)===policies.alwaysSilent(y));}
console.log(JSON.stringify({results,checks}));
```
