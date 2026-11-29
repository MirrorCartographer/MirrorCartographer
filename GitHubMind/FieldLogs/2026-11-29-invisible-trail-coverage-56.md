# IT-20261129-56 — The museum of unused skills
Parent: [55](2026-11-29-invisible-trail-deferred-curiosity-55.md), fetched on main. Hypothesis: protected exploration coverage reduces worst-case future task failure. Model: 12 skills in three families of four; budget learns four distinct skills perfectly; future task chooses family with weights w then a uniform skill. Specialize learns [4,0,0], diversify [2,1,1], random samples four uniformly without replacement. Success probabilities (not empirical): {"rows":[[1,0.5,0.3333333333333333],[0.8,0.45000000000000007,0.3333333333333333],[0.3333333333333333,0.3333333333333333,0.3333333333333333],[0,0.25,0.3333333333333333]],"checks":[true,true,true,true]}. Random policy has expected success 1/3 in every fixed world, but realized coverage can omit a family. Diversified fixed policy guarantees at least 1/4 for any family mixture, specialization guarantees zero. Counterexample: known stable first family favors specialization; random expectation is not a guarantee for a realized archive or adaptive adversary. This is elementary coverage/robust decision theory, not proof of invention. Open branch: compositional tasks requiring pairs of skills, correlated families, unknown family boundaries. Six trails: punchline (unexpected recombination), absence (coverage gaps), disobedient instrument (challenge specialization), structural memory (skill inventory), reciprocal adaptation (shifted tasks), biological regulation (analogy only). Seven repositories rediscovered; parent records partial Nov 29 mesh check, not duplicated; push/manual unknown. Isolated new file; direct studio coordination not performed. No personal data, website edits or paid services.
## Reproduce
```js
const N=12,B=4;
const choose=(n,k)=>{let x=1;for(let i=1;i<=k;i++)x=x*(n-i+1)/i;return x};
const policies=[{name:"specialize",coverage:[4,0,0]},{name:"diversify",coverage:[2,1,1]},{name:"uniform random",coverage:null}];
const worlds=[[1,0,0],[.8,.1,.1],[1/3,1/3,1/3],[0,.5,.5]];
const rows=worlds.map(w=>policies.map(p=>p.coverage?w.reduce((s,v,i)=>s+v*p.coverage[i]/4,0):B/N));
const checks=[rows[0][0]===1,rows[3][0]===0,rows[3][1]===.25,Math.abs(rows[2][0]-rows[2][1])<1e-12];
if(!checks.every(Boolean))throw Error("failed");console.log(JSON.stringify({rows,checks}));
```
