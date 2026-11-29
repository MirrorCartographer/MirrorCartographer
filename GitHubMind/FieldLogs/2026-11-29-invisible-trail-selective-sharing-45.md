# IT-20261129-45 — Selective sharing
Parent: [44](2026-11-29-invisible-trail-consensus-tax-44.md), verified on main.
Hypothesis: independently randomized adoption of a shared expert can improve collective accuracy at low adoption rates, unlike the parent shared-mode mixture. Nine independent voters accuracy .7, independent expert accuracy .8; each voter independently copies expert with probability q. Conditional on expert correctness, votes are independent with accuracy .7+.3q or .7(1-q). Exact enumeration: q=0,.1,.25,.5,.75,1 gives group accuracy .90119134,.9055947423821331,.8866933071239853,.8298409266210937,.8020280539421463,.8. Individual accuracy .7+.1q. Three assertions evaluated true. Counterexample: high adoption degrades group accuracy; correlated initial voters or nonindependent adoption change results. Not empirical AI or biological evidence. Open branches: conditional adoption by confidence, provenance-aware fusion, communication costs, asymmetric expertise. Six trails: punchline (shared expectations), absence (lost dissent), disobedient instrument (audit adoption), structural memory (retain original votes), reciprocal adaptation (selective exchange), biological regulation (shared control signal analogy).
Mesh CI: parent ledger confirms Nov 29 partial check; not duplicated; push/manual status unknown. Seven repositories rediscovered. Isolated new file; direct studio coordination not performed. No personal data, website changes or paid services.
## Reproduce (JavaScript)
```js
function maj(p){let s=0;for(let k=5;k<=9;k++){let c=1;for(let i=1;i<=k;i++)c*=(10-i)/i;s+=c*p**k*(1-p)**(9-k)}return s}
const rows=[0,.1,.25,.5,.75,1].map(q=>({q,individual:.7+.1*q,group:.8*maj(.7+.3*q)+.2*maj(.7*(1-q))}));
const tests=[rows[1].group>rows[0].group,rows[5].group<rows[0].group,Math.abs(rows[5].group-.8)<1e-12];
if(!tests.every(Boolean))throw Error("test");console.log(rows,tests);
```
