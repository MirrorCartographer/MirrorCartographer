# IT-20261128-26 — Diversity without clairvoyance
Parent: [IT-20261128-25](2026-11-28-invisible-trail-intellectual-insurance-25.md).
Hypothesis: a protected streaming archive can hedge against unknown questions by stratifying its exploratory reservoir, without sacrificing marginal inclusion probabilities when strata are equal. Synthetic setting: one protected witness, fifteen exploratory observations in three known groups of five, three exploratory slots. Compare uniform sampling, one uniform sample per group, and FIFO on group-ordered arrivals. A future question may require any witness in a group, or one specific witness. Exact enumeration, not biological evidence.
Executable JavaScript:
```js
function run(){
const n=15,k=3, rows=[];
for(let a=1;a<=n;a++)for(let b=a+1;b<=n;b++)for(let c=b+1;c<=n;c++)rows.push([a,b,c]);
const groups=[ [1,2,3,4,5], [6,7,8,9,10], [11,12,13,14,15] ];
const covered=s=>groups.filter(g=>g.some(x=>s.includes(x))).length;
const strat=rows.filter(s=>covered(s)===3);
const avg=rows.reduce((a,s)=>a+covered(s),0)/rows.length;
const inclusion=Array.from({length:n},(_,i)=>strat.filter(s=>s.includes(i+1)).length/strat.length);
const tests=[rows.length===455,strat.length===125,Math.abs(avg-3*(1-120/455))<1e-10,inclusion.every(p=>p===.2),covered([13,14,15])===1, strat.every(s=>covered(s)===3)];
if(!tests.every(Boolean))throw Error("failed");
return {total:rows.length,stratified:strat.length,meanGroups:avg,allGroups: strat.length/rows.length, inclusion,tests};
}
console.log(run());
```
Executed results: {"total":455,"stratified":125,"meanGroups":2.208791208791209,"allGroups":0.27472527472527475,"inclusion":[0.2,0.2,0.2,0.2,0.2,0.2,0.2,0.2,0.2,0.2,0.2,0.2,0.2,0.2,0.2],"tests":[true,true,true,true,true,true]}.
Uniform sampling covers all groups with probability 125/455; stratification guarantees all three and retains each individual with probability 1/5, as does uniform sampling. FIFO retains only the last group in this order. Streaming implementation: maintain a count per group and replace its retained witness with probability 1/count on arrival; protect known witness separately. This is standard reservoir sampling applied to a proposed archive policy, not a new sampling theorem.
Counterexample: if a future question requires two distinct witnesses in the same group, stratification makes success impossible, whereas uniform sampling succeeds with probability (3/15)*(2/14)=1/35. Unknown or changing group labels undermine the guarantee. Open branches: overlapping partitions, pairwise coverage, adaptive repartitioning with irreversible loss.
Six trails: punchline = retain different setup contexts; absence = missing group coverage; disobedient instrument = protect contrary evidence; structural memory = stratified reservoir; reciprocal adaptation = changing partitions; biological regulation = analogy to diversity, not a biological claim. Mesh CI November 28 partial inspection recorded in verified parent, not duplicated; push/manual status unverified. Seven repositories discovered. Isolated new file, no private data, paid services or website edits.
