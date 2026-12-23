#pragma once
#include <algorithm>
#include <cassert>
#include <array>
#include <random>
#include <vector>
#include <cstdio>
using namespace std;
struct Start{int a,c,b,o,p,ptr,h,da,dc;unsigned seed;};
struct Setup{
    // build: 0 preloaded, 1 collect two halves, 2 order switch, 3 use only fuel
    // work: >0 movements per lane-supplied fuel unit, <0 quarters from each return
    // gate: 0 none, 1 inhibit on right, 2 inhibit on left, 3 always
    int build=1,work=0,gate=0,lag=8,jitter=0,flip=0;
    bool credit=true;
    int service=0; // 1 prefetch on last charge, 2 require fuel before dispatch, 3 both
    int initial=0;
    bool keepActive=false;
};
struct Read{int arrival,ready,side,who,paid=-1;};
struct Draw{int t,who;};
struct Trial{
    vector<Read> logs;
    vector<Draw> draws;
    int install=0,fuel=0,miss=0,moved=0,burden=0,stop=0;
    Trial(Start s,Setup k){
        mt19937 rng(s.seed);
        int x[]={s.a,s.c},d[]={s.da,s.dc},due[]={0,0},pool=5+2*s.h,y=3,bank=128;
        int b=s.b,pos=s.p,pointer=s.ptr;
        int loop=k.build?0:4,side=0,tank=0;
        int start=pool+y+s.da+s.dc+4*bank+loop,held=0,record=0,flight=-1,eta=-1;
        int pay=0,stock=0;tank=k.initial;assert(!tank || k.build==3);
        assert(k.work>=-2 && k.work<=32);
        auto returnSize=[&](int n){
            int take=0;
            if(k.build==1 && loop<4){take=min(n,(4-loop)/2);n-=take;}
            return n*(2+min(0,k.work));
        };
        for(int t=0;;t++){
            assert(t<60000);
            bool inhibit=false;
            if(flight>=0 && t==eta){
                int j=flight;flight=-1;
                if(j<2){
                    assert(y==3 && pay==int(logs.size()));y+=4;
                    int shown=k.build==3?tank%2:(loop==4?side:-1);
                    if(k.build==3){
                        assert(!loop && tank>0 && k.work>0);
                        if(k.work%2==0)assert(shown==(pay+k.initial)%2);
                    }
                    logs.push_back({t,int(b>=108),shown,j});
                    inhibit=shown>=0 && (k.gate==3 || k.gate==2-shown);
                }else if(j==2)pool+=4;
                else if(j<=4)d[j-3]+=4;
                else if(loop==0 && k.build==2){
                    loop=4;side=1;install=pay;
                }else{
                    assert(k.work>0 && tank<=(k.service&1));
                    tank+=k.work;stock++;
                }
            }
            if(t>0){
                if(y<4)pos=(pos+1)%3;
                if(b<108)b+=y;
                if(b>=108 && y>=4 && !inhibit){
                    b-=108;y-=4;record+=2;pay++;
                    logs.back().paid=t;
                    int ret=2;
                    if(k.build==3){tank--;fuel++;}
                    else if(loop<4){
                        if(k.build==1){
                            loop+=2;ret=0;
                            if(loop==4){side=0;install=pay;}
                        }
                    }else{
                        if(k.work>0 && !tank)miss++;
                        else{
                            side=1-side;moved++;
                            if(k.work>0){tank--;fuel++;}
                            if(k.work<0){ret+=k.work;record-=k.work;burden-=k.work;}
                        }
                        if(pay==k.flip)side=1-side;
                    }
                    held+=ret;
                }
                if(pos==0){pool+=held;held=0;}
            }
            for(int i:{s.o,1-s.o}){
                if(x[i]<114)x[i]+=pool;
                if(x[i]>=114 && pool>=4){
                    x[i]-=114;pool-=4;d[i]+=2;record+=2;due[i]++;
                    draws.push_back({t,i});
                }
            }
            if(flight<0){
                int expect=pool+held+returnSize(due[0]+due[1]+(y-3)/4);
                bool want=(k.build==1 ? loop>0 : pay>0) && ((k.build==2 && !loop) || (k.work>0 && tank<=(k.service&1)));
                bool send=!(k.service&2) || loop<4 || tank>(y-3)/4 || !k.work;
                if(k.build==3){
                    want=((k.keepActive ? pay>0 : (tank || y>=4)) || due[0] || due[1]) && tank<=(k.service&1);
                    send=tank>(y-3)/4;
                }
                bool ok[]={send && due[0] && d[0]>=4,send && due[1] && d[1]>=4,
                    bank && (k.credit?expect:pool)<4,bank && due[0] && d[0]<4,bank && due[1] && d[1]<4,bank && want};
                for(int i=0;i<6;i++){
                    int j=(pointer+i)%6;
                    if(!ok[j])continue;
                    pointer=(j+1)%6;flight=j;eta=t+(j<2?33+j:k.lag+(k.jitter && int(rng()%100)<k.jitter));
                    if(j<2){due[j]--;d[j]-=4;}else bank--;
                    break;
                }
            }
            assert(loop+pool+d[0]+d[1]+y+held+4*(bank+(flight>=0)+stock)+record==start);
            assert(record==2*(int(draws.size())+pay)+burden && bank>=0 && y>=3 && min(d[0],d[1])>=0);
            if(k.work>0)assert(tank+fuel==stock*k.work+k.initial);
            if(!bank && flight<0 && pool<4 && y<4 && !held){stop=t;break;}
        }
        assert(pay==int(logs.size()) && (loop==4 || k.build==3));
    }
};
template<class Function> void sample(int n,int prep,Function fn,unsigned seed=613111){
    mt19937 rng(seed);
    for(int i=0;i<n;i++){
        int a=rng()%114,c=rng()%114,b=rng()%108,p=rng()%3,o=rng()%2,ptr=rng()%5;
        unsigned salt=rng();
        for(int h:{0,1})for(int rev:{0,1})for(int mask=0;mask<(prep==1?2:4);mask++){
            int f=prep==2?mask:h?1+mask:0;
            fn(Start{rev?c:a,rev?a:c,b,o^rev,p,ptr,h,f&1?1:3,f&2?1:3,salt});
        }
    }
}
