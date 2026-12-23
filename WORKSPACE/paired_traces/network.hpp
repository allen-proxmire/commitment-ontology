#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
using namespace std;
// Local edge slots are bookkeeping for the experiment. Updates never ask who was connected.
constexpr int M=8, endBeat=64, warm=48;
inline uint64_t mix(uint64_t x){
    x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;
    return x^(x>>31);
}
struct Leg{int a,b,d;}; // moving from a to b
struct Net{
    Leg edge[M]{};
    int n=0,m=0,h,gain,spent=0,funds[M]{},busy[M]{},due[M][17]{};
    uint64_t key;
    unsigned draw(int t,int i)const{return mix(key+uint64_t(t+128)*64+i)>>32;}
    void add(int a,int b){if(draw(-warm-1,n)&1)swap(a,b);edge[n++]={a,b,1};}
    Net(int seed,int len,int pairs,int hold,int gain_pct):h(hold),gain(gain_pct),key(mix(seed)){
        // star with 0 and 6 as receivers, 4 and 5 as tips, or the previous long fork
        if(len==2){add(0,3);if(pairs==2)add(6,3);}
        else {add(0,1);add(1,2);add(2,3);if(pairs==2)add(6,1);}
        add(3,4);add(3,5);
        m=n;
        if(pairs>=1)add(0,4);
        if(pairs==2)add(6,5);
        fill(funds,funds+M,endBeat);
    }
    // One draw per arrival locks one local portion, up to the pool size.
    // A return trip is one or two beats. No operating funds spent on ordinary reversals.
    void advance(int t,bool change){step(t,change,[](int,int,int,int,int){return true;});}
    template<class Filter> void step(int t,bool change,Filter allow){
        int idx=(t+128)%h,k[M]{},list[M][M];
        for(int j=0;j<M;j++){busy[j]-=due[j][idx];due[j][idx]=0;}
        for(int j=0;j<n;j++)if(!--edge[j].d){
            auto& l=edge[j];swap(l.a,l.b);int u=l.a;
            list[u][k[u]++]=j;
        }
        for(int u=0;u<M;u++)if(k[u]){
            due[u][idx]=min(k[u],h-busy[u]);
            busy[u]+=due[u][idx];assert(busy[u]>=0 && busy[u]<=h);
            if(change && k[u]>=2 && funds[u]){
                int a=draw(t,16+2*u)%k[u],b=(a+1+draw(t,17+2*u)%(k[u]-1))%k[u];
                if(!allow(u,list[u][a],list[u][b],edge[list[u][a]].b,edge[list[u][b]].b))continue;
                edge[list[u][b]].a=edge[list[u][a]].b;
                funds[u]--;spent++;
            }
        }
        for(int j=0;j<n;j++)if(!edge[j].d){
            auto& l=edge[j];
            int risk=10*h+gain*busy[l.a];
            l.d=1+(int(draw(t,j)%(100*h))<risk);
        }
    }
    void prep(){
        for(int t=1-warm;t<=0;t++)advance(t,false);
        while(n>m)edge[--n]={}; // withdrawn units go to an inert bank
    }
    void clearholds(){for(int u=0;u<M;u++){busy[u]=0;fill(due[u],due[u]+17,0);}}
    void check() const{
        int f[M],r=spent;
        for(int i=0;i<M;i++){
            f[i]=i;r+=funds[i];int sum=0;
            for(int j=0;j<h;j++)sum+=due[i][j];
            assert(busy[i]==sum && funds[i]>=0);
        }
        assert(r==endBeat*M && n==m);
        for(int j=0;j<m;j++){
            auto [x,y,d]=edge[j];int a=f[x],b=f[y];assert(a!=b && d>0 && d<=2);
            for(int& z:f)if(z==a)z=b;
        }
        assert(f[0]==f[4] && f[0]==f[5]);
    }
    int direct(int u=0)const{
        int b=0;
        for(int j=0;j<m;j++){
            auto l=edge[j];
            if(l.a==u)b|=1<<l.b;
            if(l.b==u)b|=1<<l.a;
        }
        return b;
    }
};
