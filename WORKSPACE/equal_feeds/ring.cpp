// All places are working clocks. A whole unit crosses each surviving link.
// The optional extra hops implement the feasible part of the ratio current.
#include "units.hpp"
constexpr int L=8;
struct Edge{double t;int target;};
struct Counts{int live=0,served=0,all=0,paid=0,moved=0,thin=0,rich=0;};
void network(RNG& r,double k,int style,Counts* out){
    Site a[L];Edge e[L];int start=L*U;
    const int cost=128;
    int pay=0,live=L,moves=0;
    double last[L],t=0;
    for(int i=0;i<L;i++){
        a[i].f=832+(style==0?U:2*U*(style==1?i%2:i>=4));
        a[i].x=r.u();a[i].s=1+.03*r.sym();last[i]=-100;
        start+=a[i].f;
        e[i]={.30*(1+.2*r.sym())*r.u(),int((i+r.g()%2)%L)};
    }
    for(int obs=0;obs<4;obs++){
        double end=8*(obs+1);
        while(t<end){
            double next=end,rate[L]{},lambda=0;
            for(int i=0;i<L;i++){
                assert(a[i].f>0);
                if(a[i].f>=U)next=min(next,t+(1-a[i].x)/a[i].rate());
                next=min(next,e[i].t);
                int f=a[i].f,g=a[(i+1)%L].f;
                if(k && e[i].t<INF && max(f,g)>=U && f!=g){
                    rate[i]=k*abs(log(double(f)/g));lambda+=rate[i];
                }
            }
            int move=-1;
            if(lambda>0){
                double jump=t-log(1-r.u())/lambda;
                if(jump<next){
                    next=jump;double y=r.u()*lambda;
                    for(int i=0;i<L;i++)if((y-=rate[i])<0){move=i;break;}
                    assert(move>=0);
                }
            }
            for(auto& v:a)v.move(next-t);
            t=next;
            if(move>=0){
                int u=move,v=(move+1)%L;if(a[u].f<a[v].f)swap(u,v);
                a[u].f-=U;a[v].f+=U;moves++;
            }
            for(auto &l:e)if(l.t<=t)a[l.target].f+=U;
            for(int i=0;i<L;i++)if(a[i].f>=U && a[i].x>=1-eps){
                a[i].f-=cost;a[i].n++;a[i].x=0;last[i]=t;pay++;
            }
            for(int i=0;i<L;i++)if(e[i].t<=t){
                auto &l=e[i];
                if(a[l.target].f<U){live--;l.t=INF;}
                else{
                    a[l.target].f-=U;l.target=l.target==i?(i+1)%L:i;
                    l.t=t+.30*(1+.2*r.sym());
                }
            }
            int total=live*U+pay*cost;
            for(auto &v:a)total+=v.f;
            assert(total==start);
        }
        Counts& z=out[obs];int active=0;
        for(int i=0;i<L;i++){
            bool ok=last[i]>end-4;active+=ok;
            if(style && (style==1?i%2:i>=4))z.rich+=ok;
            else z.thin+=ok;
        }
        z.all+=live==L && active==L;z.served+=active;z.paid+=pay;z.live+=live;z.moved+=moves;
    }
}
int main(){
    puts("layout k time N all_active_and_fed active_fraction link_fraction mean_paid mean_extra_hops initially_low_active initially_high_active");
    for(int style:{0,1,2})for(double k:{0.,.1,.5,2.}){
        RNG r(1691261);Counts s[4]{};
        const int N=2000;
        for(int i=0;i<N;i++)network(r,k,style,s);
        for(int j=0;j<4;j++){
            auto z=s[j];
            printf("%d %.1f %d %d %.5f %.5f %.5f %.5f %.5f %.5f %.5f\n",style,k,8*(1+j),N,z.all/double(N),z.served/double(N*L),z.live/double(N*L),z.paid/double(N),z.moved/double(N),style?z.thin/(4.*N):-1.,style?z.rich/(4.*N):-1.);
        }
    }
}
