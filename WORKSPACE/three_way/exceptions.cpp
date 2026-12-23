#include "score.hpp"
#include "snapshot.hpp"
struct Find{
    int rounds=0,compatible=0;
    double when=-1,when3=-1;
    void test(const World& a,const World& b){
        Snapshot s(a),r(b);
        if(!s.ready()||!r.ready())return;
        array<double,5> x{},y{};
        for(int k=0;k<3;k++){
            if(!s.step(x,k)||!r.step(y,k)||max(*max_element(x.begin(),x.end()),*max_element(y.begin(),y.end()))>=14)return;
            if(k+1>rounds){rounds=k+1;when=a.t;}
            if(k==2){
                compatible=1;
                for(int i=0;i<5;i++)if(a.a[i].n!=b.a[i].n)compatible=0;
                when3=a.t;
            }
        }
    }
};
int main(){
    puts("seed coarse_rounds fine_rounds fine_time equal_counts bounce_A bounce_B partial_A partial_B final_error");
    for(int seed:{214100000,215100000,220100000,221100000}){
        for(int j=0;j<4000;j++){
            Plan p;World a(p,5,2,.4,true,seed+j,2);a.run(6);
            World b=a;kick(b);World c=a,d=b;
            Find coarse,fine;
            for(int k=0;k<=18&&coarse.rounds<3;k++){
                c.run(6+k*.25);d.run(6+k*.25);coarse.test(c,d);
            }
            if(coarse.rounds==3)continue;
            c.run(14);d.run(14);
            if(error(c,d)>.125)continue;
            int a0=a.bounces,b0=b.bounces,x=a.singles,y=b.singles;
            for(int k=0;k<=8000&&fine.rounds<3;k++){
                a.run(6+k*.001);b.run(6+k*.001);fine.test(a,b);
            }
            printf("%d %d %d %.3f %d %d %d %d %d %.7f\n",seed+j,coarse.rounds,fine.rounds,fine.when,fine.compatible,c.bounces-a0,d.bounces-b0,c.singles-x,d.singles-y,error(c,d));
        }
    }
}
