# IT-20261128-36 — The road not sampled
Parent: [IT-20261128-35](2026-11-28-invisible-trail-delayed-referee-35.md), verified on main.
Hypothesis: chosen-only feedback can trap greedy selection; random exploration trades stable reward for evidence after change. Two Bernoulli arms, 400 steps, change at 200, last 20 observed rewards per arm (not calendar steps), unobserved prior .5, ties favor A. 2000 seeded trials per condition. Results columns: post-change-period reward, fraction selecting B, fraction never selecting B in second half. {"results":[{"e":0,"stable":[0.8820174999999986,0.06158250000000005,0.9379999999999521],"changed":[0.700267500000001,0.7687449999999995,0.045500000000000033]},{"e":0.05,"stable":[0.8915174999999989,0.028662500000000004,0.007500000000000003],"changed":[0.7924600000000016,0.9117449999999983,0]},{"e":0.2,"stable":[0.8692399999999977,0.10218249999999993,0],"changed":[0.7554574999999992,0.8547024999999993,0]},{"e":0.5,"stable":[0.8248950000000024,0.25228999999999957,0],"changed":[0.6701675000000005,0.7215624999999973,0]}],"tests":[true,true,true,true]}
Counterexamples: exploration costs reward in stable regimes; stale arm scores can persist; fixed epsilon is not optimal; seed dependence and synthetic assumptions limit generalization. No external empirical claims. Punchline: a restaurant critic who only visits one restaurant; absence: unobserved counterfactuals; disobedient instrument: randomized audit; structural memory: record action and propensity; reciprocal adaptation: policy shapes evidence; biological regulation: analogy to costly sensing, not validation. Open branches: uncertainty-aware exploration, delayed feedback, nonstationary propensity weighting, safety constraints. Established bandit problem; application to research memory is proposed.
```js
function trial(seed,eps,change){
let s=seed;const rand=()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296);
let h=[[],[]],reward=0,visits=0,never=true;
for(let t=0;t<400;t++){
let scores=h.map(a=>a.length?a.reduce((x,y)=>x+y,0)/a.length:.5);
let k=rand()<eps?+(rand()<.5):+(scores[1]>scores[0]);
let p=change&&t>=200?[.2,.85]:[.9,.6];
let y=+(rand()<p[k]);h[k].push(y);if(h[k].length>20)h[k].shift();
if(t>=200){reward+=y;visits+=k;if(k===1)never=false;}
}return [reward/200,visits/200,+never]}
function aggregate(e,c){let a=[0,0,0];for(let i=1;i<=2000;i++)trial(i,e,c).forEach((v,j)=>a[j]+=v/2000);return a}
const results=[0,.05,.2,.5].map(e=>({e,stable:aggregate(e,false),changed:aggregate(e,true)}));
const tests=[results.every(r=>[...r.stable,...r.changed].every(v=>v>=0&&v<=1.000001)),results[0].changed[2]>0,results[2].changed[0]>results[0].changed[0],results[3].stable[0]<results[0].stable[0]];
if(!tests.every(Boolean))throw Error("test failed");
console.log(results,tests);
```
Seven repositories rediscovered; isolated new file in existing research ledger, no website changes or paid services. Prior dated partial mesh check confirmed in parent; not duplicated, push/manual runs remain unverified. Direct studio coordination not performed.
