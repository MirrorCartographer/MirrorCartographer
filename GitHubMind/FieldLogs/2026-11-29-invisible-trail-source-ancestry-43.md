# IT-20261129-43 — The photocopier is not a laboratory
Parent: [41](2026-11-29-invisible-trail-model-adequacy-41.md); conceptual intermediate 42 (effective sample size, uncommitted).
Hypothesis: exact iid adequacy tests become anti-conservative when repeated copies of independent source observations are treated as independent. Model: 100 records, m=100/r independent Bernoulli(.8) sources, each copied r times. Compare doubled smaller binomial tail at .05 on records versus unique sources. Exact enumeration, not Monte Carlo.
Results: {"rows":[{"copies":1,"naive":0.03259508308029416,"aware":0.03259508308029416},{"copies":2,"naive":0.10874929900268282,"aware":0.03293767237746691},{"copies":5,"naive":0.4018769334889245,"aware":0.021511001366792768},{"copies":10,"naive":0.698010112,"aware":0.006369382399999993},{"copies":20,"naive":0.5904,"aware":0.006719999999999994},{"copies":100,"naive":1,"aware":0}],"tests":[true,true,true,true]}
Counterexamples: independent repeated measurements may add information; shared ancestry does not imply perfect dependence. Deduplication can discard real evidence. Known source IDs are assumed; unknown dependence needs separate modeling. This is established statistical reasoning applied to project architecture, not a novel theorem.
Open branches: partial dependence, independent source discovery, held-out validation, source identity errors. Punchline: repetition without new evidence; absence: missing independent sources; disobedient instrument: audit provenance; structural memory: preserve source IDs; reciprocal adaptation: track convergence; biological regulation: correlated sensing analogy only.
Mesh CI: parent 41 records Nov 29 partial inspection; not duplicated; push/manual status unknown. Seven repositories rediscovered; isolated new file avoids shared edits; direct studio coordination not performed. No personal data, website changes or paid services.
## Reproduce (JS function body)
```js
function bin(n,p,k){let c=1;for(let i=1;i<=k;i++)c*=(n-i+1)/i;return c*p**k*(1-p)**(n-k)}
function tail(n,p,k){let a=0,b=0;for(let j=0;j<=n;j++){let v=bin(n,p,j);if(j<=k)a+=v;if(j>=k)b+=v}return Math.min(1,2*Math.min(a,b))}
function rate(m,r,p,naive){let s=0;for(let k=0;k<=m;k++)if(tail(naive?m*r:m,p,naive?k*r:k)<.05)s+=bin(m,p,k);return s}
const rows=[1,2,5,10,20,100].map(r=>({copies:r,naive:rate(100/r,r,.8,true),aware:rate(100/r,r,.8,false)}));
const tests=[Math.abs(rows[0].naive-rows[0].aware)<1e-12,rows.every(x=>x.aware<=.05+1e-12),rows[3].naive>.2,rows[5].naive>.99];
if(!tests.every(Boolean))throw Error(JSON.stringify({rows,tests}));return {rows,tests};
```
