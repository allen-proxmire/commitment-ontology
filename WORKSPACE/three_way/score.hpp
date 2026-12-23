#pragma once
#include "net.hpp"
inline double shift(const World& a,const World& b,int i){
    return b.a[i].n-a.a[i].n+b.a[i].x-a.a[i].x;
}
inline double error(const World& a,const World& b){
    double e=0;
    for(int i=1;i<=a.p->sides();i++)
        e=max(e,abs(shift(a,b,i-1)-shift(a,b,i%a.p->N)));
    return e;
}
inline void kick(World& b){
    auto& x=b.a[b.p->N/2].x;
    x+=x>=.5?-.5:.5;
}
inline int pays(const World& w){
    int k=0;for(int j=0;j<w.p->N;j++)k+=w.a[j].n;
    return k;
}
