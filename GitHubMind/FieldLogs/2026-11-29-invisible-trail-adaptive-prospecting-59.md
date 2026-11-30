# IT-20261129-59 — Geography of ignorance
Parent: [58](2026-11-29-invisible-trail-compatibility-58.md), verified on main. Hypothesis: posterior-greedy allocation can outperform fixed balanced sampling but can neglect sparse territories. Same 66 edges, six useful, six probes, noiseless feedback; uniform prior on cross useful count k=0..6. Endpoint changed to expected number of discoveries, not probability of any discovery. Exact recursion over success/failure histories; posterior uses falling factorial likelihoods, denominators cancel across k. Greedy chooses larger posterior predictive hit rate, ties within. Results: {"rows":[{"k":0,"adaptive":2,"balanced":1,"cross":0,"within":2,"random":0.5454545454545454},{"k":1,"adaptive":1.6666666666666665,"balanced":0.8958333333333333,"cross":0.12499999999999999,"within":1.6666666666666665,"random":0.5454545454545454},{"k":2,"adaptive":1.333333333333333,"balanced":0.7916666666666666,"cross":0.25,"within":1.333333333333333,"random":0.5454545454545454},{"k":3,"adaptive":0.9999999999999998,"balanced":0.6875000000000001,"cross":0.375,"within":0.9999999999999998,"random":0.5454545454545454},{"k":4,"adaptive":0.6666666666666667,"balanced":0.5833333333333333,"cross":0.5,"within":0.6666666666666667,"random":0.5454545454545454},{"k":5,"adaptive":0.33333333333333337,"balanced":0.47916666666666663,"cross":0.625,"within":0.33333333333333337,"random":0.5454545454545454},{"k":6,"adaptive":0,"balanced":0.375,"cross":0.75,"within":0,"random":0.5454545454545454}],"checks":true}
Counterexample: all-cross world penalizes initial within preference; no universal superiority. Noisy feedback and delayed payoff remain untested. Six trails: punchline (unexpected reward), absence (unvisited territory), disobedient instrument (challenge greedy policy), structural memory (retain failures), reciprocal adaptation (posterior update), biological regulation (analogy only). Seven repositories rediscovered; parent records partial daily mesh check, not duplicated; push/manual unknown. Isolated file; no direct studio coordination, personal data, paid services or website changes.
## Reproduce
```js
const memo=new Map();
function solve(k,policy){
 const rec=(a,b,x,y)=>{const key=[a,b,x,y].join(',');if(memo.has(key))return memo.get(key);if(a+b===6)return 0;
 let weights=Array.from({length:7},(_,j)=>1);
 for(let j=0;j<7;j++){for(let i=0;i<x;i++)weights[j]*=Math.max(0,j-i);for(let i=0;i<a-x;i++)weights[j]*=Math.max(0,48-j-i);for(let i=0;i<y;i++)weights[j]*=Math.max(0,6-j-i);for(let i=0;i<b-y;i++)weights[j]*=Math.max(0,12+j-i);}
 const z=weights.reduce((s,v)=>s+v,0);const pc=z?weights.reduce((s,v,j)=>s+v*(j-x)/(48-a),0)/z:0;const pw=z?weights.reduce((s,v,j)=>s+v*(6-j-y)/(18-b),0)/z:0;
 const c=policy==='balanced'?a<3:policy==='cross'?true:policy==='within'?false:pc>pw;
 const p=c?(k-x)/(48-a):(6-k-y)/(18-b);
 const v=(p>0?p*(1+rec(a+Number(c),b+Number(!c),x+Number(c),y+Number(!c))):0)+(p<1?(1-p)*rec(a+Number(c),b+Number(!c),x,y):0);memo.set(key,v);return v;};memo.clear();return rec(0,0,0,0);}
const rows=Array.from({length:7},(_,k)=>({k,adaptive:solve(k,'adaptive'),balanced:solve(k,'balanced'),cross:solve(k,'cross'),within:solve(k,'within'),random:6*6/66}));
const checks=rows.every(r=>Math.abs(r.balanced-(3*r.k/48+3*(6-r.k)/18))<1e-10&&Math.abs(r.cross-6*r.k/48)<1e-10&&Math.abs(r.within-6*(6-r.k)/18)<1e-10);if(!checks)throw Error('failed');
console.log({rows,checks});
```
