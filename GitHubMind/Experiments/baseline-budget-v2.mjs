import assert from 'node:assert/strict';
const bits=h=>Array.from({length:8},(_,i)=>(h>>i)&1);
const weight=h=>bits(h).reduce((a,b)=>a+b,0);
const distance=(a,b)=>weight(a^b);
const all=Array.from({length:256},(_,i)=>i);
const nearest=book=>({book,encode:h=>book.reduce((best,v,i)=>distance(h,v)<distance(h,book[best])?i:best,0)});
const sparse=all.filter(h=>weight(h)<=2),small=all.filter(h=>weight(h)<=1);
const book=[...small,...small.map(h=>h^255)];
while(book.length<64){let best=-1,score=Infinity;const d=all.map(h=>Math.min(...book.map(v=>distance(h,v))));for(const c of all.filter(h=>h<128&&!book.includes(h)&&!book.includes(h^255))){const s=all.reduce((a,h)=>a+Math.min(d[h],distance(h,c),distance(h,c^255)),0);if(s<score){score=s;best=c}}book.push(best,best^255)}
const codecs={fixed:{book:all.slice(0,64),encode:h=>h&63},anomaly:nearest(sparse),adaptive18:nearest([...small,...small.map(h=>h^255)]),adaptive64:nearest(book),parity64:nearest(all.slice(0,64).map(h=>h|((weight(h&21)%2)<<6)|((weight(h&42)%2)<<7)))};
for(const c of Object.values(codecs)){assert(c.book.length<=64);assert.equal(new Set(c.book).size,c.book.length);for(const h of all){const k=c.encode(h);assert(Number.isInteger(k)&&k>=0&&k<c.book.length)}}
for(const p of [.05,.5,.9]){const out={};let mass=0;for(const [name,c] of Object.entries(codecs)){let accuracy=0,exact=0;mass=0;for(const h of all){const n=weight(h),w=p**n*(1-p)**(8-n),e=distance(h,c.book[c.encode(h)]);accuracy+=w*(1-e/8);exact+=w*Number(e===0);mass+=w}assert(Math.abs(mass-1)<1e-10);out[name]={codes:c.book.length,accuracy,exact}}console.log(JSON.stringify({p,...out}))}
// Fixed shared greedy codebook, not proven optimal. No population parameter at inference.
