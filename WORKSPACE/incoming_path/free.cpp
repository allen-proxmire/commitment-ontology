#include "score.hpp"
struct Stats{
    int ok=0,match=0,twin=0,clean=0,intact=0,balanced=0,extra=0,dry=0,dup=0,peak=0,gain=0,loss=0,regular=0;
};
bool identical(const World& a,const World& b){
    if(a.dry||b.dry||a.m!=b.m)return false;
    for(int i=0;i<5;i++){
        if(a.a[i].n!=b.a[i].n||a.a[i].f!=b.a[i].f||abs(a.a[i].x-b.a[i].x)>1.e-9)return false;
        for(int k=1;k<=a.a[i].n;k++)if(abs(a.stamp[i][k]-b.stamp[i][k])>1.e-9)return false;
        for(int j=0;j<5;j++)if(a.held[i][j]!=b.held[i][j])return false;
    }
    return true;
}
int main(){
    puts("seed N d prior next recovered same same_both no_duplicate no_overflow all_links balanced max_load dry rescued lost regular_after");
    for(int seed:{232100000,233100000})for(double d:{.25,.4,.65})for(int warm:{0,2,13}){
        Stats z[15];int N=2000;
        for(int id=seed;id<seed+N;id++){
            Plan p;World base(p,5,2,d,true,id,warm);base.run(6);
            assert(!base.dry);
            World a=base,b=base;a.mode=b.mode=2;kick(b);
            if(warm!=13){a.run(14);b.run(14);assert(!a.dry&&!b.dry);}
            for(int mode:{2,4,8,12,13,14}){
                if(warm==13&&mode!=13)continue;
                World c=base,e=base;c.mode=e.mode=mode;kick(e);
                c.run(14);e.run(14);auto& r=z[mode];
                if(c.dry||e.dry){r.dry++;continue;}
                bool yes=error(c,e)<=.125;
                r.ok+=yes;
                if(warm!=13){
                    r.match+=identical(a,c);r.twin+=identical(a,c)&&identical(b,e);
                    bool ref=error(a,b)<=.125;r.gain+=yes&&!ref;r.loss+=!yes&&ref;
                }
                r.peak=max(r.peak,c.loadpeak);
                r.clean+=c.duplicates==base.duplicates;r.extra+=c.overflow==base.overflow;
                int lo=20,hi=0;bool regular=true;
                for(int i=1;i<5;i++){
                    int load=c.held[i][i-1]+c.held[i-1][i];
                    for(int j=0;j<c.m;j++)load+=p.edge(c.q[j].i,c.q[j].j)==i;
                    hi=max(hi,load);lo=min(lo,load);
                }
                for(int i=0;i<5;i++){
                    int n=c.a[i].n;
                    for(int k=n-2;k<=n;k++)regular&=k>0&&c.proper[i][k];
                }
                r.regular+=regular;r.intact+=lo>0;r.balanced+=lo==hi;
            }
        }
        for(int m:{2,4,8,12,13,14}){
            if(warm==13&&m!=13)continue;
            auto r=z[m];
            printf("%d %d %.2f %d %d %d %d %d %d %d %d %d %d %d %d %d %d\n",seed,N,d,warm,m,r.ok,warm==13?-1:r.match,warm==13?-1:r.twin,m<12?-1:r.clean,m<12?-1:r.extra,r.intact,r.balanced,m<12?-1:r.peak,r.dry,r.gain,r.loss,r.regular);
        }
    }
}
