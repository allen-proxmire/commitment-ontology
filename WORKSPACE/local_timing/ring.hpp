#pragma once
#define COHORT
#include "../learning_returns/neighbours.cpp"
struct Run:Trace{
    int stays=0,brief=0,exact=0,both=0,discharged=0,after=0;
    double lag=0;
    vector<double> release[L][2],wait[L][2];
};
// change 0 intact, 1 cut, 2 intact with end speed capped, 3 cut and speed adjusted,
// 4 passive local loops at the exposed ends. deadline 0 joint, 1 own forecast,
// 2 random hold from donor, 3 forecast with scatter, 4 forecast biased.
Run runGroup(int seed,double d,int change,int deadline,double adjustment=1,const Run* donor=nullptr){
    Run h;
    RNG r(seed),aux(seed+634731),scatter(seed+913543);
    Site a[L];Flight v[3*L];int m=0,reserve=0;
    double due[L][L],time=0,at[L][L]{};
    for(auto& row:due)for(double &x:row)x=INF;
    for(int i=0;i<L;i++){
        a[i].x=r.u();a[i].s=1+.03*r.sym();
        for(int j=0;j<3;j++){
            int u=i,w=(i+1)%L;if(r.u()<.5)swap(u,w);
            v[m++]={u,w,d*(1+.2*r.sym())*r.u()};
        }
    }
    vector<mt19937_64> g;
    for(int i=0;i<2*L;i++)g.emplace_back(r.g());
    const int debit=32;
    bool changed=false;
    auto rate=[&](int i){
        Site s=a[i];
        if(changed&&(i==1||i==5)){
            if(change==2&&s.f>=2*U)s.f-=U;
            if(change==3)s.s*=adjustment;
        }
        return s.rate();
    };
    auto send=[&](int u,int w){
        assert(a[u].f>=U && m<3*L);a[u].f-=U;
        int side=int((u+1)%L==w),q=2*u+side;
        if(changed&&change==4&&w==0){
            double dt=d*(2+.2*aux.sym()+.2*aux.sym());
            v[m++]={0,u,time+dt};
        }else v[m++]={u,w,time+d*(.8+.4*((g[q]()>>11)*0x1p-53))};
    };
    auto release=[&](int i,int w){
        int b=int((i+1)%L==w);
        h.release[i][b].push_back(time);
        h.wait[i][b].push_back(time-at[i][w]);
        h.discharged++;
        due[i][w]=INF;send(i,w);
    };
    while(time<15){
        int k=0;
        for(int j=1;j<m;j++)if(v[j].eta<v[k].eta)k=j;
        double t=v[k].eta;int pay=-1,u=-1,w=-1;
        for(int i=0;i<L;i++)if(a[i].f>=U){
            double next=time+(1-a[i].x)/rate(i);
            if(next<t){pay=i;t=next;}
        }
        if(deadline)for(int i=0;i<L;i++)for(int j:{(i+1)%L,(i+L-1)%L})
            if(due[i][j]<t-eps){t=due[i][j];u=i;w=j;pay=-1;}
        bool intervention=!changed&&t>=7.5;
        if(intervention)t=7.5;
        if(t>15)break;
        assert(t>=time-eps);
        for(int i=0;i<L;i++)a[i].x=min(1.,a[i].x+max(0.,t-time)*rate(i));
        time=t;
        if(intervention){
            changed=true;
            if(change==1||change==3||change==4){
                for(int j=0;j<m;)if(!v[j].u||!v[j].w){reserve+=U;v[j]=v[--m];}else j++;
                for(int i=0;i<L;i++)for(int j=0;j<L;j++)if((!i||!j)&&due[i][j]<INF){
                    reserve+=U;a[i].f-=U;due[i][j]=INF;
                }
                assert(reserve==6*U);
                if(change==4)for(int i:{1,5})for(int j=0;j<3;j++){
                    reserve-=U;v[m++]={0,i,time+d*(2+.2*aux.sym()+.2*aux.sym())*aux.u()};
                }
            }
        }else if(u>=0)release(u,w);
        else{
            if(pay<0){
                int i=v[k].w,j=v[k].u;v[k]=v[--m];
                a[i].f+=U;
                if(due[i][j]<INF)send(i,j);
                else{
                    at[i][j]=time;h.stays++;
                    double forecast=(1-a[i].x)/rate(i);
                    if(deadline==2){
                        const auto& waits=donor->wait[i][(i+1)%L==j];
                        assert(!waits.empty());forecast=waits[scatter.g()%waits.size()];
                    }else if(deadline==3)forecast*=1+adjustment*scatter.sym();
                    else if(deadline==4)forecast*=adjustment;
                    due[i][j]=deadline?time+forecast:INF/2;
                    if(a[i].x>=1-eps)pay=i;
                }
            }
            if(pay>=0){
                auto& s=a[pay];assert(s.f%U>=debit);
                h.paid++;s.n++;s.x=0;s.f-=debit;
                h.pay[pay].push_back(time);
                if(!deadline)for(int j=0;j<L;j++)if(due[pay][j]<INF)release(pay,j);
            }
        }
        int sum=h.paid*debit+reserve+m*U;
        for(int i=0;i<L;i++){
            assert(a[i].f/U==int(due[i][(i+1)%L]<INF)+int(due[i][(i+L-1)%L]<INF));
            sum+=a[i].f;
        }
        assert(sum==L*(776+3*U));
    }
    // Closest release on either side of each payment, constrained to its own cycle bin.
    for(int i=0;i<L;i++)for(size_t j=1;j+1<h.pay[i].size();j++){
        auto& times=h.pay[i];double t=times[j];
        if(t<9||t>=14)continue;
        h.after++;double best[2]={INF,INF};
        for(int b=0;b<2;b++)for(double x:h.release[i][b])
            if(2*x>=times[j-1]+t&&2*x<t+times[j+1]&&abs(x-t)<abs(best[b]-t))best[b]=x;
        if(best[0]<INF && best[1]<INF){
            double diff=abs(best[0]-best[1]);
            h.lag+=diff;h.both++;h.exact+=diff<1e-8;h.brief+=diff<.05;
        }
    }
    return h;
}
int chains(const Run& a,double start,int n=5){
    int ok=0;
    for(int i=(n==5);i<n+(n==5);i++)if(i!=5||n==6)
        ok+=close(a.pay[i],a.pay[(i+1)%6],start);
    return ok;
}
