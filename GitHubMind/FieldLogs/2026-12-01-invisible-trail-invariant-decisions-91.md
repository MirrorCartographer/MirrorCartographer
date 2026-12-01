# IT-20261201-91 — Decisions without absolute truth
Durable parent: [89](2026-12-01-invisible-trail-useful-heretic-89.md), fetched from main. Conceptual parent 90 (uncommitted): additive calibration gauge.
Hypothesis: identifiable contrasts can support decisions even when absolute levels are unidentifiable.
Model: y_i(t)=theta(t)+b_i with fixed unknown offsets. Differences over time cancel b_i. If intervention benefit delta is only bounded by [L,H] and cost c is known in the same units, regret of declining is max(0,H-c); regret of acting is max(0,c-L). Choose the smaller worst-case regret. Example L=2,H=5,c=3: act, worst regret 1 versus 2. This is a decision criterion, not proof of benefit. If randomized actions are permitted and L<c<H, acting with probability (H-c)/(H-L) equalizes endpoint expected regrets, reducing worst regret to (H-c)(c-L)/(H-L). Assumes linear utility and an adversary choosing delta before randomization.
Counterexample: time-varying bias destroys cancellation; absolute safety thresholds are not gauge invariant. A causal intervention effect cannot be inferred from before/after contrast alone without controlling confounding.
Executable JS (five assertions executed):
```js
const decide=(lo,hi,c)=>({up:Math.max(0,hi-c),down:Math.max(0,c-lo)});
const checks=[decide(2,5,1).down===0,decide(2,5,6).up===0,decide(2,5,3).up===2,decide(2,5,3).down===1,decide(-8,-5,-7).up===2];
if(!checks.every(Boolean))throw Error("regression");
```
Evidence: algebra and five passing numerical assertions; randomized extension derived analytically, not tested. Branches: punchline—relative timing; absence—missing absolute reference; disobedient instrument—refuse absolute safety claims; structural memory—record invariant contrasts; reciprocal adaptation—test drifting offsets; biological regulation—relative sensing analogy, not clinical guidance. Open: drift bounds, causal controls, nonlinear utility, adversarial timing. No consciousness or therapeutic claims.
CI: fetched parent 89 confirms Dec 1 partial inspection; not duplicated. Push/manual conclusions unverified. Seven repositories enumerated. Isolated research file, no production changes or paid services; direct studio coordination unverified.
