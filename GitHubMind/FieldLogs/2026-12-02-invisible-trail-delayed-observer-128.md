# IT-20261202-128 — The delayed observer
Parent: [127](2026-12-02-invisible-trail-shadow-observer-127.md), retrieved from main. Hypothesis: randomized current-treatment contrasts can miss delayed intervention effects even with perfect endpoint measurement.
Model: binary persistent memory state with prevalence m; current assignment independent Bernoulli(f); existing memory persists with probability rho; if absent after decay, an active encounter creates memory with probability a. Endpoint measured BEFORE current intervention, event probability p+(1-p)m. Recurrence m_next=f*a+rho*(1-f*a)*m. Starting at zero, m_t=f*a*(1-[rho*(1-f*a)]^t)/(1-rho*(1-f*a)). Current active/control contrast is zero by construction, but sustained policy changes future outcomes. At p=.05,a=.2,rho=.9,f=.5, equilibrium m=.5263158 and endpoint .55 versus .05 under never inspect from clean state. This is an estimand mismatch, not a failure of randomization. Counterexample: rho=0 still permits one-step carryover; a=0 eliminates induction; a current-treatment contrast can detect immediate effects if present. Evidence is synthetic, not empirical. Established carryover and causal policy evaluation.
Executed 38400 numerical assertions in JS (192 parameter combinations, 100 steps each):
```js
let checks=0;
for(const p of [0,.1,.5,1])for(const a of [0,.2,.8,1])for(const rho of [0,.3,.9,1])for(const f of [.1,.5,.9]){
 let m=0;
 for(let t=0;t<100;t++){
 const next=rho*m+(1-rho*m)*f*a;
 const closed=f*a*(1-Math.pow(rho*(1-f*a),t+1))/(1-rho*(1-f*a));
 if(Math.abs(next-closed)>1e-10)throw Error("state");
 const active=p+(1-p)*m,control=p+(1-p)*m;
 if(Math.abs(active-control)>1e-12)throw Error("contrast");
 m=next;checks+=2;
 }
}
console.log(checks);
```
The contrast assertion is a model identity, not independent validation; recurrence comparison checks implementation. Open experiment: randomize entire sequences or clusters, measure lagged endpoints, compare washout against persistent states, test correlated assignment and finite samples. Punchline: setup changes reception of later jokes; absence: clean history is a distinct control; disobedient instrument: reject wrong estimand; structural memory: retain assignment history; reciprocal adaptation: lagged effects; biological regulation: carryover analogy only.
CI 2026-12-02: retrieved parent confirms partial daily check; no duplicate; push/manual conclusions remain unverified. Seven repositories enumerated. Isolated file, direct studio coordination unverified. No personal data, production edits or paid services.
