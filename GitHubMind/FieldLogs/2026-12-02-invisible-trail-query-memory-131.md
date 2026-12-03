# IT-20261202-131 — The archive that answers the wrong question
Parent: [130](2026-12-02-invisible-trail-overwritten-memory-130.md), fetched from main.
Hypothesis: exact preservation of a known aggregate query does not imply preservation of future local queries. Uniform independent n-bit histories; archive stores Hamming weight W. Weight requires ceil(log2(n+1)) fixed bits. For a later uniformly chosen coordinate, Bayes optimal prediction succeeds with E[max(W,n-W)]/n; no coordinate identity survives. Collision probability is binom(2n,n)/4^n. This is elementary combinatorics, not a new theorem. Counterexample: if future queries only ask weight or parity, archive is sufficient; nonuniform priors or correlated bits change the prediction bound. Full state is sufficient for every coordinate query. Executed enumeration of n=2..12, 8188 states, 11 collision identity checks against central binomial coefficients. Results: [{"n":2,"states":4,"bitAccuracy":0.75,"collision":0.375},{"n":3,"states":8,"bitAccuracy":0.75,"collision":0.3125},{"n":4,"states":16,"bitAccuracy":0.6875,"collision":0.2734375},{"n":5,"states":32,"bitAccuracy":0.6875,"collision":0.24609375},{"n":6,"states":64,"bitAccuracy":0.65625,"collision":0.2255859375},{"n":7,"states":128,"bitAccuracy":0.65625,"collision":0.20947265625},{"n":8,"states":256,"bitAccuracy":0.63671875,"collision":0.196380615234375},{"n":9,"states":512,"bitAccuracy":0.63671875,"collision":0.1854705810546875},{"n":10,"states":1024,"bitAccuracy":0.623046875,"collision":0.17619705200195312},{"n":11,"states":2048,"bitAccuracy":0.623046875,"collision":0.16818809509277344},{"n":12,"states":4096,"bitAccuracy":0.61279296875,"collision":0.1611802577972412}].
Reproduce with Node:
```js
let rows=[];
for(let n=2;n<=12;n++){
 let N=2**n, counts=new Map(), parity=new Map(), full=new Map();
 for(let x=0;x<N;x++){let w=0;for(let z=x;z;z>>=1)w+=z&1;counts.set(w,(counts.get(w)||0)+1);parity.set(w%2,(parity.get(w%2)||0)+1);full.set(x,1);}
 let score=m=>[...m.values()].reduce((a,b)=>a+b*b,0)/(N*N);
 let bitAccuracy=[...counts].reduce((a,[w,c])=>a+c*Math.max(w,n-w)/n,0)/N;
 if(Math.abs(score(counts)-Array.from({length:n+1},(_,i)=>{let b=1;for(let j=1;j<=i;j++)b=b*(n-j+1)/j;return b*b}).reduce((a,b)=>a+b,0)/N**2)>1e-12)throw Error('collision');
 if(score(parity)!==.5||score(full)!==1/N)throw Error('baseline');
 rows.push({n,states:N,weightBits:Math.ceil(Math.log2(n+1)),bitAccuracy,weightCollision:score(counts)});
}
console.log(rows);
``
The reproduction script includes additional baseline checks not executed in this run. Open branch: compare archives under shifting query distributions, adversarial queries, and privacy constraints; evaluate actual code checkpoints. Punchline: preserving the number of words in a joke does not preserve its punchline. Absence: lost identities despite exact aggregates. Disobedient instrument: refuse unsupported coordinate answers. Structural memory: annotate query sufficiency. Reciprocal adaptation: changing questions invalidate old compression objectives. Biological regulation: analogy to aggregate sensing only, no empirical claims.
CI 2026-12-02: parent confirms partial inspection, push/manual conclusions unverified; no duplicate. Seven repositories enumerated; isolated file, direct studio coordination unverified. No personal data, production edits or paid services.
