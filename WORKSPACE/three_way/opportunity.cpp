#include "score.hpp"
// One newly reset center, two arrivals from the same side at a,b.
// Condition on both being before the payment with a single visit.
// c is the other side's first arrival. No further arrivals in this cycle.
struct Visit{double paid;int distinct,returned;};
Visit play(Site z,double a,double b,double c,int rule){
    int l=0,r=0,returned=0;double t=0;
    for(double next:{a,b,c,INF}){
        double due=t+(1-z.x)/z.rate();
        if(l+r&&due<next){
            assert(z.f%U>=32);z.f-=32;
            int k=(l>0)+(r>0);
            z.f-=U*(l+r);
            assert(z.f>=0&&z.f<U&&returned+l+r==(next==c?2:3));
            return {due,k,returned};
        }
        assert(next!=INF);z.move(next-t);t=next;
        if(next==a){l++;z.f+=U;}
        else if(next==b){
            if(rule==2)returned++;
            else{l++;z.f+=U;}
        }else if(l==1){r++;z.f+=U;}
        else if(rule==10){l--;r++;returned++;}
        else returned++;
    }
    assert(false);return {};
}
int main(){
    puts("seed N first_two_valid before_pooled extra_window too_late pooled_both flexible_both reserved_both delay extra_width max_error");
    for(int seed:{228100000,229100000}){
        int N=100000,n=0,k=0,j=0,s=0,p=0,h=0,q=0;
        double err=0,delay=0,width=0;
        RNG g(seed);
        for(int id=0;id<N;id++){
            Site z;z.s=1+.03*g.sym();z.x=0;z.f-=32*(1+int(g.g()%20));
            Site v=z;v.f+=U;Site w=v;w.f+=U;
            double a=.02+.28*g.u(),b=a+.5*g.u(),c=b+.6*g.u();
            double one=a+(1-a*z.rate())/v.rate();
            if(b>=one)continue;
            double two=b+(one-b)*v.rate()/w.rate(),rho=1-v.rate()/w.rate();
            double pred=two+rho*(min(c,one)-b);
            auto pool=play(z,a,b,c,4),hold=play(z,a,b,c,2),flex=play(z,a,b,c,10);
            err=max({err,abs(hold.paid-pred),abs(pool.paid-two),abs(flex.paid-two)});
            assert(err<1.e-10&&hold.distinct==1+(c<one)&&pool.distinct==1&&flex.distinct==1+(c<two));
            n++;k+=c<two;j+=c>=two&&c<one;s+=c>=one;
            p+=pool.distinct==2;h+=flex.distinct==2;q+=hold.distinct==2;
            delay+=hold.paid-two;width+=one-two;
        }
        printf("%d %d %d %d %d %d %d %d %d %.8f %.8f %.3g\n",seed,N,n,k,j,s,p,h,q,delay/n,width/n,err);
    }
}
