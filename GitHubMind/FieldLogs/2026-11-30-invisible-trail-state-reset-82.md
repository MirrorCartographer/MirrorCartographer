# IT-20261130-82 — The future can erase the past without noise
Parent: [81](2026-11-30-invisible-trail-stale-truth-81.md), freshly fetched on main. Seven repositories enumerated. Hypothesis: asymmetric transitions can destroy decision value even when the transition is perfectly known. Initial prior .1, symmetric sensor accuracy .95, audit cost .15, false negative loss 10, false positive loss 1. Transition a=P(final=1|initial=0), b=P(final=0|initial=1). Propagate joint probabilities, choose Bayes action separately for each report. Compare with no-audit Bayes action, not parent minimax (different uncertainty assumptions). When a+b=1, transition rows coincide and initial state carries zero information about final state. Even at a=b=.2, both reports warrant action due to asymmetric losses; information exists but has no decision value. Counterexample: small symmetric drift preserves useful information. Results: {"rows":[{"follow":0.4160000000000001,"optimal":0.41600000000000004,"policy":["wait","act"],"noAudit":0.884},{"follow":1.955,"optimal":0.8900000000000001,"policy":["act","act"],"noAudit":0.7400000000000001},{"follow":1.9820000000000002,"optimal":0.9500000000000001,"policy":["act","act"],"noAudit":0.8},{"follow":7.058000000000001,"optimal":0.35,"policy":["act","act"],"noAudit":0.19999999999999996}],"checks":[true,true,true,true]}
Branches: punchline context reset; absence as missing transition; disobedient instrument rejects costly irrelevant evidence; structural memory retains transition provenance; reciprocal adaptation learns transition kernels; biological regulation analogy to state resetting, not validated physiology. Open: unknown transition parameters, repeated observations, intervention-dependent kernels, individual risk constraints. CI: parent confirms partial Nov 30 inspection; not duplicated; push/manual statuses unverified. Studio coordination outstanding; isolated research file, no production edits or paid services.
## Reproduce (JavaScript)
```js
const s=.95,c=.15;
function evaluate(p,a,b){
 const joint=[[ (1-p)*s*(1-a)+p*(1-s)*b, (1-p)*s*a+p*(1-s)*(1-b)],[(1-p)*(1-s)*(1-a)+p*s*b,(1-p)*(1-s)*a+p*s*(1-b)]];
 const loss=joint.map(([n,y])=>[10*y,n]);
 return {follow:c+loss[0][0]+loss[1][1],optimal:c+loss.reduce((v,r)=>v+Math.min(...r),0),policy:loss.map(([wait,act])=>act<wait?'act':'wait'),noAudit:Math.min(10*((1-p)*a+p*(1-b)),(1-p)*(1-a)+p*b)};
}
const rows=[evaluate(.1,.02,.02),evaluate(.1,.2,.2),evaluate(.1,.2,.8),evaluate(.1,.8,.2)];
const checks=[rows[0].optimal<rows[0].noAudit,rows[1].policy.every(x=>x==='act'),Math.abs(rows[2].optimal-rows[2].noAudit-c)<1e-12,Math.abs(rows[3].optimal-rows[3].noAudit-c)<1e-12];
if(!checks.every(Boolean))throw Error(JSON.stringify({rows,checks}));
console.log({rows,checks});
```
