#pragma once
#include "../equal_feeds/units.hpp"
// A=0, B=1, C=2. B always sends toward C. A and C send to B on the same approach.
// Arrival numbers are for scoring and the explicit first-offer intervention only.
struct Trip{int to;double time,tail;int number;};
struct Path{
    Site a[3];Trip v[7];int m=0;
    RNG g[3],coin;
    double t=0,p,d,jitter,arm;
    int bills=0,issued=0,seen=0,hits=0,filled=0,choices=0;
    int cost,rule,forceAt=-1,forceValue=0;
    int cell[32]{},action[32]{},ok[32]{},use[32]{},source[32]{},origin[2]{};
    bool erase=false,broke=false,limited=false,reflectFirst=false;
    double firstArrival=INF,firstRefill=INF,secondTime=INF,firstOut=INF;
    double stored=0;int atFill=-1,atSecond=-1;int script[32]{};
    Path(int seed,double position,int policy,int debit=32,double length=.8,double noise=.2):
        g{RNG(seed+172009),RNG(seed+317371),RNG(seed+496307)},coin(seed+773351),
        p(position),d(length),jitter(noise),cost(debit),rule(policy){
        RNG r(seed);
        for(auto& s:a){s.x=r.u();s.s=1+.03*r.sym();}
        a[2].f+=2*U;
        arm=4+6*r.u();
        for(int i=0;i<4;i++){
            double dt=d*(1+jitter*r.sym())*r.u();
            add(int(r.u()<.5),dt);
        }
    }
    void add(int to,double dt,double tail=0,int n=0){
        assert(m<7 && dt>0);
        v[m++]={to,t+dt,tail,erase?0:n};
    }
    bool charge(int i,bool renewal){
        auto& s=a[i];
        if(s.f%U<cost){limited=true;return false;}
        s.f-=cost;
        if(renewal){s.x=0;s.n++;}else bills++;
        return true;
    }
    void leave(int i,int n){
        auto& s=a[i];
        assert(s.f>=U);s.f-=U;
        double full=d*(1+jitter*g[i].sym());
        if(i==0)add(1,full);
        if(i==1){if(n==1)firstOut=t+p*full;add(2,p*full,(1-p)*full,n);}
        if(i==2)add(1,p*full,0,n);
    }
    void offer(double tail){
        if(!charge(2,false))return;
        assert(a[2].f>=3*U);
        a[2].f-=U;add(0,tail);
        leave(2,++issued);
    }
    bool wait(int bin){
        if(rule==256)return coin.u()<.5;
        if(rule==257)return coin.u()<.75;
        return (rule>>bin)&1;
    }
    void renew(int i){
        if(!charge(i,true))return;
        if(i!=2){leave(i,origin[i]);origin[i]=0;}
        else if(a[2].f>=3*U)offer(stored);
    }
    void reach(Trip e){
        int i=e.to;
        auto& s=a[i];
        int wholes=s.f/U;
        s.f+=U;
        if(i==2){
            if(t<arm||wholes==3){s.f-=U;add(0,e.tail);return;}
            if(wholes==1){
                if(!charge(2,false))return;
                filled++;if(filled==1){atFill=min(7,int(8*s.x));firstRefill=t;}source[filled]=e.number==filled;
                return;
            }
            assert(wholes==2);
            int j=++choices;assert(j>0&&j<32);
            cell[j]=min(7,int(8*s.x));
            if(j==2){atSecond=(a[1].f<U);secondTime=t;}
            action[j]=rule==258?script[j]:(j==forceAt?forceValue:wait(cell[j]));
            if(action[j])stored=e.tail;
            else offer(e.tail);
            return;
        }
        if(e.number){
            assert(i==1);
            seen++;ok[e.number]=1;
            use[e.number]=!wholes;hits+=!wholes;
            if(e.number==1){
                firstArrival=t;
                if(reflectFirst){leave(i,e.number);return;}
            }
        }
        if(wholes)leave(i,e.number);
        else{
            origin[i]=e.number;
            if(s.x>=1-eps)renew(i);
        }
    }
    void simulate(double duration=5){
        double end=arm+duration;
        while(!limited&&!broke){
            int k=0;for(int j=1;j<m;j++)if(v[j].time<v[k].time)k=j;
            int due=-1;double when=v[k].time;
            for(int i=0;i<3;i++)if(a[i].f>=U){
                double next=t+(1-a[i].x)/a[i].rate();
                if(next<when){due=i;when=next;}
            }
            if(when>end)break;
            for(auto& s:a)s.move(when-t);
            t=when;
            if(due>=0)renew(due);
            else{Trip event=v[k];v[k]=v[--m];reach(event);}
            if(limited)break;
            int total=m*U+cost*bills;
            for(auto& s:a)total+=s.f+cost*s.n;
            assert(total==3*776+6*U);
            assert(a[0].f<2*U&&a[1].f<2*U&&a[2].f>=U&&a[2].f<4*U);
            assert(m>0);
            broke=m==0;
        }
    }
};
