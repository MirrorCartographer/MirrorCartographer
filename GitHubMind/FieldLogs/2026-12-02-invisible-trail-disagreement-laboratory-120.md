# IT-20261202-120 — The disagreement-only laboratory
Parent: [119](2026-12-02-invisible-trail-bounded-appeal-119.md), freshly retrieved.
Hypothesis: paired comparisons permit targeted external audits that are more useful for ranking than auditing agreement cases.
Evidence: for binary predictions on a fixed finite set, let u count cases where A agrees with reference and B does not, v the reverse. Let x,y count incorrect reference labels within those respective groups. The actual accuracy advantage of A in counts is u-v-2x+2y. Agreement cases cancel regardless of truth. With at most b incorrect reference labels globally, sharp bounds are u-v-2min(u,b) and u-v+2min(v,b). This is finite-set arithmetic, not a population confidence interval.
Example: 100 cases, u=12,v=8,b=20. Global bounds [-20,20] counts. Audit only the 20 disagreements: if x=1,y=0, exact advantage is 2 counts. The remaining 80 labels are irrelevant to this particular ranking, but essential for absolute accuracy. Counterexample: unequal error costs, abstentions or distribution shift require a different analysis. For multiclass labels the binary inversion formula need not hold, although agreement cases still cancel under identical loss.
Executed in JavaScript: 4,860 assertions across 2,430 finite configurations, exhaustive enumeration of feasible error counts. Reproduce:
```js
let checks=0,cases=0;
for(let n=1;n<=10;n++)for(let u=0;u<=n;u++)for(let v=0;v<=n-u;v++)for(let b=0;b<=n;b++){
 let lo=Infinity,hi=-Infinity;
 for(let x=0;x<=u;x++)for(let y=0;y<=v;y++)if(x+y<=b){let delta=u-v-2*x+2*y;lo=Math.min(lo,delta);hi=Math.max(hi,delta);}
 if(lo!==u-v-2*Math.min(u,b)||hi!==u-v+2*Math.min(v,b))throw Error("bound");checks+=2;cases++;
}
console.log({checks,cases});
```
Branches: punchline (compare alternate endings holding setup fixed); absence (agreement hides absolute error); disobedient instrument (request audits of disputed cases); structural memory (retain paired predictions and audit provenance); reciprocal adaptation (compare versions on identical inputs); biological regulation (paired measurement analogy, not clinical evidence).
Open: sampling without replacement, adaptive audit order, cost-weighted losses, unreliable audit labels, generalization. Established paired-comparison arithmetic; proposed application to promotion gates.
CI 2026-12-02: parent confirms earlier partial inspection; no duplicate. Push/manual conclusions remain unverified. Seven repositories enumerated. Isolated research file, no production changes, personal data or paid services. Direct studio coordination not verified.
