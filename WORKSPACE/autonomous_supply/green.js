// G at the origin for the 3D cubic lattice. Monotone cell brackets plus
// the octant of a ball covering the singular cell. Floating point estimates.
"use strict";
function green(n){
 const a=Array.from({length:n+1},(_,i)=>4*Math.sin(Math.PI*i/(2*n))**2);
 let lo=0,hi=0,mid=0;
 const b=Array.from({length:n},(_,i)=>4*Math.sin(Math.PI*(i+.5)/(2*n))**2);
 for(let i=0;i<n;i++) for(let j=0;j<n;j++) for(let h=0;h<n;h++){
   if(i+j+h>0)hi+=1/(a[i]+a[j]+a[h]);
   lo+=1/(a[i+1]+a[j+1]+a[h+1]);
   mid+=1/(b[i]+b[j]+b[h]);
 }
 hi=hi/n**3+Math.PI*Math.sqrt(3)/(8*n);
 lo/=n**3; mid/=n**3;
 if(!(lo<mid && mid<hi && hi<.4))throw Error("bounds");
 const r=x=>+x.toFixed(8);
 print("subdivisions, lower, midpoint, upper, min stock via upper",n,r(lo),r(mid),r(hi),r(3.5*Math.exp(-2*hi)));
}
function certify(n=32){
 // sin(pi*x/2) >= sin(1.5*x) >= 1.5*x - 9*x^3/16, 0<=x<=1
 const b=BigInt(n);
 const low=i=>{const j=BigInt(i);return (24n*j*b*b-9n*j**3n)**2n};
 const scale=1000000000n;
 let total=0n;
 for(let i=0;i<n;i++) for(let j=0;j<n;j++) for(let h=0;h<n;h++){
    if(i+j+h===0)continue;
    const den=low(i)+low(j)+low(h);
    total+=(scale*64n*b**3n+den-1n)/den;
 }
 // first octant estimate pi*sqrt(3)/(8*n) < 1/n
 total+=(scale+b-1n)/b;
 print("certified upper billionths",n,String(total));
 if(total>=400000000n) throw Error("upper too high");
}
for(const n of [16,32,64,128])green(n);
certify(32);certify(64);
function print(...values){
  console.log(values.map(v=>typeof v==="object"?JSON.stringify(v):String(v)).join(" "));
}
