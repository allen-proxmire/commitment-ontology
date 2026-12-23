#pragma once
#include "../paid_switch/model.hpp"
#include <cstdint>
#include <cmath>
struct Receiver{int b,pos,ptr,tank;};
struct Options{
    int reserve=128, threshold=114,gate=0,swapAfter=-1,delay=8;
    int mode=0; // 0 punctual, 1 projected repeat, 2 fresh repeat
    int fee=0;   // eighths of a reserve unit per rejected check
    int fastOrder=0;
    int idle=0;
    bool strict=false;
};
struct Link{
    Receiver z;
    vector<Read> logs;
    vector<array<int,2>> local;
    vector<Draw> draws;
    vector<array<int,5>> gaps; // starts after n payments, beats, old tank, new tank, reserve left at onset
    int idlespent=0;
    int end=0,stranded=0,record=0,shipments=0,refills=0,failed=0,stopped=0,billed=0;
    template<class Retry>
    Link(Start s,Receiver old,Options k,Retry reject){
        int x[]={s.a,s.c},d[]={s.da,s.dc},due[]={0,0},pool=5+2*s.h,y=3,bank=8*k.reserve;
        int b=old.b,pos=old.pos,pointer=old.ptr,tank=old.tank;
        int start=2*(pool+y+d[0]+d[1])+bank+tank,held=0,flight=-1,eta=-1,mark=0;
        int pay=0,attempt=0;
        int rest=0,residual=0,stockAt=0;
        for(int t=0;;t++){
            assert(t<1000000);
            bool inhibit=false;
            if(flight>=0 && t==eta){
                int j=flight;
                if(j<2 && k.mode && reject(j,shipments,++attempt)){
                    failed++;
                    if(bank<k.fee || attempt>=512){
                        stopped=1;
                        // The undelivered unit remains stock at the sending end.
                        flight=-1;d[j]+=4;due[j]++;
                    }else{bank-=k.fee;billed+=k.fee;eta=t+33+j;}
                }else{
                    flight=-1;
                    if(j<2){
                        assert(y==3 && pay==int(logs.size()) && tank>0);
                        y+=4;
                        int shown=tank%2 ^ mark;
                        if(k.gate==4)shown=mark;
                        logs.push_back({t,int(b>=108),shown,j});
                        local.push_back({tank,pos});
                        inhibit=k.gate==3 || k.gate==2-shown;
                    }else if(j==2)pool+=4;
                    else if(j<=4)d[j-3]+=4;
                    else{assert(tank<=1);tank+=8;refills++;}
                }
            }
            if(t>0 && !stopped){
                if(y<4)pos=(pos+1)%3;
                if(b<108)b+=y;
                if(b>=108 && y>=4 && !inhibit){
                    b-=108;y-=4;record+=4;pay++;tank--;logs.back().paid=t;
                    if(pay==k.swapAfter)mark^=1;
                    held+=2;
                }
                if(pos==0){pool+=held;held=0;}
            }
            if(!stopped){
                int first=s.o;
                if(k.fastOrder==1)first^=t%2;
                if(k.fastOrder==2)first^=pos==0;
                if(k.fastOrder==3){
                    uint32_t hash=uint32_t(t)+s.seed;
                    hash=(hash^(hash>>16))*0x7feb352dU;
                    hash=(hash^(hash>>15))*0x846ca68bU;
                    first^=(hash^(hash>>16))&1;
                }
                if(k.fastOrder==4)first^=(t/3)%2;
                for(int i:{first,1-first}){
                    if(x[i]<k.threshold)x[i]+=pool;
                    if(x[i]>=k.threshold && pool>=4){
                        x[i]-=k.threshold;pool-=4;d[i]+=2;record+=4;due[i]++;
                        draws.push_back({t,i});
                    }
                }
                if(flight<0){
                    int expect=pool+held+2*(due[0]+due[1]+(y-3)/4);
                    bool want=(tank || y>=4 || due[0] || due[1]) && tank<=1;
                    bool send=tank>(y-3)/4;
                    bool ok[]={send && due[0] && d[0]>=4,send && due[1] && d[1]>=4,
                          bank>=8 && expect<4,bank>=8 && due[0] && d[0]<4,bank>=8 && due[1] && d[1]<4,bank>=8 && want};
                    for(int i=0;i<6;i++){
                        int j=(pointer+i)%6;
                        if(!ok[j])continue;
                        pointer=(j+1)%6;flight=j;eta=t+(j<2?33+j:k.delay);
                        if(j<2){due[j]--;d[j]-=4;shipments++;attempt=0;}else bank-=8;
                        break;
                    }
                }
            }
            bool quiet=!due[0] && !due[1] && y==3 && !held && (flight<0 || (flight>=2 && flight<5));
            if(k.strict)quiet=quiet && flight<0;
            if(quiet && ((k.idle<0 && !(bank<8 && flight<0 && pool<4 && y<4 && !held)) || (pay>0 && bank>=8))){
                if(!rest){residual=tank;stockAt=bank;}
                rest++;
                if((k.idle<0 && tank%2) || (k.idle>0 && rest%k.idle==0 && tank>0)){tank--;idlespent++;}
            }else if(rest){
                if(bank>=8)gaps.push_back({pay,rest,residual,tank,stockAt});
                rest=0;
            }
            assert(2*(pool+d[0]+d[1]+y+held)+bank+8*(flight>=0)+record+billed+tank+pay+idlespent==start);
            assert(tank+pay+idlespent==old.tank+8*refills && tank>=0);
            if(stopped || (bank<8 && flight<0 && pool<4 && y<4 && !held)){
                end=t;stranded=due[0]+due[1];break;
            }
        }
        z={b,pos,pointer,tank};
        assert(pay==int(logs.size()) && y==3);
    }
    Link(Start s,Receiver old,Options k):Link(s,old,k,[](int,int,int){return false;}){assert(!k.mode);}
    double score(int truth,int left=32,int stop=80,bool adjust=false)const{
        assert(int(logs.size())>=stop);int correct=0;
        for(int j=left;j<stop;j++)correct+=((logs[j].ready==logs[j].side)^adjust)==truth;
        return double(correct)/(stop-left);
    }
};
