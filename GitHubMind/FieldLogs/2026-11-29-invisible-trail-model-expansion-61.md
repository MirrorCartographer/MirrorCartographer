# IT-20261129-61 — The sixty-seventh possibility
Parent: [60](2026-11-29-invisible-trail-posterior-sampling-60.md), recovered from main. Owner discovery: mirror-cartographer-ui, MirrorCartographer, J, c, S, B, r. Keep research in GitHubMind, isolated path.
Hypothesis: a model-expansion action can beat search within a fixed model even when expansion usually fails.
Experiment: six probes, 66 old candidates with six successes uniformly distributed. Fixed search yields 6/11 expected successes. Expansion consumes two probes; with probability p it reveals a new pool of four candidates with exactly three successes, otherwise spend remaining four probes in old pool. No double counting. Expected expansion yield (1-p)*4/11+3p. Break-even p=2/29 (~6.90%). This is a stipulated synthetic opportunity model, not evidence that actual invention succeeds at that rate.
Results: [{"p":0,"fixed":0.5454545454545454,"expand":0.36363636363636365,"advantage":-0.18181818181818177},{"p":0.05,"fixed":0.5454545454545454,"expand":0.4954545454545455,"advantage":-0.04999999999999993},{"p":0.1,"fixed":0.5454545454545454,"expand":0.6272727272727273,"advantage":0.0818181818181819},{"p":0.2,"fixed":0.5454545454545454,"expand":0.8909090909090911,"advantage":0.3454545454545457},{"p":0.5,"fixed":0.5454545454545454,"expand":1.6818181818181819,"advantage":1.1363636363636365},{"p":1,"fixed":0.5454545454545454,"expand":3,"advantage":2.4545454545454546}]
Checks executed: three assertions (failure at p=0, benefit at p=.1, yield 3 at p=1).
Counterexamples: expensive expansion, redundant new candidates, or delayed payoff can erase benefit. Prior knowledge of p is itself an assumption. Open branches: learn p under changing conditions; penalize duplicate candidates; use grammar expansion to generate falsifiable hypotheses rather than oracle-provided pools.
Six trails: punchline (new interpretation), absence (missing candidates), disobedient instrument (question model boundary), structural memory (record failed expansions), reciprocal adaptation (learn expansion yield), biological regulation (analogy only; no biological claim).
CI: parent records partial daily check on Nov 29; not duplicated; push/manual status unknown. No direct studio coordination; isolated new file avoids shared edits. No personal data or paid services.
## Reproduce
```js
function experiment(){let rows=[];for(let p of [0,.05,.1,.2,.5,1]){let fixed=6/11;let expand=(1-p)*4/11+p*3;rows.push({p,fixed,expand,advantage:expand-fixed})}return rows}
const rows=experiment();if(!(rows[0].advantage<0&&rows[2].advantage>0&&rows[5].expand===3))throw Error("checks");console.log(rows);
```
