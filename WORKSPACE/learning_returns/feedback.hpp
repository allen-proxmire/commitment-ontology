#pragma once
#include "../equal_feeds/units.hpp"
#include <vector>
// Events on the main route A=0, B=1 and on a single outstanding side trip to B.
// The two parts of a B-A transit use the same speed. Only one main visit can stop at C.
enum Kind{A,B,PASS,OFFER,REPLY};
struct Event{int k;double t,left;};
struct Outcome{
    int used=0,steps=0,first=0,records=0;
    double elapsed=0,residence=0;
};
struct World{
    Site a[3];RNG traffic[2],offers;
    int units,physical,cost;
    double d,p,jit,t=0;
    Event e[8]; int m=0;
    int resident[2]={-1,-1},charges=0;
    bool delayed=false,limited=false,prompt=false,stopped=false,launched=false,received=false,broken=false;
    double remaining=0,launchTime=0,atB=0,nextPrompt,origin;
    int initial,branch=0;
    Outcome out;
    World(int seed,int mainUnits,int touch,double fraction,int debit=2,double length=.8,double noise=.2):
        traffic{RNG(seed+113317),RNG(seed+341197)},offers(seed+614137),
        units(mainUnits),physical(touch),cost(debit),d(length),p(fraction),jit(noise){
        RNG r(seed);
        for(auto &s:a){s.x=r.u();s.s=1+.03*r.sym();}
        a[2].f+=2*U; // One spare to send and one whole left for the local clock.
        initial=3*776+(units+2)*U;
        nextPrompt=4+6*r.u();
        for(int i=0;i<units;i++){
            // Initial partial trips reach their destination before C is armed.
            double dt=d*(1+jit*r.sym())*r.u();
            add(int(r.u()<.5),dt);
        }
    }
    void add(int k,double due,double left=0){
        assert(m<8 && due>=t-eps);
        e[m++]={k,due,left};
    }
    void pay(int i){
        assert(a[i].f>=U);
        if(a[i].f%U<cost){limited=true;return;}
        a[i].f-=cost;a[i].x=0;a[i].n++;
    }
    void dispatch(int i,int kind){
        assert(a[i].f>=U);a[i].f-=U;
        if(kind==OFFER){
            out.residence=t-atB;
            add(REPLY,t+p*d*(1+jit*offers.sym()));
        }else{
            double dt=d*(1+jit*traffic[i].sym());
            if(i==A)add(B,t+dt);
            else add(PASS,t+p*dt,(1-p)*dt);
        }
    }
    void debit(){if(a[2].f%U<cost){limited=true;return;}a[2].f-=cost;charges++;assert(a[2].f>=U);}
    double phase()const{return 8*a[2].n+floor(8*a[2].x);}
    void send(){
        assert(!launched && !stopped);
        launched=true;prompt=false;
        debit();if(limited)return;assert(a[2].f>=2*U);a[2].f-=U;
        origin=phase();launchTime=t;
        add(OFFER,t+p*d*(1+jit*offers.sym()));
    }
    void atSite(int k){
        int i=k==OFFER?B:k;
        Site& b=a[i];
        if(k==OFFER){out.used=resident[i]<0;atB=t;}
        b.f+=U;
        if(resident[i]>=0)dispatch(i,k);
        else if(b.x>=1-eps){pay(i);if(limited)return;dispatch(i,k);}
        else resident[i]=k;
    }
    void renew(int i){
        pay(i);if(limited)return;
        if(i!=2){
            assert(resident[i]>=0);
            dispatch(i,resident[i]);resident[i]=-1;
        }else if(stopped){
            // Physically receive a whole, renew, then forward a whole toward A.
            assert(prompt);stopped=false;a[2].f-=U;add(A,t+remaining);
            if(!branch)send();
        }else if(delayed){
            delayed=false;
            if(!branch)send();
        }else if(prompt)send();
    }
    void handle(Event x){
        if(x.k==REPLY){
            received=true;
            out.steps=int(phase()-origin);
            if(out.first<0)out.first=out.steps;
            out.elapsed=t-launchTime;
            a[2].f+=U;
            debit(); // charge one additional debit for registering the response
            out.records=a[2].n+charges;
        }else if(x.k==PASS){
            if(launched && out.first<0)out.first=int(phase()-origin);
            if(!prompt && !launched && t>=nextPrompt){
                prompt=true;
                if(physical==1){
                    stopped=true;a[2].f+=U;remaining=x.left;
                    return;
                }
                if(physical==2)delayed=true;
                else if(!branch)send();
            }
            add(A,t+x.left);
        }else atSite(x.k);
    }
    void audit(){
        int balance=m*U+charges*cost,mainCount=0,side=0;
        for(auto& s:a)balance+=s.f+cost*s.n;
        assert(balance==initial);
        for(int k=0;k<m;k++)if(e[k].k<=PASS)mainCount++;else side++;
        int r=int(resident[0]>=0)+int(resident[1]>=0);
        assert(mainCount+r-int(resident[1]==OFFER)+int(stopped)==units);
        assert(side+int(resident[1]==OFFER)==int(launched&&!received));
        if(!mainCount)broken=true;
        for(int i=0;i<2;i++)assert((a[i].f>=U)==(resident[i]>=0));
    }
    Outcome attempt(int action){
        branch=action;launched=received=false;out={};out.first=-1;
        while(!received&&!broken){
            int k=0;assert(m>0);
            for(int j=1;j<m;j++)if(e[j].t<e[k].t)k=j;
            int due=-1;double when=e[k].t;
            for(int i=0;i<3;i++)if(a[i].f>=U){
                double w=t+(1-a[i].x)/a[i].rate();
                if(w<when){when=w;due=i;}
            }
            assert(when>=t-eps);
            for(auto& s:a)s.move(when-t);
            t=when;
            if(due>=0)renew(due);
            else{Event z=e[k];e[k]=e[--m];handle(z);}
            if(limited)return out;
            audit();
        }
        if(!broken){assert(out.steps>=0&&out.steps<64);assert(out.residence>=0);}
        return out;
    }
};
