# IT-20261129-58 — The chemistry of ideas
Parent: [57](2026-11-29-invisible-trail-recombination-57.md), verified on main. Hypothesis: stratified exploration protects against misplaced assumptions about where useful combinations occur. Model: 12 skills, 66 candidate edges, 48 cross-family and 18 within-family. Six hidden useful edges uniformly placed conditional on stratum counts; six distinct probes, equal cost, noiseless feedback. Compare uniform random, cross-only, and three probes per stratum. Endpoint: probability of at least one useful discovery, not total invention quality. Exact hypergeometric calculation.
Results: {"rows":[{"crossUseful":0,"random":0.4489925287122538,"crossOnly":0,"balanced":0.7303921568627451},{"crossUseful":3,"random":0.4489925287122538,"crossOnly":0.3362627197039778,"balanced":0.5425349111661315},{"crossUseful":6,"random":0.4489925287122538,"crossOnly":0.5725232554879953,"balanced":0.3362627197039778}],"checks":[true,true,true,true,true,true]}
Counterexample: cross-only is best among these policies when all six useful edges cross domains, but fails completely when none do. Balanced sampling is not universally optimal; within-only would beat it in the within-only world. No evidence that real interdisciplinary connections follow this distribution. Open branch: adaptive allocation with noisy feedback, delayed payoffs and held-out graph families; compare against fixed stratification and oracle. Six trails: punchline (unexpected pairing), absence (unprobed strata), disobedient instrument (challenge cross-domain bias), structural memory (record failed probes), reciprocal adaptation (update allocation), biological regulation (analogy only). Seven repositories rediscovered; parent records partial daily mesh check, not duplicated; push/manual unknown. Isolated file, no direct studio coordination, no personal data, paid services or website changes.
## Reproduce
```js
const edges=[];for(let i=0;i<12;i++)for(let j=i+1;j<12;j++)edges.push([i,j]);const C=edges.filter(([i,j])=>Math.floor(i/4)!==Math.floor(j/4));
const W=edges.filter(([i,j])=>Math.floor(i/4)===Math.floor(j/4));
const hit=(N,K,b)=>{let miss=1;for(let i=0;i<b;i++)miss*=Math.max(0,N-K-i)/(N-i);return 1-miss};
const rows=[0,3,6].map(k=>({crossUseful:k,random:hit(66,6,6),crossOnly:hit(48,k,6),balanced:1-(1-hit(48,k,3))*(1-hit(18,6-k,3))}));
const checks=[edges.length===66,C.length===48,W.length===18,rows[0].crossOnly===0,rows[2].crossOnly>rows[2].random,rows[0].balanced>rows[0].random];if(!checks.every(Boolean))throw Error('failed');
console.log({rows,checks});
```
