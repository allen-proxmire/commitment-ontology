#include "opening.hpp"
// Paid hub and ordinary leaves. A unit stays on its own link throughout.
// Use the same per-direction travel draws in order in the two copies.
struct Event{int src,dst;double t;};
struct Star{
    Site a[17];
    int held[17],seq[17][2]{},m=0,n,units;
    double now=0,d;
    Event q[65];double (*draw)[2][64];
    Star(int count,int number,double length,int seed,double (*tape)[2][64]):
        n(count),units(number),d(length),draw(tape){
        RNG rng(seed);
        for(int i=0;i<=n;i++){
            held[i]=-1;a[i].s=1+.03*rng.sym();a[i].x=rng.u();
            if(i==0)continue;
            for(int k=0;k<units;k++){
                int u=rng.u()<.5?0:i;
                q[m++]={u,i-u,d*(1+.2*rng.sym())*rng.u()};
            }
            for(auto& dir:draw[i])for(auto& dt:dir)dt=d*(1+.2*rng.sym());
        }
    }
    void send(int i,int j){
        int link=i+j,dir=i==0;
        int ix=seq[link][dir]++;
        assert(ix<64&&m<65&&a[i].f>=U);
        a[i].f-=U;q[m++]={i,j,now+draw[link][dir][ix]};
    }
    void renew(int i){
        assert(held[i]>=0&&a[i].f%U>=32);
        a[i].f-=32;a[i].x=0;a[i].n++;
        send(i,held[i]);held[i]=-1;
    }
    void take(int i,int j,bool reflect=false){
        a[i].f+=U;
        if(held[i]>=0||reflect)send(i,j);
        else{
            held[i]=j;
            if(a[i].x>=1-eps)renew(i);
        }
    }
    void check()const{
        int whole=m,total=m*U;
        for(int i=0;i<=n;i++){
            assert(a[i].f/U==int(held[i]>=0));
            whole+=held[i]>=0;total+=a[i].f+32*a[i].n;
        }
        assert(whole==units*n&&total==(n+1)*776+n*units*U);
    }
    // Pause just before the next target arrival (leaf 1 to hub).
    // In forecast mode suppress all future departures from the hub. They
    // cannot feed back to it within the minimum two-leg transit time.
    bool next(double from,double until,vector<double>& rivals,bool forecast=false){
        while(true){
            int k=-1,due=-1;double t=INF;
            for(int j=0;j<m;j++)if(q[j].t<t){k=j;t=q[j].t;}
            for(int i=forecast?1:0;i<=n;i++)if(held[i]>=0){
                double r=now+(1-a[i].x)/a[i].rate();
                if(r<t){t=r;due=i;}
            }
            if(t>=until)return false;
            for(int i=0;i<=n;i++)a[i].move(t-now);
            now=t;
            if(due>=0)renew(due);
            else{
                auto e=q[k];q[k]=q[--m];
                if(e.dst==0&&t>=from){
                    if(e.src==1)return true;
                    rivals.push_back(t-from);
                    if(forecast)continue;
                }
                take(e.dst,e.src);
            }
            if(!forecast)check();
        }
    }
};
#ifndef PROBE
int main(){
    puts("seed rivals units d N first_open normal reflect gained lost both neither shifted forecast helped_forecast in_flight helped_in_flight errors same_wins same_losses");
    for(int seed:{150210000,152630000,173850000,175820000})for(int n:{2,3,4,5,6,9,12,16})for(int units:{1,2,3,4,6}){
        if(seed<170000000){if(n==4||n==6||n==12||units>3)continue;}
        else if(units*n!=12)continue;
        int sameWins=0,sameLosses=0;int N=4000,empty=0,nat=0,ref=0,win=0,loss=0,shift=0,covered=0,yes=0,air=0,airyes=0,errors=0;
        double d=.4;
        for(int id=seed;id<seed+N;id++){
            double tape[17][2][64];
            Star s(n,units,d,id,tape);
            vector<double> ignore;
            bool found=s.next(4,10,ignore);assert(found);
            double t=s.now;
            bool open=s.held[0]<0;empty+=open;
            bool pred=false,eligible=false,known=false;
            Star future=s;
            vector<double> arrivals;
            if(open&&future.next(t,t+1.6*d,arrivals,true)){
                Window w(s.a[0]);
                double h=future.now-t;
                if(h<w.horizon){
                    eligible=true;pred=w.helps(arrivals,h);known=h<.8*d;
                }
            }
            Star r=s;
            s.take(0,1);r.take(0,1,true);
            s.check();r.check();
            vector<double> u,v;
            bool x=s.next(t,14,u),y=r.next(t,14,v);
            assert(x&&y);
            bool a=s.held[0]<0,b=r.held[0]<0;
            nat+=a;ref+=b;win+=a&&!b;loss+=!a&&b;shift+=abs(s.now-r.now)>1e-9;
            if(abs(s.now-r.now)<1e-9){sameWins+=a&&!b;sameLosses+=!a&&b;}
            if(!open)assert(a==b);
            if(eligible){
                assert(abs(s.now-future.now)<1e-9&&abs(r.now-future.now)<1e-9);
                assert(u.size()==v.size()&&u.size()==arrivals.size());
                for(size_t j=0;j<u.size();j++){
                    assert(abs(u[j]-arrivals[j])<1e-9&&abs(v[j]-arrivals[j])<1e-9);
                }
                ++covered;yes+=pred;air+=known;airyes+=known&&pred;
                errors+=pred!=(a&&!b);
            }
        }
        printf("%d %d %d %.2f %d %d %d %d %d %d %d %d %d %d %d %d %d %d %d %d\n",seed,n-1,units,d,N,empty,nat,ref,win,loss,nat-win,N-ref-win,shift,covered,yes,air,airyes,errors,sameWins,sameLosses);
        assert(!errors);
    }
}
#endif
