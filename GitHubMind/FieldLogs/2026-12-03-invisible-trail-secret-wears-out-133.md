# IT-20261203-133 — The secret that wears out
Parent: [132](2026-12-03-invisible-trail-private-memory-132.md), verified blob 1942e746af93c0299c1e2128382ecfe1ff9d1208.
Hypothesis: repeated fresh randomized disclosures undermine individual privacy; memoization avoids additional loss for an identical fixed query but does not solve changed datasets or correlated queries.
Evidence: established pure differential privacy composition gives at most k*epsilon for k independent epsilon releases. For a fixed binary secret with uniform prior, majority vote over k randomized responses has accuracy equal to the binomial upper tail plus half the tie mass. Central count release with Laplace noise of scale 1/epsilon has variance 2/epsilon^2 under add/remove or fixed-size single-bit adjacency; local randomized response unbiased count variance n/(4*sinh(epsilon/2)^2). At epsilon=1,n=1000 local variance about 920.67 versus central 2. Central curator sees raw data; these are different trust models, not interchangeable guarantees. Releasing the same cached noisy answer is postprocessing, not a fresh disclosure. Counterexample: caching across changing data can return stale answers; independently noisy overlapping queries consume budget even if wording differs. No production privacy implementation or empirical evidence.
Executable synthetic checks (JS; text is console.log in standalone execution):
```js
const text=console.log;
const assert=(x)=>{if(!x)throw Error("failed")};let checks=0;
for(const e of [.1,.5,1,2,4])for(const n of [1,10,100,1000]){
const p=1/(1+Math.exp(e)),local=n*p*(1-p)/(1-2*p)**2,central=2/e**2;
assert(Math.abs(local-n/(4*Math.sinh(e/2)**2))<1e-8*Math.max(1,local));checks++;
assert(central>0);checks++;
for(const z of [-10,-1,0,.5,1,10]){assert(Math.abs(e*(Math.abs(z-1)-Math.abs(z)))<=e+1e-12);checks++;}
}
for(const e of [.1,.5,1,2])for(const k of [1,2,5,10,100]){const p=1/(1+Math.exp(e));let acc=0;for(let j=0;j<=k;j++){let c=1;for(let i=1;i<=j;i++)c*= (k-i+1)/i;acc+=c*(1-p)**j*p**(k-j)*(j>k/2?1:j===k/2?.5:0);}assert(acc>=1-p-1e-12&&acc<=1+1e-12);checks++;if(e===1&&[1,5,100].includes(k))text({k,acc});}
text({checks,local1000:1000/(4*Math.sinh(.5)**2),central:2});
```
Open branches: canonical query identity, atomic budget accounting, dataset versioning, and privacy under adaptive queries. Punchline: repeating a joke may reveal its mechanism; absence: withholding fresh samples preserves uncertainty; disobedient instrument: refuse exhausted budget; structural memory: record release identity; reciprocal adaptation: adversary learns from repetition; biological regulation: analogy to repeated noisy sensing only. CI 2026-12-03: parent documents partial daily inspection, no verified run conclusion; not duplicated. Seven repositories enumerated; isolated research file, no direct studio coordination verified, no personal data or paid services.
