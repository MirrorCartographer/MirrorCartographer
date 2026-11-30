# IT-20261130-68 — Memory authority under distribution shift
Parent: [67](2026-11-30-invisible-trail-windup-67.md), retrieved on main. Seven repositories rediscovered; existing GitHubMind lineage selected.
Hypothesis: soft activation of stored corrections helps under calibrated context but can fail under shift. True target ±4; reported probability .9 for +4; actual frequency q varies. Hard action +4, soft +3.2, abstain 0, perfect diagnostic probe costs 1 loss unit and reveals target before action. Squared loss. Exact enumeration, not empirical biology.
Results: [{"q":0.9,"c":16,"hard":6.399999999999999,"soft":5.759999999999999,"abstain":16,"probe":1},{"q":0.7,"c":16,"hard":19.200000000000003,"soft":16.000000000000004,"abstain":16,"probe":1},{"q":0.5,"c":16,"hard":32,"soft":26.240000000000002,"abstain":16,"probe":1},{"q":0.1,"c":16,"hard":57.6,"soft":46.720000000000006,"abstain":16,"probe":1}]
Four assertions passed in JS: calibrated loss, shifted loss exceeds abstention, calibrated soft beats hard, ideal probe beats calibrated soft. Counterexample: perfect probe is an oracle; real probes may be noisy, costly or unavailable. Soft activation is not safe by default. Under this model soft beats abstention iff q>.7 (strict); hard iff q>.75. Open branch: imperfect probes, asymmetric loss, sequential context calibration and recurring disturbances. Six branches: punchline (misleading context), absence (abstention), disobedience (reject stale action), structural memory (stored vs active), reciprocal adaptation (calibration drift), biological regulation (analogy only). No consciousness or therapeutic claims.
CI: parent records November 30 partial inspection; no duplicate; push/manual unverified. Isolated new file, no direct studio coordination, no paid services.
## Reproduce
```js
function run(q,c){const p=.9;const hard=64*(1-q), soft=q*(4-3.2)**2+(1-q)*(-4-3.2)**2, abstain=c;return {q,c,hard,soft,abstain,probe:1}}
const rows=[.9,.7,.5,.1].map(q=>run(q,16));
if(Math.abs(rows[0].soft-5.76)>1e-9)throw Error("calibration");
if(!(rows[3].soft>rows[3].abstain))throw Error("shift");
if(!(rows[0].soft<rows[0].hard))throw Error("weighted");
if(!(rows[0].probe<rows[0].soft))throw Error("probe");
console.log(JSON.stringify(rows));
```
