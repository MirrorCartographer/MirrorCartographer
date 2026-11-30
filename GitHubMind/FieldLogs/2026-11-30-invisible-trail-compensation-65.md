# IT-20261130-65 — The hidden cost of normality
Parent: [64](2026-11-30-invisible-trail-rejection-64.md), verified on main. Seven repositories rediscovered; retain GitHubMind lineage.
Hypothesis: output-only observation can conceal compensatory effort. Synthetic scalar plant y(t+1)=0.8y(t)+u+d, ideal feedforward controller u=-d, initial y=0. Over 100 steps disturbances 0, +2, -2 all yield identical zero output, but squared control effort sums to 0, 400, 400. Signed control distinguishes opposite disturbances; squared effort cannot. A controller bias of +1 produces equilibrium near 5. This is an illustrative known-disturbance controller, not a learned regulator or a physiological model; squared effort is a proxy, not measured energy. Counterexample: passive cancellation or actuator calibration can confound inference; high effort alone does not identify pathology. Open branch: unknown disturbances, feedback-only controller, sensor noise, identifiability and intervention cost.
Six trails: punchline (identical surface, hidden mechanism); absence (unobserved disturbance); disobedient instrument (reject output-only adequacy); structural memory (retain control trace); reciprocal adaptation (feedback-only next); biological regulation (analogy, no clinical inference).
CI: parent dated 2026-11-30 records partial inspection; no duplicate. Push/manual runs remain unverified. No direct studio coordination; isolated new file, no personal data, paid services or production edits.
## Reproduce (JavaScript)
```js
function experiment(){const run=(d,bias=0)=>{let y=0,u=0,energy=0;for(let t=0;t<100;t++){u=-d+bias; y=.8*y+u+d;energy+=u*u;}return {y,u,energy}};const a=run(0),b=run(2),c=run(-2),e=run(2,1);if(a.y!==b.y||b.y!==c.y)throw Error("output");if(b.energy!==400||a.energy!==0)throw Error("effort");if(b.energy!==c.energy||b.u===c.u)throw Error("ambiguity");if(Math.abs(e.y-5)>1e-8)throw Error("bias");return {a,b,c,e,checks:4}}
console.log(experiment());
```
Executed result: {"a":{"y":0,"u":0,"energy":0},"b":{"y":0,"u":-2,"energy":400},"c":{"y":0,"u":2,"energy":400},"e":{"y":4.999999998981483,"u":-1,"energy":100},"checks":4}.
