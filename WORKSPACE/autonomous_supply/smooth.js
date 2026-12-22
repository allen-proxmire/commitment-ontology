// Smooth transfer, whole renewals. Symmetry reduction of a reflecting cubic box.
"use strict";
function field(R,N){
 const L=R+1, nodes=[],index=new Map();
 const key=(i,j,k)=>(i*L+j)*L+k;
 for(let i=0;i<=R;i++)for(let j=0;j<=i;j++)for(let k=0;k<=j;k++){
   index.set(key(i,j,k),nodes.length);nodes.push([i,j,k]);
 }
 const size=nodes.length, links=[],w=[];
 for(const p of nodes){
   const [i,j,k]=p;
   const perm=i===k?1:(i===j||j===k?3:6);
   w.push(perm*2**p.filter(x=>x>0).length);
   for(let m=0;m<3;m++)for(const dir of [-1,1]){
     const q=p.slice();q[m]=Math.abs(q[m]+dir);
     if(q[m]>R)q[m]=R;
     q.sort((a,b)=>b-a);
     links.push(index.get(key(...q)));
   }
 }
 if(w.reduce((s,y)=>s+y,0)!==(2*R+1)**3)throw Error("weights");
 let f=new Float64Array(size).fill(3.5),z=new Float64Array(size),next=new Float64Array(size);
 let x=0,count=0,min=3.5,total=0,lg=0,first=0;
 const r=x=>+x.toFixed(8);
 for(let t=1;t<=N;t++){
   for(let i=0;i<size;i++)z[i]=Math.log(f[i]);
   x+=f[0]/3.5;
   const paid=x>=1-1e-11;
   if(paid){if(f[0]<1)throw Error("short");x--;count++}
   if(t>N/2){total+=f[0]/3.5;lg+=Math.log(f[0]/3.5)}
   let mass=.5*count;
   for(let i=0;i<size;i++){
     let net=0;
     for(let j=6*i;j<6*i+6;j++)net+=z[links[j]]-z[i];
     next[i]=f[i]+.25*net-((i===0&&paid) ? .5 : 0);
     min=Math.min(min,next[i]);
     if(next[i]>3.5+1e-10 || next[i]<1.5)throw Error("comparison");
     mass+=w[i]*next[i];
   }
   if(Math.abs(mass-3.5*(2*R+1)**3)>1e-6)throw Error("mass");
   [f,next]=[next,f];
   if(!first && f[index.get(key(R,0,0))]<3.5-1e-8)first=t;
 }
 print("side, beats, paid, minimum F, boundary change >1e-8, last half mean rate, geometric rate",
    2*R+1,N,count,r(min),first,r(total*2/N),r(Math.exp(lg*2/N)));
}
for(let R of [12,24])field(R,800);
function print(...values){
  console.log(values.map(v=>typeof v==="object"?JSON.stringify(v):String(v)).join(" "));
}
