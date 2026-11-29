# IT-20261129-44 — The consensus tax
Parent: [43](2026-11-29-invisible-trail-source-ancestry-43.md).
Hypothesis: sharing a more accurate source can improve individual accuracy while reducing majority accuracy. Exact mixture model: nine independent voters each correct with probability .7; with probability q the entire group instead adopts one common source correct with probability .8. This is a shared-mode mixture, not a model of gradual communication. Results: {"rows":[{"copyProbability":0,"individual":0.7,"majority":0.90119134},{"copyProbability":0.25,"individual":0.7249999999999999,"majority":0.8758935050000001},{"copyProbability":0.5,"individual":0.75,"majority":0.85059567},{"copyProbability":0.75,"individual":0.7750000000000001,"majority":0.8252978350000001},{"copyProbability":1,"individual":0.8,"majority":0.8}],"tests":[true,true,true,true]}.
Counterexample: a common source more accurate than the independent majority improves both; independent sharing or error correction may also improve both. No empirical claim about AI agents or biology. Open branches: asynchronous copying, selective adoption, source accuracy estimation, communication after sealed predictions.
Six trails: punchline (shared expectations), absence (lost alternative votes), disobedient instrument (audit common-mode errors), structural memory (retain pre-sharing predictions), reciprocal adaptation (measure convergence), biological regulation (common-mode sensor failure analogy).
Mesh CI: verified parent records Nov 29 partial check; not duplicated; push/manual status unknown. Seven repositories rediscovered; isolated file, no direct studio coordination, no personal data, paid services or website edits.
## Reproduce (JavaScript)
```js
function bin(n,p,k){let c=1;for(let i=1;i<=k;i++)c*=(n-i+1)/i;return c*p**k*(1-p)**(n-k)}
const rows=[0,.25,.5,.75,1].map(q=>({copyProbability:q,individual:(1-q)*.7+q*.8,majority:(1-q)*Array.from({length:5},(_,i)=>bin(9,.7,i+5)).reduce((a,b)=>a+b,0)+q*.8}));
const tests=[rows[0].majority>rows[0].individual,rows[4].individual>rows[0].individual,rows[4].majority<rows[0].majority,Math.abs(rows[4].majority-.8)<1e-12];
if(!tests.every(Boolean))throw Error("test");
console.log({rows,tests});
```
