"use strict";
const r=x=>+x.toFixed(7);
function trial(a,b,F=3.5,k=.25,n=30,rate=1,delta=.5,other=F,fee=0,levels=0,ref=0){
 let f=[F,other],z=0,x=[a,b],c=[0,0],flight=-1,cost=0,rows=[];
 for(let t=1;t<=n;t++){
   if(flight>=0)f[flight]++;
   flight=-1;
   if(ref && Math.max(...f)>ref+1e-12)throw Error("reference");
   const pre=f.slice(),p=[0,0];
   for(let i=0;i<2;i++){
     if(x[i]<1-1e-10)x[i]+=(i?rate:1)*f[i]/(ref||1+f[i]);
     if(i===1 && levels)x[i]=Math.round(x[i]*levels)/levels;
     if(x[i]>=1-1e-10&&f[i]>=1){
       p[i]++;c[i]++;x[i]--;f[i]-=delta;
     }
   }
   z+=k*Math.log(f[0]/f[1]);
   const u=z>0?0:1;
   if(Math.abs(z)>=1-1e-12 && f[u]>1+fee){f[u]-=1+fee;cost+=fee;z+=u?1:-1;flight=1-u}
   if(Math.abs(f[0]+f[1]+cost+(flight>=0)+delta*(c[0]+c[1])-F-other)>1e-9)throw Error("ledger");
   rows.push({t,pre,f:f.slice(),c:c.slice(),x:x.slice(),p,z,flight});
 }
 return rows;
}
function memory(ref,b,fee,levels=0,k=.5,verbose=false){
 const rows=[.05,.88].map(a=>trial(a,b,4.5,k,10,.25,.5,1.5,fee,levels,ref));
 const t=ref?7:4;
 if(verbose) for(const run of rows)for(const q of run.slice(0,t+2))
   print("beat, pre, renewals, progress, score, flight destination",q.t,q.pre,q.p,q.x.map(r),r(q.z),q.flight);
 return rows.map(run=>{
   let row=run[t-1];
   return [row.f.map(r),row.c,row.flight,r(row.x[1]),run.find(q=>q.p[1])?.t||0];
 });
}
for(const [ref,b] of [[0,.175],[5,.125]]){
 const first=ref?8:5;
 for(const fee of [0,.125,.25,.5]){
   const result=memory(ref,b,fee,0,.5,fee===.125);
   print("ref (0 for saturating), fee, [pools, counts, flight, neighbour progress, first renewal]",ref,fee,result);
   if(fee===.125){
     if(JSON.stringify(result[0].slice(0,3))!==JSON.stringify(result[1].slice(0,3))||
        result[0][4]!==first||result[1][4]!==first+1||result[0][1][1]!==0)
         throw Error("memory match");
   }
 }
 for(const m of [16,32,64,128,256])print("ref, subdivisions, first renewal beats",ref,m,memory(ref,b,.125,m).map(x=>x[4]));
 let diff=[];
 for(let i=0;i<1000;i++){
    const result=memory(ref,(i+.5)/1000,.125);
    if(result[0][4]!==result[1][4])diff.push(i);
 }
 print("ref, first renewal differs out of 1000",ref,diff.length);
 const control=memory(ref,b,.125,0,0);
 if(control[0][4]!==control[1][4])throw Error("uncoupled");
 print("no transfer control",ref,control.map(x=>x[4]));
}
function rhythm(k,rate,F=4.5,delta=.0625,T=60){
 let count=0,lock=0,alt=0,head=0,tail=0,same=0,ships=0,exact=0,close=0,apart=0;
 for(let a=0;a<16;a++)for(let b=0;b<16;b++){
   if(a===b)continue;
   const rows=trial((a+.5)/16,(b+.5)/16,F,k,T,rate,delta);
   const gap=z=>Math.abs(z[0]-z[1]);
   const dist=x=>Math.min(x,1-x);
   const last=rows.slice(-16);
   let seq=last.filter(row=>row.p[0]+row.p[1]);
   let together=seq.filter(row=>row.p[0]===row.p[1]).length;
   if(last.some(row=>row.pre.some(y=>y<1))) throw Error("low");
   if(seq.length&&seq.length===together)lock++;
   if(seq.length>1&&seq.every((row,i)=>row.p[0]!==row.p[1]&&(!i||row.p[0]!==seq[i-1].p[0])))alt++;
   if(rows.every(row=>row.p[0]===row.p[1]))same++;
   if(rows.some(row=>row.flight>=0))ships++;
   let initial=dist(Math.abs(a-b)/16),final=dist(gap(last[15].x));
   head+=initial;tail+=final;
   if(final<1e-9)exact++;
   if(final<initial-1e-9)close++;
   if(final>initial+1e-9)apart++;
   count++;
 }
 print("k,rate,F,debit,beats,N,any transfer,start gap,end gap,closer,farther,equal phase,matched last 16,matched throughout,alternating",k,rate,F,delta,T,count,ships,r(head/count),r(tail/count),close,apart,exact,lock,same,alt);
}
for(const k of [0,.25,2,4,8])for(const rate of [1,.99])rhythm(k,rate,4.5,.0625,48);
for(const k of [0,2])rhythm(k,1,1.0625,1/1024,48);
function print(...values){
  console.log(values.map(v=>typeof v==="object"?JSON.stringify(v):String(v)).join(" "));
}
