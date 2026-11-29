# IT-20261129-47 — The tenth witness
Parent: [46](2026-11-29-invisible-trail-confidence-gate-46.md), verified on main.
Hypothesis: preserve original votes and add expert likelihood once rather than replace votes. Equal binary priors, symmetric independent signals, independently sampled confidence classes (.55/.85), nine voters. Enumerate 4^9 confidence/correctness states and two expert outcomes. Results in order: unweighted majority, calibrated weighted votes, calibrated fusion, random expert incorrectly assumed .8, random expert correctly ignored, .8 expert assumed .99: [0.9011913399998308,0.9538717811709012,0.965312482355395,0.9397625029690272,0.9538717811705845,0.925948117983679]. Four assertions passed. Counterexample: miscalibrated expert can harm fusion. No empirical AI or biological claims. Open branches: shared errors, unknown calibration, held-out estimation, asymmetric losses. Six trails: punchline (weight of context), absence (retain weak evidence), disobedience (audit expert calibration), memory (preserve original likelihoods), adaptation (add rather than replace), regulation (sensor fusion analogy). Mesh CI: verified parent records Nov 29 partial check; not duplicated; push/manual unknown. Seven repositories rediscovered. Isolated new file; direct studio coordination not performed. No personal data or paid services.
## Reproduce (JavaScript)
```js
function run(actualExpert=.8, assumedExpert=.8, weighted=true){
let acc=0;
for(let mask=0;mask<4**9;mask++){
let m=mask,w=1,s=0;
for(let i=0;i<9;i++){let d=m%4;m=Math.floor(m/4);let p=d<2?.55:.85, correct=d%2===0;w*=.5*(correct?p:1-p);s+=(correct?1:-1)*(weighted?Math.log(p/(1-p)):1);}
for(let e of [1,-1]){let z=s+e*Math.log(assumedExpert/(1-assumedExpert));acc+=w*(e===1?actualExpert:1-actualExpert)*(Math.abs(z)<1e-10?.5:z>0?1:0);}
}return acc}
const rows=[run(.8,.5,false),run(.8,.5),run(),run(.5,.8),run(.5,.5),run(.8,.99)];
const tests=[rows[1]>rows[0],rows[2]>=rows[1],rows[3]<rows[4],rows[5]<rows[2]];
if(!tests.every(Boolean))throw Error("assertion");
console.log(rows,tests);
```
