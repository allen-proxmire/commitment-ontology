#pragma once
#include "../equal_feeds/units.hpp"
#include <vector>
constexpr int M=6;
struct Plan{
    int N,u;
    bool chain;
    double trip[M][2][160];
    int edge(int a,int b)const{return max(a,b);}
    int parent(int j)const{return chain?j-1:0;}
};
struct Event{int i,j;double t;};
// Site zero is the hub in a star. Link j connects j to parent(j).
// Mode 0 shared, 1 separate with capped speed, 2 separate with full speed.
struct World{
    const Plan *p;
    int mode;
    Site a[M];
    int seq[M][2]{},m=0;
    int held[M][M]{},oldest[M]{};
    // 3 separate FIFO, 4 pooled release-all, 5 pooled FIFO, 6 separate FIFO capped.
    bool single()const{return mode==3||mode==5||mode==6;}
    Event q[20]{};
    double t=0;
    bool dry=false;
    World(Plan& plan,int N,int u,double d,bool line,int id,int how):p(&plan),mode(how){
        assert(N<=M&&u*(N-1)<=20);
        plan.N=N;plan.u=u;plan.chain=line;
        RNG r(id),more(id+9865041);
        for(int i=0;i<N;i++){
            a[i].s=1+.03*r.sym();a[i].x=r.u();
            if(!i)continue;
            int left=p->parent(i);
            for(int k=0;k<u;k++){
                int from=r.u()<.5?left:i;
                q[m++]={from,left+i-from,d*(1+.2*r.sym())*r.u()};
            }
            for(auto& dir:plan.trip[i])for(int k=0;k<64;k++)dir[k]=d*(1+.2*r.sym());
            for(auto& dir:plan.trip[i])for(int k=64;k<160;k++)dir[k]=d*(1+.2*more.sym());
        }
        check();
    }
    double speed(int i)const{
        Site z=a[i];
        if((mode==1||mode==6)&&z.f>=2*U)z.f=U+z.f%U;
        return z.rate();
    }
    void check()const{
        int stock=m*U,count[M]{};
        for(int k=0;k<m;k++)count[p->edge(q[k].i,q[k].j)]++;
        for(int i=0;i<p->N;i++){
            int n=0;
            for(int j=0;j<p->N;j++)if(held[i][j]){n+=held[i][j];count[p->edge(i,j)]+=held[i][j];}
            assert(n==a[i].f/U&&(mode||n<=1));
            stock+=a[i].f+32*a[i].n;
        }
        for(int i=1;i<p->N;i++)assert(count[i]==p->u);
        assert(stock==p->N*776+p->u*(p->N-1)*U);
    }
    void send(int i,int j){
        int k=p->edge(i,j),dir=i<j,r=seq[k][dir]++;
        assert(m<20&&r<160&&a[i].f>=U);
        a[i].f-=U;q[m++]={i,j,t+p->trip[k][dir][r]};
    }
    void pay(int i){
        if(a[i].f%U<32){dry=true;return;}
        assert(a[i].f>=U);
        a[i].f-=32;a[i].x=0;a[i].n++;
        if(single()){
            int j=oldest[i];assert(held[i][j]>0);held[i][j]--;send(i,j);
            for(int h=0;h<p->N;h++)if(held[i][h])oldest[i]=h;
        }else for(int j=0;j<p->N;j++)while(held[i][j]){held[i][j]--;send(i,j);}
    }
    void run(double until){
        while(t<until&&!dry){
            int k=-1,due=-1;double when=until;
            for(int j=0;j<m;j++)if(q[j].t<when){when=q[j].t;k=j;}
            double r[M];
            for(int i=0;i<p->N;i++){
                r[i]=speed(i);
                if(a[i].f<U)continue;
                double z=t+(1-a[i].x)/r[i];
                if(z<when){when=z;due=i;}
            }
            for(int i=0;i<p->N;i++)a[i].x=min(1.,a[i].x+(when-t)*r[i]);
            t=when;
            if(due>=0)pay(due);
            else if(k>=0){
                int i=q[k].j,j=q[k].i;q[k]=q[--m];
                bool busy=mode?held[i][j]:a[i].f>=U;
                if(mode==4||mode==5){
                    assert(p->chain);
                    busy=a[i].f/U>=((!i||i==p->N-1)?1:2);
                }
                if(!busy&&a[i].f<U)oldest[i]=j;
                a[i].f+=U;
                if(busy)send(i,j);
                else{held[i][j]++;if(a[i].x>=1-eps)pay(i);}
            }
            check();
        }
    }
};
