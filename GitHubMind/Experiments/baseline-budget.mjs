// Equal six-bit budgets; no population parameter supplied to decoders.
import assert from 'node:assert/strict';
const bits=h=>Array.from({length:8},(_,i)=>(h>>i)&1);
const subsets=[[],...Array.from({length:8},(_,i)=>[i]),...Array.from({length:8},(_,i)=>Array.from({length:7-i},(_,j)=>[i,i+j+1])).flat()];
const adaptive=[[],...Array.from({length:8},(_,i)=>[i])];
const codecs={
 fixed:{encode:x=>x.slice(0,6).reduce((a,v,i)=>a+(v<<i),0),decode:c=>[...bits(c).slice(0,6),0,0]},
 anomaly:{encode:x=>subsets.findIndex(s=>s.join()==x.flatMap((v,i)=>v?[i]:[]).slice(0,2).join()),decode:c=>bits(0).map((_,i)=>Number(subsets[c].includes(i)))},
 adaptive:{encode:x=>{const b=Number(x.reduce((a,v)=>a+v,0)>4);const s=x.flatMap((v,i)=>v!==b?[i]:[]).slice(0,1);return b*32+adaptive.findIndex(t=>t.join()==s.join())},decode:c=>bits(0).map((_,i)=>Number(c>=32)^Number(adaptive[c%32].includes(i)))}
};
for(const p of [.05,.5,.9]){
 let mass=0;const out={};
 for(const [name,c] of Object.entries(codecs)){
 let accuracy=0,exact=0;mass=0;
 for(let h=0;h<256;h++){const x=bits(h),n=x.reduce((a,v)=>a+v,0),w=p**n*(1-p)**(8-n),k=c.encode(x);assert(Number.isInteger(k)&&k>=0&&k<64);const y=c.decode(k);assert.equal(y.length,8);const errors=y.reduce((a,v,i)=>a+Number(v!==x[i]),0);accuracy+=w*(1-errors/8);exact+=w*Number(errors===0);mass+=w}
 assert(Math.abs(mass-1)<1e-10);out[name]={accuracy,exact};
 }
 console.log(JSON.stringify({p,...out}));
}
// Adaptive uses only 18 of 64 possible codes: deliberately nonoptimal.
// Compare with a stronger adaptive code before making general claims.
