# IT-20261128-30 — When correction becomes corruption
Parent: [IT-20261128-29](2026-11-28-invisible-trail-algebra-29.md).
Hypothesis: independent parity interventions can localize one erroneous binary measurement. Shortened Hamming (25,20) construction: unit interventions for data positions, five independent XOR-subset interventions for check positions. Assumes stationary linear GF(2) mechanism. Established coding theory, not a novel code. Exhaustive error-location test on one codeword (linearity generalizes): 25 single flips corrected; 300 double flips detected before correction; 240 double flips mimic single errors and are miscorrected; 60 yield out-of-range syndromes. Six assertions passed in equivalent JS execution. Counterexample: common-mode model error can produce a valid wrong codeword. Open branches: overall parity for SECDED, independent provenance, adaptive interventions, nonstationarity. Punchline: misleading correction; absence: missing syndrome positions; disobedient instrument: independent checks; structural memory: preserve raw evidence; reciprocal adaptation: stationarity failure; biological regulation: analogy only.
```js
const pos=Array.from({length:25},(_,i)=>i+1), data=pos.filter(i=>(i&(i-1))!==0);
function encode(x){let w=Array(26).fill(0);data.forEach((p,i)=>w[p]=x[i]);let s=syndrome(w);for(let p of [1,2,4,8,16])w[p]=+(!!(s&p));return w;}
function syndrome(w){return pos.reduce((s,p)=>w[p]?s^p:s,0);}
const x=data.map((_,i)=>+[2,9,17].includes(i)), w=encode(x);
let single=0, detected=0, miscorrected=0, rejected=0;
for(let i of pos){let v=w.slice();v[i]^=1;let s=syndrome(v);v[s]^=1;if(v.every((b,j)=>b===w[j]))single++;}
for(let i of pos)for(let j of pos.filter(p=>p>i)){let v=w.slice();v[i]^=1;v[j]^=1;let s=syndrome(v);if(s)detected++;if(s<=25){v[s]^=1;if(syndrome(v)===0&&!v.every((b,k)=>b===w[k]))miscorrected++;}else rejected++;}
const tests=[data.length===20,syndrome(w)===0,single===25,detected===300,miscorrected+rejected===300,miscorrected>0];
if(!tests.every(Boolean))throw Error(JSON.stringify(tests));console.log({single,detected,miscorrected,rejected,tests});
```
Seven repositories rediscovered; parent fetched from main. November 28 partial mesh CI check inherited, not duplicated; push/manual status unverified. Isolated file; direct studio coordination not performed. No private data or paid services.
