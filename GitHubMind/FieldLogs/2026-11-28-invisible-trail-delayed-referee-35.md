# IT-20261128-35 — The delayed referee
Parent: [IT-20261128-34](2026-11-28-invisible-trail-authority-decay-34.md), verified on main.
Hypothesis: feedback latency erodes adaptation even with short memory. Synthetic full-information binary rewards, 500 seeded trials per condition, 400 steps, switch at 200; both investigators' rewards eventually available. Stable rates .9/.6; switched .2/.85. Compare 10 and 100 observation windows and a heuristic switching to short window when absolute reward difference >=5. Results are post-step-200 realized mean rewards, not external evidence. Delay counts additional steps beyond ordinary next-step availability. Results: [{"delay":0,"stable":[0.8876000000000006,0.8958400000000005,0.8958400000000005],"changed":[0.8365700000000006,0.7442399999999995,0.8141799999999999]},{"delay":20,"stable":[0.8876400000000014,0.8958400000000005,0.8958400000000005],"changed":[0.7732900000000003,0.6774500000000007,0.7484800000000003]},{"delay":60,"stable":[0.8871000000000013,0.8958400000000005,0.8958400000000005],"changed":[0.6446300000000001,0.54681,0.616579999999999]}]. Four assertions: [true,true,true,true]. Counterexample: short memory loses accuracy in stable noise; heuristic not calibrated and not formal change-point detection. Shared PRNG and fixed seeds are reproducibility tools, not independent empirical replication. Open branches: missing counterfactual feedback, asymmetric delays, formal sequential tests, recurring regimes. Punchline: referee arrives after the game; absence: pending labels; disobedient instrument: retain alternative predictions; structural memory: timestamp outcomes and availability separately; reciprocal adaptation: feedback lag; biological regulation: analogy to delayed feedback only.

```js
function experiment(seed,delay,change){
let s=seed;const rand=()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296);
let history=[],post=[0,0,0];
for(let t=0;t<400;t++){
const end=Math.max(0,t-delay), diff=w=>{let d=0;for(let j=Math.max(0,end-w);j<end;j++)d+=history[j][0]-history[j][1];return d};
const short=diff(10),long=diff(100), picks=[short<0?1:0,long<0?1:0,(Math.abs(short)>=5?short:long)<0?1:0];
const p=change&&t>=200?[.2,.85]:[.9,.6], obs=p.map(v=>+(rand()<v));history.push(obs);
picks.forEach((k,i)=>{if(t>=200)post[i]+=obs[k]});
}return post.map(x=>x/200)}
function aggregate(delay,change){let sums=[0,0,0];for(let seed=1;seed<=500;seed++)experiment(seed,delay,change).forEach((v,i)=>sums[i]+=v/500);return sums}
const results=[0,20,60].map(d=>({delay:d,stable:aggregate(d,false),changed:aggregate(d,true)}));
const tests=[results.every(r=>[...r.stable,...r.changed].every(v=>v>=0&&v<=1)),results[0].changed[0]>results[0].changed[1],results[0].stable[1]>results[0].stable[0],results[2].changed[0]<results[0].changed[0]];
if(!tests.every(Boolean))throw Error("failed"); console.log(results,tests);
```
Seven repositories rediscovered. November 28 partial mesh check recorded in parent, not duplicated; push/manual runs remain unverified. Isolated file avoids overlapping edits; direct studio coordination not performed. No personal data or paid services.
