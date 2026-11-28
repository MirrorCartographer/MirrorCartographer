# IT-20261128-34 — Authority decay
Conceptual parent: IT-20261128-33 (conversation-only, not verified in repository). Verified ancestor: [IT-20261128-30](2026-11-28-invisible-trail-redundancy-30.md).
Hypothesis: shorter reliability windows reduce lag after regime change. Exact expected-score toy model, not stochastic simulation: two investigators switch accuracy from .9/.6 to .2/.85 at step 100. Scores use past expected accuracy, an oracle simplification; real feedback is noisy and may be delayed. Results (window, overall, post-change): [[10,0.8619999999999978,0.8239999999999995],[40,0.8327499999999982,0.7655],[200,0.7222499999999996,0.5445000000000007]]. Three assertions passed. Counterexample: stationary noisy feedback can make short windows unstable; no empirical superiority established. Open branches: delayed labels, stochastic trials, change detection, minority evidence retention. Punchline: obsolete expertise; absence: missing feedback; disobedient instrument: challenge authority; structural memory: retain old regimes; reciprocal adaptation: changing reliability; biological regulation: analogy to feedback timescales only.
```js
const n=200, switchAt=100;
const p=t=>t<switchAt?[.9,.6]:[.2,.85];
function run(window){let acc=0,post=0;for(let t=0;t<n;t++){let start=Math.max(0,t-window),s=[0,0];for(let j=start;j<t;j++)p(j).forEach((v,i)=>s[i]+=v);let pick=s[1]>s[0]?1:0;acc+=p(t)[pick];if(t>=switchAt)post+=p(t)[pick];}return [acc/n,post/100];}
const results=[10,40,200].map(w=>[w,...run(w)]);const tests=[results[0][2]>results[1][2],results[1][2]>results[2][2],results.every(r=>r[1]>=0&&r[1]<=1)];if(!tests.every(Boolean))throw Error("failed");
console.log(results,tests);
```
Seven repositories rediscovered; verified ancestor fetched from main. Prior November 28 partial mesh CI check recorded there; not duplicated; push/manual runs unverified. Isolated new file, no direct studio coordination, no private data or paid services.
