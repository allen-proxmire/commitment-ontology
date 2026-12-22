// Closed boxes. One centre clock. No loads at the boundaries.
"use strict";
const check = yes => { if (!yes) throw Error("failed check") };
const rnd = a => +a.toFixed(6);
const g = f => f/(1+f);
function box(d,L,beats,k=.25,seed=0,delta=.5,step=4,start=3.5,probe=false,fee=0) {
  const n=L**d, c=(n-1)/2, initial=n*start;
  const f=new Float64Array(n).fill(start), logF=new Float64Array(n);
  let rand=seed;
  const random=()=> (rand=(Math.imul(rand,1664525)+1013904223)>>>0)/4294967296;
  const A=[],B=[],Z=[];
  for(let i=0;i<n;i++) for(let s=1;s<n;s*=L) if(Math.floor(i/s)%L!==L-1){
    A.push(i);B.push(i+s);Z.push(seed?random()-.5:0)
  }
  const E=A.length;
  const w=Array.from(f,(_,i)=>{
    let dist=0;
    for(let s=1;s<n;s*=L)dist+=Math.abs(Math.floor(i/s)%L-(L-1)/2);
    return (1+fee)**(-dist);
  });
  const initialWeight=w.reduce((a,b)=>a+b,0)*start;
  let prev=initialWeight;
  let flights=[], progress=0, paid=0, first=0, denied=0,inward=0,outward=0,events=0;
  let avg=0, gain=0, logAvg=0, active=new Set(), stop=0, hist=[];
  for(let t=0;t<beats*step;t++){
    for(const i of flights) f[i]++;
    flights=[];
    if(t%step===0){
      avg+=f[c];gain+=g(f[c]);logAvg+=Math.log(f[c]);
      if(progress<1-1e-10) progress+=g(f[c]);
      if(progress>=1-1e-10){
        if(f[c]>=1){progress--; f[c]-=delta; paid++}
        else {if(!first) first=t/step+1; denied++}
      }
      if(probe)hist.push([t/step+1,paid,inward,outward,f[c]]);
    }
    let total=paid*delta+events*fee;
    for(let i=0;i<n;i++){
      check(f[i]>0); total+=f[i]; logF[i]=Math.log(f[i]);
    }
    check(total===initial);
    const requests=[];
    for(let i=0;i<E;i++){
      const z=Z[i]+=k/step*(logF[A[i]]-logF[B[i]]);
      if(Math.abs(z)>=1-1e-12) requests.push(i);
    }
    requests.sort((i,j)=>Math.abs(Z[j])-Math.abs(Z[i]) || i-j);
    for(const i of requests){
      const sign=Z[i]>0?1:-1, u=sign>0?A[i]:B[i], v=sign>0?B[i]:A[i];
      if(f[u]<=1+fee) continue;
      f[u]-=1+fee; Z[i]-=sign; flights.push(v); active.add(u); events++;
      if(u===c) outward++;
      if(v===c) inward++;
    }
    if(fee){
      const current=f.reduce((s,q,i)=>s+w[i]*q,0)+flights.reduce((s,i)=>s+w[i],0)+paid*delta;
      check(current<=prev+1e-9);prev=current;
    }
    check(f.reduce((a,b)=>a+b,0)+paid*delta+events*fee+flights.length===initial);
    check(start+inward-outward*(1+fee)-paid*delta===f[c]+flights.filter(v=>v===c).length);
    if(!fee && paid*delta===initial-.5*n){stop=1+Math.floor(t/step);break}
  }
  const N=stop||beats;
  if(probe)print("selected beats, paid, inbound, outbound, F after clock",hist.filter(q=>[1,8,9,14,16,17,100,300,600].includes(q[0])));
  return {d,L,beats:N,k,seed,paid,first,denied,inward,outward,events,donors:active.size,
    fee,cost:events*fee,ceiling:fee?Math.floor(initialWeight/delta):Math.floor((initial-.5*n)/delta),avg:rnd(avg/N),geo:rnd(Math.exp(logAvg/N)),
    gain:rnd(gain/N),smooth:rnd(g(avg/N)),stop};
}

for(const [d,L] of [[1,125],[2,11],[3,5]]) for(const steps of [1,4]){
  const result=box(d,L,600,.25,0,.5,steps,3.5,d===3&&steps===4);
  print("substeps",steps,result);
  if(d===3 && steps===4) check(result.paid===404 && result.inward-result.outward===200);
}
for(const steps of [1,4]){
 const result=box(3,5,4000,.25,0,.5,steps);
 check(result.stop && result.paid===750);print("exhaustion, substeps",steps,result);
}
const off=box(3,5,600,0);
check(off.paid===6);print("no transfer",off);
for(const k of [.125,.25,.5]){
 const arr=[];
 for(let s=1;s<=12;s++)arr.push(box(3,5,600,k,s).paid);
 print("k, staggered initial scores, 600 beats",k,arr);
}

for(const fee of [1/64,1/16,1/8,1/2]){
 print("paid hops, finite box",box(3,5,600,.25,0,.5,4,3.5,false,fee));
 print("infinite cubic upper bound, fee, renewals",fee,7*(1+2/fee)**3);
}
function print(...values){
  console.log(values.map(v=>typeof v==="object"?JSON.stringify(v):String(v)).join(" "));
}
