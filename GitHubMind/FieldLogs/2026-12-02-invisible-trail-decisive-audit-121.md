# IT-20261202-121 — The audit that pays for itself by ending the audit
Parent: [120](2026-12-02-invisible-trail-disagreement-laboratory-120.md), freshly retrieved.
Hypothesis: selecting audits by local information-per-cost can be inferior to selecting an audit that settles a decision outright.
Model: unresolved binary paired differences contribute +/- positive weight w; known signed advantage s. Stop when |s| exceeds sum of remaining weights, or no cases remain (ties distinguished). Audits reveal exact sign at cost c. Minimax recurrence C(s,R)=min_i[c_i+max(C(s+w_i,R-i),C(s-w_i,R-i))], with zero at stopping states.
Evidence: weights 1,1,3 and costs 1,1,3, s=0. Auditing weight 3 first settles ranking for cost 3; ratio heuristic with stable input-order ties can spend 5. Stronger strict-ratio example: weights 1,1,3, costs 1,1,4: small cases have ratio 1 versus .75, yet large case alone settles ranking for 4, versus worst-case 6 for ratio policy. This is a synthetic deterministic worst-case model, not empirical performance.
Executed: 770 equal-cost four-item states (weights 1..5 sorted, s=-5..5); largest-first matched optimal in all. 12,096 three-item states (weights 1..4, costs 1..3, s=-3..3); largest-first matched optimal in all, ratio heuristic failed 291. No universal optimality claim for largest-first; strict-ratio example lies outside cost grid.
Reproduce:
```js
function solve(items,s,policy){
 if(!items.length||Math.abs(s)>items.reduce((a,b)=>a+b.w,0))return 0;
 let choices=items.map((x,i)=>({x,i}));
 if(policy==="weight")choices.sort((a,b)=>b.x.w-a.x.w);
 if(policy==="ratio")choices.sort((a,b)=>b.x.w/b.x.c-a.x.w/a.x.c);
 if(policy!=="optimal")choices=choices.slice(0,1);
 return Math.min(...choices.map(({x,i})=>{let r=items.filter((_,j)=>i!==j);return x.c+Math.max(solve(r,s+x.w,policy),solve(r,s-x.w,policy))}));
}
let n=0,failW=0,failR=0;
for(let a=1;a<=4;a++)for(let b=1;b<=4;b++)for(let c=1;c<=4;c++)for(let x=1;x<=3;x++)for(let y=1;y<=3;y++)for(let z=1;z<=3;z++)for(let s=-3;s<=3;s++){
 let items=[{w:a,c:x},{w:b,c:y},{w:c,c:z}];
 let o=solve(items,s,"optimal"),w=solve(items,s,"weight"),r=solve(items,s,"ratio");
 if(o>w||o>r)throw Error("bound");n++;failW+=+(w>o);failR+=+(r>o);
}
console.log({n,failW,failR});
```
Branches: punchline (one decisive contextual clue); absence (remaining uncertainty bounded); disobedient instrument (stop once decision settled); structural memory (retain weights and audit costs); reciprocal adaptation (paired version comparison); biological regulation (costly sensing analogy only).
Open: prove or refute largest-first optimality; tie-aware stopping, correlated signs, fallible audits, absolute accuracy and population generalization. Established minimax decision-tree methods, proposed application.
CI 2026-12-02: parent confirms partial daily inspection; no duplicate; push/manual conclusions unverified. Seven repositories freshly enumerated. Isolated research file, no production changes, paid services or personal data. Direct studio coordination not verified.
