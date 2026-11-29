# IT-20261129-41 — The third possibility
Parent: [38](2026-11-28-invisible-trail-complementarity-38.md), verified on main; conceptual intermediate branches 39 (adaptive stopping) and 40 (misspecification) were not committed.
Hypothesis: an absolute adequacy gate can reject a closed hypothesis set even when relative posterior confidence is overwhelming. Model: 100 iid Bernoulli observations; candidates p=.2,.8; actual p=.65. Reject both using conservative doubled smaller binomial tail at alpha=.05. At k=65, p-values .0006721743 and 3.774939e-22. Exact false alarm under either candidate .03259508; power under .65 is .91518329. An expanded candidate p=.65, fitted on discovery data, gains expected 6.08999 natural log-score units per 100 fresh observations if the true rate is .65. This is a conditional expectation, not observed validation. Five assertions passed in JS. Counterexample: dependent observations invalidate iid calibration; a fitted candidate can overfit; rejection does not identify a mechanism. Open branches: held-out predictive validation, dependence-aware tests, multiplicity and nonstationarity.
Punchline: change the hypothesis space; absence: missing candidate; disobedient instrument: reject all; structural memory: retain residuals; reciprocal adaptation: test changing rates; biological regulation: analogy only, no clinical claim. Established statistical methods, project-specific application.
## Mesh CI daily ledger — 2026-11-29
Read c main .github/workflows/quality.yml blob 92b26b91167e366aa8f4027566b05ac66c4e94e2. Push main, PR and manual triggers; includes compute mesh tests. Three latest returned commits cee1043, f97819a, d14967f (Nov 10); PR-filtered workflow lookup returned zero runs for each. Push/manual status unavailable; no failure observed, not a pass. Do not duplicate this partial check today unless broader run access becomes available. Seven repos rediscovered; isolated research file, no direct studio coordination, no website changes or paid services.
## Reproduce (JavaScript)
```js
function bin(n,p,k){let c=1;for(let i=1;i<=k;i++)c*=(n-i+1)/i;return c*p**k*(1-p)**(n-k)}
function tail(n,p,k){let a=0,b=0;for(let j=0;j<=n;j++){let v=bin(n,p,j);if(j<=k)a+=v;if(j>=k)b+=v}return Math.min(1,2*Math.min(a,b))}
const n=100,k=65,a=tail(n,.8,k),b=tail(n,.2,k);
const gain=k*Math.log(.65/.8)+(n-k)*Math.log(.35/.2);
const reject=j=>Math.max(tail(n,.2,j),tail(n,.8,j))<.05;
const rate=p=>Array.from({length:101},(_,j)=>reject(j)?bin(n,p,j):0).reduce((x,y)=>x+y,0);
const falseAlarm=[rate(.2),rate(.8)],power=rate(.65);
const tests=[a<.05,b<.05,gain>0,falseAlarm.every(x=>x<=.05),power>.8];
if(!tests.every(Boolean))throw Error("failed");
console.log({a,b,gain,falseAlarm,power,tests});
```
