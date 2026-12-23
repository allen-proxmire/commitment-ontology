#include "model.hpp"
using namespace std;
double wrap(double x){return abs(remainder(x,1.));}
struct Score{
    int n=0,link=0,far=0,all=0,absolute=0,matched=0,samecount=0;
    double inner=0,outer=0,center=0,one=0,two=0,pays=0,delta=0;
    int reached=0,recovered=0;
    void add(const World& a,const World& b,bool seen,bool previous){
        double diff[M]{};
        for(int i=0;i<a.p->N;i++){
            diff[i]=b.a[i].n-a.a[i].n+b.a[i].x-a.a[i].x;
            pays+=a.a[i].n;delta+=b.a[i].n-a.a[i].n;
        }
        n++;
        if(!a.p->chain){
            double e=wrap(diff[1]-diff[0]);inner+=e;link+=e<=.125;
            return;
        }
        bool full=true,exact=true,equal=true,absOK=true;
        for(int i=0;i<5;i++){
            equal&=a.a[i].n==b.a[i].n;
            absOK&=abs(diff[i])<=.125;
            if(i==0)continue;
            double gap=diff[i]-diff[i-1],e=wrap(gap);
            if(i==2||i==3){inner+=e*.5;link+=e<=.125;}
            else{outer+=e*.5;far+=e<=.125;}
            full&=e<=.125;exact&=abs(gap)<=.125;
        }
        center+=wrap(diff[2]);one+=(wrap(diff[1])+wrap(diff[3]))*.5;
        two+=(wrap(diff[0])+wrap(diff[4]))*.5;
        all+=full;absolute+=absOK;matched+=exact;samecount+=equal;
        reached+=seen;recovered+=seen&&previous&&exact;
    }
};
int main(){
    puts("seed graph neighbors units d mode group N dry time n link_ok far_ok all_wrapped all_unwrapped all_sites same_counts reached_end reached_stable mean_inner mean_outer center one two payments d_payments");
    for(int seed:{195100000,196100000,205100000,206100000}){
        bool line=seed>=205100000;
        for(int neighbors:{1,2,5})for(int u:{1,2,3})for(double d:{.25,.40,.65})for(int mode:{0,1,2}){
            if(line&&neighbors!=2)continue;
            if(!line&&(d!=.4||u!=2||(neighbors==1&&mode)))continue;
            int N=line?5000:4000;
            Score z[2][33]{};int dry[2]{};
            for(int j=0;j<N;j++){
                Plan p;World a(p,line?5:neighbors+1,u,d,line,seed+j,mode);
                a.run(6);assert(!a.dry);World b=a;
                int i=line?2:1;bool down=a.a[i].x>=.5;
                b.a[i].x+=down?-.5:.5;
                bool seen=false,previous=true;
                for(int k=0;k<=32;k++){
                    a.run(6+k*.25);b.run(6+k*.25);
                    if(a.dry||b.dry){dry[0]++;dry[1]+=down;break;}
                    if(line){
                        auto err=[&](int q){return b.a[q].n-a.a[q].n+b.a[q].x-a.a[q].x;};
                        if(k*.25<1.6*d-1.e-8)assert(abs(err(0))+abs(err(4))<1.e-8);
                        if(k*.25<.8*d-1.e-8)assert(abs(err(1))+abs(err(3))<1.e-8);
                        seen|=max(abs(err(0)),abs(err(4)))>=.0625;
                        if(k>=24)for(int h=1;h<5;h++)previous&=abs(err(h)-err(h-1))<=.125;
                    }
                    z[0][k].add(a,b,seen,previous);
                    if(down)z[1][k].add(a,b,seen,previous);
                }
            }
            for(int g:{0,1})for(int k=0;k<=32;k++){
                if(!line&&(!g||k!=32))continue;
                if(line&&k!=32&&(g||u!=2||d!=.4||k%2))continue;
                auto& r=z[g][k];int n=r.n;
                printf("%d %s %d %d %.2f %d %s %d %d %.2f %d %d %d %d %d %d %d %d %d",seed,line?"line":"star",neighbors,u,d,mode,g?"down":"both",N,dry[g],k*.25,n,r.link,r.far,r.all,r.matched,r.absolute,r.samecount,r.reached,r.recovered);
                for(double f:{r.inner,r.outer,r.center,r.one,r.two,r.pays,r.delta})printf(" %.6f",f/n);
                puts("");
            }
        }
    }
}
