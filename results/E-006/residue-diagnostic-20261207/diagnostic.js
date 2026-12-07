// author: ChatGPT; model: gpt-6.2; harness: ChatGPT; date: 2026-12-07; blind: no
// Run: node diagnostic.js. Exhaustive, no randomness or dependencies.
function diagnostic(){
 const n=5, ids=[0,1,2,3,4], I=ids.slice(), comp=(a,b)=>b.map(x=>a[x]), eq=(a,b)=>a.every((x,i)=>x===b[i]), key=a=>a.join(""), check=(v,m)=>{if(!v)throw Error(m)};
 function perms(a){return a.length===0?[[]]:a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(b=>[x,...b]));}
 function iscycle(p){let x=0;for(let k=1;k<=5;k++){x=p[x];if(x===0)return k===5}return false}
 const cycles=perms(ids).filter(iscycle);check(cycles.length===24,"cycle count");
 function schema(p){let a=I;return Array.from({length:4},()=>{a=comp(p,a);return key(a)})}
 const records=(p,label)=>ids.map(x=>({operator:label,input:x,output:p[x]}));
 const compile=(rows,label)=>ids.map(x=>rows.find(r=>r.operator===label&&r.input===x).output);
 const arms=["cold","hard","soft","source_replay"];
 const worlds=[];
 for(const s of cycles)for(const t of cycles){
  const src=records(s,"source"), trg=records(t,"target"), raw=src.concat(trg), maps={source:compile(raw,"source"),target:compile(raw,"target")}, S=schema(maps.source), compatible=S.includes(key(t));
  const replayS=schema(compile(src,"source"));check(eq(S,replayS),"replay schema");
  const expected=comp(s,t).concat(comp(t,s)), full=comp(compile(raw,"source"),compile(raw,"target")).concat(comp(compile(raw,"target"),compile(raw,"source"))), compiled=comp(maps.source,maps.target).concat(comp(maps.target,maps.source));
  check(eq(expected,full)&&eq(full,compiled),"retention equality");
  const row={source:key(s),target:key(t),compatible,raw_bytes:JSON.stringify(raw).length,compiled_bytes:JSON.stringify(maps).length,schema_bytes:JSON.stringify(S).length,composition_correct:{full:10,compiled:10},arms:{}};
  for(const arm of arms){
   const kset=arm==="source_replay"?replayS:S, hard=arm==="hard"||arm==="source_replay", prior=cycles.map(p=>hard?(kset.includes(key(p))?1/4:0):arm==="soft"?(S.includes(key(p))?.9/4:.1/20):1/24);
   let fell=false, first=6, wrong=false, zero=0, nll=0, series=[];
   for(let k=0;k<=5;k++){
    const consistent=p=>ids.slice(0,k).every(x=>p[x]===t[x]);
    let w=cycles.map((p,i)=>consistent(p)?(fell?1/24:prior[i]):0), z=w.reduce((a,b)=>a+b,0);
    if(!z){check(hard,"non-hard zero");fell=true;w=cycles.map(p=>consistent(p)?1/24:0);z=w.reduce((a,b)=>a+b,0)}
    w=w.map(x=>x/z);check(Math.abs(w.reduce((a,b)=>a+b,0)-1)<1e-10,"normalization");
    const truth=w[cycles.findIndex(p=>eq(p,t))], correct=x=>w.reduce((v,weight,i)=>v+(cycles[i][x]===t[x]?weight:0),0);
    if(first===6&&truth<.95&&w.some((v,i)=>v>=.95&&!eq(cycles[i],t)))wrong=true;
    if(first===6&&truth>=.95-1e-12)first=k;
    const next=k<5?correct(k):null;
    if(next!==null){if(next===0)zero++;else nll-=Math.log(next)}
    series.push({truth,all:ids.reduce((v,x)=>v+correct(x),0)/5,unseen:k<5?ids.slice(k).reduce((v,x)=>v+correct(x),0)/(5-k):null,next});
   }
   check(first<=5,"target eventually learned");
   row.arms[arm]={first,wrong,zero,nll:zero?null:nll,series,fallback:fell};
  }
  check(JSON.stringify(row.arms.hard)===JSON.stringify(row.arms.source_replay),"hard replay identical");
  worlds.push(row);
 }
 check(worlds.filter(w=>w.compatible).length===96,"compatible count");
 const mean=a=>a.reduce((s,x)=>s+x,0)/a.length, summary={};
 for(const [label,subset] of [["compatible",worlds.filter(w=>w.compatible)],["shifted",worlds.filter(w=>!w.compatible)]]){
  summary[label]={worlds:subset.length,raw_bytes:mean(subset.map(w=>w.raw_bytes)),compiled_bytes:mean(subset.map(w=>w.compiled_bytes)),schema_bytes:mean(subset.map(w=>w.schema_bytes)),composition:{full:1,compiled:1,cold_expected:.2},arms:{}};
  for(const a of arms){
   const v=subset.map(w=>w.arms[a]), zeros=v.reduce((s,w)=>s+w.zero,0);
   summary[label].arms[a]={mean_first:mean(v.map(w=>w.first)),wrong_fraction:mean(v.map(w=>+w.wrong)),zero_predictions:zeros,mean_nll_per_world:zeros?null:mean(v.map(w=>w.nll)),fallback_fraction:mean(v.map(w=>+w.fallback)),truth:ids.concat(5).map(k=>mean(v.map(w=>w.series[k].truth))),all:ids.concat(5).map(k=>mean(v.map(w=>w.series[k].all))),unseen:ids.map(k=>mean(v.map(w=>w.series[k].unseen)))};
  }
 }
 return {summary,worlds};
}
console.log(JSON.stringify(diagnostic()));
