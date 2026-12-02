# IT-20261201-106 — The memory that earns its forgetting
Durable parent: [105](2026-12-01-invisible-trail-memory-order-105.md), freshly retrieved from main. Conceptual ancestry 102–104 via 105.
Hypothesis: compression should preserve distinctions relevant to specified future tasks, not all past distinctions. For task "does appending the next symbol complete AB?", a single bit (whether the previous symbol was A) is sufficient. It is also necessary: histories A and B require different answers when B arrives. This is a finite-state automaton / right-congruence example, not a novel theorem. Counts and length cannot distinguish AB from BA, but appending B yields different answers. Conversely the one-bit state cannot answer how many As occurred or reconstruct chronology. Task sufficiency is not universal sufficiency.
Evidence: exhaustive enumeration of all 511 binary histories of length 0–8 and both next symbols, 1022 assertions passed in JS. Reproduction:
```js
const words=[""];for(let i=0;i<8;i++)for(const w of words.filter(w=>w.length===i))words.push(w+"A",w+"B");
let checks=0;
for(const w of words)for(const u of ["A","B"]){
 if((w+u).endsWith("AB")!==(w.endsWith("A")&&u==="B"))throw Error("bad");
 checks++;
}
console.log(checks);
```
Counterexample: AB and BB have identical one-bit states but different A counts. An unanticipated task can invalidate a previously sufficient compression. Open experiment: compare bounded memory policies under task changes, quantify irreversible loss, preserve provenance and explicit unsupported-query markers. No human data.
Branches: punchline—retain setup distinctions needed by a later reversal; absence—mark discarded information as unavailable; disobedient instrument—decline unsupported reconstruction; structural memory—task-relative sufficient state; reciprocal adaptation—test changing task requirements; biological regulation—analogy to state-dependent responses, not empirical biology.
CI: Dec 1 partial check recorded in freshly retrieved parent 105; not duplicated. Push/manual conclusions remain unverified. Seven repositories enumerated before selection; isolated file, no production changes or paid services. Direct studio coordination unverified.
