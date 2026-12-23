// Six sites, three visiting units per edge. Variants of emergent_rhythm/ring.cpp.
#include "../equal_feeds/units.hpp"
#include <vector>
constexpr int L=6;
struct Flight {int u,w;double eta;};
struct Trace {vector<double> pay[L];int extra=0,paid=0;};
Trace simulate(int seed,double d,int slots,int change,int debit=32,double switchAt=7.5,double horizon=15){
    Site a[L];Flight v[3*L];int m=0,escrow=0,stock=0;
    bool pending[L][L]{};double began[L][L]{};
    RNG r(seed);Trace h;
    for(int i=0;i<L;i++){
        a[i].x=r.u();a[i].s=1+.03*r.sym();
        stock+=a[i].f+3*U;
        for(int j=0;j<3;j++){
            int u=i,w=(i+1)%L;if(r.u()<.5)swap(u,w);
            v[m++]={u,w,d*(1+.2*r.sym())*r.u()};
        }
    }
    vector<mt19937_64> rng;
    for(int i=0;i<2*L;i++)rng.emplace_back(r.g());
    auto rate=[&](int i){
        Site s=a[i];
        if(slots>=3 && s.f>=2*U)s.f-=U; // second visit contributes no speed
        return s.rate();
    };
    double t=0;
    auto send=[&](int u,int w){
        int q=2*u+int((u+1)%L==w);
        double dt=d*(.8+.4*((rng[q]()>>11)*0x1p-53));
        assert(m<3*L&&a[u].f>=U);a[u].f-=U;
        v[m++]={u,w,t+dt};
    };
    bool changed=false;
    while(t<horizon){
        int k=0;
        for(int j=1;j<m;j++)if(v[j].eta<v[k].eta)k=j;
        double when=v[k].eta;int due=-1;
        for(int i=0;i<L;i++)if(a[i].f>=U){
            double next=t+(1-a[i].x)/rate(i);
            if(next<when){when=next;due=i;}
        }
        bool switchNow=!changed && when>=switchAt;
        if(switchNow)when=switchAt;
        if(when>horizon)break;
        for(int i=0;i<L;i++)a[i].x=min(1.,a[i].x+(when-t)*rate(i));
        t=when;
        if(switchNow){
            changed=true;
            if(change==1){
                // Same local stock, visiting slots and cost history, fresh occupant.
                a[0].x=r.u();a[0].s=1+.03*r.sym();
            }else if(change==2){
                // Isolate site zero and withdraw only the two incident routes.
                for(int j=0;j<m;)if(!v[j].u||!v[j].w){
                    escrow+=U;v[j]=v[--m];
                }else j++;
                for(int i=0;i<L;i++)for(int j=0;j<L;j++)if((!i||!j)&&pending[i][j]){
                    pending[i][j]=false;a[i].f-=U;escrow+=U;
                }
                assert(escrow==6*U);
            }
        }else{
            if(due<0){
                int u=v[k].w,w=v[k].u;v[k]=v[--m];
                bool space=a[u].f<U || (slots>=2 && !pending[u][w]);
                a[u].f+=U;
                if(!space)send(u,w);
                else{
                    pending[u][w]=true;began[u][w]=t;
                    if(a[u].x>=1-eps)due=u;
                }
            }
            if(due>=0){
                Site& s=a[due];assert(s.f%U>=debit);
                h.extra+=s.f>=2*U;h.paid++;h.pay[due].push_back(t);
                s.n++;s.f-=debit;s.x=0;
                int oldest=-1;
                for(int w=0;w<L;w++)if(pending[due][w] && (oldest==-1||began[due][w]<began[due][oldest]))oldest=w;
                for(int w=0;w<L;w++)if(pending[due][w] && (slots!=4||w==oldest)){
                    pending[due][w]=false;send(due,w);
                }
            }
        }
        int balance=escrow+m*U+h.paid*debit;
        for(int i=0;i<L;i++){
            int n=pending[i][(i+1)%L]+pending[i][(i+L-1)%L];
            assert(n==a[i].f/U && n<=(slots==1?1:2));balance+=a[i].f;
        }
        assert(balance==stock);
    }
    return h;
}
bool close(const vector<double>& a,const vector<double>& b,double start,double switchAt=7.5){
    int n=0,index=0;double lo=INF,hi=-INF;
    for(double t:a){
        if(t>=start&&t<start+5){
            auto it=lower_bound(b.begin(),b.end(),t);
            if(it==b.end()||it==b.begin()||(start<switchAt&&*it>=switchAt))return false;
            double x=(t-it[-1])/(*it-it[-1]);
            if(x>=.25&&x<=.75)return false;
            double delta=(it-b.begin())+x-index;
            lo=min(lo,delta);hi=max(hi,delta);n++;
        }
        index++;
    }
    return n>=3 && hi-lo<=.5;
}
struct Summary{
    int same=0,old=0,now=0,all=0,before=0,kept=0,inner=0,both=0,near=0,nearHeld=0;
    void record(const Trace* block,int i,bool shuffle,int change){
        auto get=[&](int j)->const vector<double>&{return block[(i+shuffle*j)%L].pay[j];};
        int success=0,original=0,oldChain=0,newChain=0;
        for(int j=0;j<L;j++){
            bool was=close(get(j),get((j+1)%L),1);
            bool after=close(get(j),get((j+1)%L),9);
            if(j>0&&j<5){
                old+=was;now+=after;same+=was&&after;oldChain+=was;newChain+=after;
            }else if(change!=2){near+=was;nearHeld+=was&&after;}
            original+=was;success+=after;
        }
        inner+=oldChain==4;both+=oldChain==4&&newChain==4;
        before+=original==6;
        if(change!=2){all+=success==6;kept+=original==6&&success==6;}
    }
};
void batch(int seed,int N,double d,int slots,int debit){
    for(int change=0;change<3;change++){
        Summary s[2];double total=0,extra=0;
        for(int i=0;i<N;i+=L){
            Trace h[L];
            for(int j=0;j<L;j++){
                h[j]=simulate(seed+i+j,d,slots,change,debit);
                total+=h[j].paid;extra+=h[j].extra;
            }
            for(int j=0;j<L;j++)for(int b=0;b<2;b++)s[b].record(h,j,b,change);
        }
        for(int b=0;b<2;b++){
            auto z=s[b];
            printf("%d %d %.2f %d %d %d %d %.5f %.5f %.6f %.6f %d %d %.6f %d %d %d %d %d %d %d\n",
               seed,N,d,slots,debit,change,b,total/N,extra/total,z.old/(4.*N),z.now/(4.*N),z.old,z.same,double(z.same)/z.old,
               z.inner,z.both,z.before,change==2?-1:z.all,change==2?-1:z.kept,change==2?-1:z.near,change==2?-1:z.nearHeld);
        }
    }
}
#ifndef COHORT
int main(){
    puts("seed N d slots debit change shuffled payments second_fraction core_before core_after eligible_edges retained_edges retained_fraction eligible_chains retained_chains eligible_rings late_rings retained_rings incident_eligible incident_retained");
    for(int seed:{732810,882914})for(double d:{.30,.40,.80})for(int slots:{1,2,3,4})batch(seed,3000,d,slots,32);
    for(int slots:{1,2,3,4})batch(912047,3000,.40,slots,2);
}
#endif
