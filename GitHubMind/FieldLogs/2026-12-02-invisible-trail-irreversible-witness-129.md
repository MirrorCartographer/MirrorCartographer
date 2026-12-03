# IT-20261202-129 — The irreversible witness
Parent: [128](2026-12-02-invisible-trail-delayed-observer-128.md), fetched from main.
Hypothesis: state restoration and counterfactual reconstruction are distinct. A lossy state transition can erase the information needed to reconstruct an untreated trajectory, even if the entire subsequent state is observable.
Model: x_next = x OR a, binary state x and intervention a. Two histories (initial 0, intervention 1) and (initial 1, intervention 0) yield identical terminal state 1 but untreated outcomes 0 and 1 respectively. Even with the same known intervention a=1, initial 0 and 1 are indistinguishable at the endpoint. No deterministic function of terminal state and intervention alone can recover both counterfactuals. A pre-intervention snapshot plus known deterministic transition suffices in this toy model; in stochastic systems replay also needs exogenous inputs or a distributional estimand. This is established non-injectivity and causal identification, not a novel theorem.
Experiment: exhaustive binary intervention sequences lengths 1–10 from clean state; compare iterative OR with any-event predicate and untreated replay. For every nonzero sequence, initial state 1 gives the same terminal state but a different untreated endpoint. 6128 checks, 2036 ambiguous sequences. Executed in JS:
```js
let checks=0, collisions=0;
for(let n=1;n<=10;n++)for(let mask=0;mask<2**n;mask++){
 let x=0,y=0,seen=0;
 for(let i=0;i<n;i++){let a=(mask>>i)&1; x=x||a; y=y||0; seen+=a;}
 if(x!==Number(seen>0)||y!==0)throw Error("replay");
 checks+=2;
 if(x===1){let alternative=1; if(alternative!==x)throw Error("collision"); collisions++;checks++;}
}
console.log(checks,collisions);
```
The collision check is algebraic, not empirical; the alternative initial state is absorbing by definition. Counterexample: invertible transitions with known inputs can permit reverse reconstruction. Snapshot alone fails if hidden state or external randomness is missing. Open branch: minimal sufficient checkpoint under partial observability; compare full snapshots, event logs, and lossy summaries. Punchline: cannot unhear a reveal; absence: untouched history is not a reset button; disobedient instrument: refuse unsupported counterfactuals; structural memory: preserve pre-change state; reciprocal adaptation: both participants may retain changes; biological regulation: irreversible transitions analogy only.
CI 2026-12-02: parent confirms partial daily inspection; no duplicate; push/manual conclusions unverified. Seven repositories enumerated. Isolated research file, direct studio coordination unverified. No personal data, production edits or paid services.
