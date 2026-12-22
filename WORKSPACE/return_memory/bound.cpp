// Enumerate fixed-delay counterfactuals for every first state. Maximize
// correct - incorrect over local return rules without learning the winner.
#define RACE_ENGINE
#include "race.cpp"
using LL=long long;
constexpr int D=6;
struct Counts{
    LL delta[7][D][7]={},total=0;
    void add(Result r,int d){
        if(d==0)total++;
        if(!r.repeat)delta[r.first][d][r.last]+=1-2*r.who;
    }
    LL advantage(int x,int d,int mask){
        LL s=0;
        for(int y=0;y<7;y++)s+=delta[x][d][y]*((mask>>y&1)?1:-1);
        return s;
    }
    double pct(LL s){return .5+.5*s/total;}
    void solve(){
        LL opt=0,both=0,fixed=0,simple=0;
        int out=0,bestd=0,bestg=0;
        array<int,7> saved{};
        for(int m=0;m<128;m++){
            LL value=0;
            array<int,7> ds{};
            for(int x=0;x<7;x++){
                LL a=-total;
                for(int d=0;d<D;d++){
                    LL u=advantage(x,d,m);
                    if(u>a){a=u;ds[x]=d;}
                }
                value+=a;
            }
            if(value>opt){opt=value;out=m;saved=ds;}
            for(int d=0;d<D;d++){
                LL u=0;
                for(int x=0;x<7;x++)u+=advantage(x,d,m);
                if(u>fixed){fixed=u;bestd=d;}
            }
            for(int g=0;g<=3*(D-1);g++){
                LL u=0;
                for(int x=0;x<7;x++)u+=advantage(x,max(0,(g-x+2)/3),m);
                if(u>simple){simple=u;bestg=g;}
            }
        }
        for(int x=0;x<7;x++){
            LL a=0;
            for(int d=0;d<D;d++){
                LL z=0;
                for(int y=0;y<7;y++)z+=abs(delta[x][d][y]);
                a=max(a,z);
            }
            both+=a;
        }
        printf("cases %lld best fixed %d %.8f best threshold %d %.8f final %.8f both %.8f mask %d lags",total,bestd,pct(fixed),bestg,pct(simple),pct(opt),pct(both),out);
        for(auto d:saved)printf(" %d",d);
        puts("");
        assert(opt>=fixed && opt>=simple && both>=opt);
    }
};
int main(){
    Counts cal,full,primed;
    for(int a=0;a<112;a++)for(int c=0;c<112;c++)for(int o=0;o<2;o++)
    for(int u=0;u<2;u++)for(int v=0;v<2;v++)for(int b=0;b<108;b++){
        for(int d=0;d<D;d++){
            auto r=run(a,c,b,o,u,v,-d,false);
            full.add(r,d);
            if(b==2)primed.add(r,d);
            if(b==2 && a==105 && c==105)cal.add(r,d);
        }
    }
    cal.solve();primed.solve();full.solve();
}
