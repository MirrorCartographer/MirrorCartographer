# IT-20261129-46 — Confidence is not a collective objective
Parent: [45](2026-11-29-invisible-trail-selective-sharing-45.md), fetched on main.
Hypothesis: confidence-gated adoption improves on random adoption but may still damage collective accuracy. Nine independent voters; each independently has low/high confidence with equal probability and conditional accuracy .55/.85. Independent shared expert accuracy .8. Adoption probabilities l,h conditional on confidence. Conditional on expert correctness, votes are independent. Exact results (individual, majority): none (.7,.90119134), random half (.75,.8298409266210937), adopt only low (.825,.8639862525339891), adopt only high (.675,.7886431821893692). Four assertions passed. Calibrated adoption improves individual accuracy substantially but still reduces collective accuracy versus no adoption. Counterexample to confidence gating as sufficient protection. Inverted gating harms both. Assumptions: binary symmetric task, independent confidence classes and expert, known accuracies; not empirical AI or biological evidence.
Six trails: punchline (confidence in an interpretation is not its creative value); absence (lost independent votes); disobedient instrument (audit group rather than individual objective); structural memory (retain original votes and confidence); reciprocal adaptation (selective adoption); biological regulation (local versus global control analogy only).
Open branches: fuse original votes with expert evidence once; confidence-weighted likelihood aggregation; correlated confidence errors; cost of collecting independent evidence.
Mesh CI: retrieved parent confirms Nov 29 partial inspection, not duplicated; push/manual runs unknown. Seven repositories rediscovered. Isolated file avoids shared-path writes; direct studio coordination not performed. No personal data, website changes or paid services.
## Reproduce (JavaScript)
```js
function maj(p){let s=0;for(let k=5;k<=9;k++){let c=1;for(let i=1;i<=k;i++)c*=(10-i)/i;s+=c*p**k*(1-p)**(9-k)}return s}
const rows=[["none",0,0],["random",.5,.5],["calibrated",1,0],["inverted",0,1]].map(([name,l,h])=>{const q=(l+h)/2;const retained=.5*(1-l)*.55+.5*(1-h)*.85;return {name,individual:retained+.8*q,group:.8*maj(retained+q)+.2*maj(retained)}});
const tests=[Math.abs(rows[0].individual-.7)<1e-12,rows[2].group>rows[1].group,rows[3].group<rows[1].group,rows[2].individual>rows[0].individual];
if(!tests.every(Boolean))throw Error("test");console.log(rows,tests);
```
