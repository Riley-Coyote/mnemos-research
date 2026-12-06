// author: ChatGPT; model: gpt-6.2; harness: ChatGPT; date: 2026-12-06; blind: no
// Run with node diagnostic.js; no dependencies, no model calls.
function diagnostic(){
 let seed=20261206, rnd=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
 const patterns=Array.from({length:64},(_,n)=>Array.from({length:6},(_,j)=>(n>>j)&1)).filter(a=>a.reduce((x,y)=>x+y,0)===3);
 const update=(p,seq)=>seq.reduce((v,x)=>.75*v+.25*x,p);
 const logs=patterns.map(h=>h.map(x=>(x?"00011101":"11100001").split("").map(Number)));
 const recency=logs.map(h=>h.map(seq=>update(.5,seq)));
 const constant=(p)=>patterns.map(()=>Array(6).fill(p));
 const variants={cold:constant(.5),count:logs.map(h=>h.map(s=>s.reduce((a,b)=>a+b,0)/s.length)),last:logs.map(h=>h.map(s=>s[s.length-1])),recency,replay:logs.map(h=>h.map(s=>update(.5,s))),cyclic:recency.map(p=>p.map((_,i)=>p[(i+1)%6])),persona:patterns.map(()=>[.2,.2,.2,.8,.8,.8]),random_fingerprint:patterns.map(()=>patterns[Math.floor(rnd()*patterns.length)].map(x=>x?.8:.2))};
 const mean=a=>a.reduce((s,x)=>s+x,0)/a.length, dist=(a,b)=>mean(a.map((x,i)=>Math.abs(x-b[i]))), sq=(a,b)=>mean(a.map((x,i)=>(x-b[i])**2));
 const draw=p=>p.map(x=>mean(Array.from({length:64},()=>+(rnd()<x))));
 const out={seed:20261206,patterns,logs,variants:{},transplant:{before:[recency[0],recency[19]],after:[recency[19],recency[0]]},revision:{before:recency[0],after:recency[0].map((x,i)=>i===0?update(x,Array(8).fill(0)):x)}};
 for(const [name,states] of Object.entries(variants)){
 const pairs=[];for(let i=0;i<20;i++)for(let j=i+1;j<20;j++)pairs.push(dist(states[i],states[j]));
 const a=states.map(draw), b=states.map(draw);
 const matches=b.map(q=>a.reduce((best,x,i)=>sq(q,x)<sq(q,a[best])?i:best,0));
 out.variants[name]={states,probe_a:a,probe_b:b,matches,mean_between_tv:mean(pairs),mean_action:mean(states.flat()),history_alignment:mean(states.map((p,i)=>mean(p.map((x,j)=>patterns[i][j]?x:1-x)))),matching_accuracy:mean(matches.map((x,i)=>+(x===i))),competence:1};
 }
 return out;
}
console.log(JSON.stringify(diagnostic(),null,2));
