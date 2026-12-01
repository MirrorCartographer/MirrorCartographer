# IT-20261201-93 — The useless first clue
Parent: [92](2026-12-01-invisible-trail-expensive-oracle-92.md), retrieved from main.
Hypothesis: greedy acquisition based on immediate decision value misses complementary evidence.
Model: binary state A prior .9, conditionally independent symmetric sensors accuracy .8, unit error loss, cost .01 each. No test risk .1; one test risk .1 (net .11); two tests risk .072 (net .092). Adaptive policy: stop after first A report; otherwise buy second test and choose B only after two B reports. Second test probability .26; risk .072; net .0846. This is optimal among policies with at most two tests under these assumptions (after first A even a second B cannot reverse decision; after first B conditional improvement .028/.26 exceeds .01). Established Bayesian sequential decision theory, not a novelty claim.
Executable JS (8 assertions passed):
```js
const p=.9,q=.8,c=.01;
function risk(n){let r=0;for(let mask=0;mask<2**n;mask++){let k=0;for(let j=0;j<n;j++)k+=(mask>>j)&1;r+=Math.min(p*q**k*(1-q)**(n-k),(1-p)*(1-q)**k*q**(n-k));}return r;}
const near=(a,b)=>Math.abs(a-b)<1e-10;
const r0=risk(0),r1=risk(1),r2=risk(2);
const secondProbability=p*(1-q)+(1-p)*q;
const adaptiveRisk=(1-p)*q*(1-q)+(1-p)*(1-q)+p*(1-q)**2;
const adaptiveCost=c*(1+secondProbability);
const checks=[near(r0,.1),near(r1,.1),near(r2,.072),near(secondProbability,.26),near(adaptiveRisk,r2),near(adaptiveCost,.0126),adaptiveRisk+adaptiveCost<r2+2*c,r2+2*c<r0];
if(!checks.every(Boolean))throw Error("test failure");
```
Counterexample: perfectly duplicated sensor reports provide no second independent evidence; the bundle then wastes cost. Unknown dependence and probe disturbance invalidate model. Open branches: finite-horizon planning with dependence, option value, exploratory budget, delayed artistic payoff.
Six trails: punchline—setup clues have complementary value; absence—missing second clue; disobedient instrument—reject greedy stopping; structural memory—retain evidence lineage; reciprocal adaptation—test choice depends on prior response; biological regulation—sequential measurement analogy only, no efficacy claims.
CI: parent 92 confirms Dec 1 partial inspection, not duplicated; push/manual conclusions unverified. Seven repositories freshly enumerated; isolated research file, no personal data, production changes or paid services. Direct studio coordination unverified.
