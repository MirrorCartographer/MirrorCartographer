# IT-20261130-78 — The uncalibrated auditor
Parent: [77](2026-11-30-invisible-trail-dangerous-middle-77.md), fetched on main. Seven repository records returned.
Hypothesis: removing stipulated auditor calibration eliminates guaranteed audit value. Allow q (probability of duplication report) to vary independently over [0,1] at each copying rate r. Loss is affine in posterior p and q separately, so its maximum over the enclosing rectangle is attained at corners. The posterior is monotonic in r, hence endpoints suffice here, unlike parent model. For each response probability x or y the maximum of 10p+z(1-11p) over p endpoints is minimized at z=10/11, where loss is constant 10/11. Thus exact minimax policy ignores auditor. This is not a claim that real auditors are useless; calibrated restrictions may restore value. Randomization assumes private draws and expected loss, not individual safety. Results: {"lo":0.038834951456310676,"hi":0.9999055951557918,"z":0.9090909090909091,"v":0.909090909090909,"prior":1.099980174982715,"checks":[true,true,true,true]}.
Branches: structural memory records calibration assumptions; disobedient instrument rejects unvalidated authority; absence represents missing calibration; reciprocal adaptation seeks calibration evidence; punchline and biological regulation remain analogies, not demonstrated applications. Open: bounded calibration error, reversible actions, individual risk constraints.
CI: parent records partial Nov 30 check; not duplicated; push/manual unverified. Studio coordination outstanding; isolated new file, no production changes or paid services.
## Reproduce
```js
const p=r=>{let k=4*((.8+.2*r)/(.2+.8*r))**9;return k/(99+k)};
const risk=(p,z)=>10*p+z*(1-11*p);
const worst=(x,y)=>Math.max(...[0,1].flatMap(r=>[0,1].map(q=>risk(p(r),q*x+(1-q)*y))));
const lo=p(1),hi=p(0),z=10*(hi-lo)/(11*(hi-lo)),v=risk(lo,z);
const checks=[Math.abs(z-10/11)<1e-12,Math.abs(v-10/11)<1e-12,worst(.89,.975)>v,Math.abs(worst(z,z)-v)<1e-12];
if(!checks.every(Boolean))throw Error("regression");
console.log({lo,hi,z,v,prior:worst(.89,.975),checks});
```
