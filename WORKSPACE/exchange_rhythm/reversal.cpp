#include "star.hpp"
// Start at the second release with both outgoing units in flight.
// Site 0 renewed g earlier. Compare g=0 and g=.05 on the same flight draws.
double next_gap(int n,double g,double d0,double d1){
    double tape[17][2][64];
    Star s(1,2,.4,5001,tape);
    for(int i:{0,1}){
        Site& z=s.a[i];z.s=1;z.f=776-32*n;z.n=n;z.x=i?0:g*z.rate();
    }
    s.q[0]={0,1,d0-g};s.q[1]={1,0,d1};s.record=true;s.check();
    vector<double> ignore;
    s.next(INF,1.4,ignore);
    for(auto& v:s.pay)assert(v.size()>=1);
    return s.pay[1][0]-s.pay[0][0];
}
int main(){
    puts("paid parts coefficient clean_gap noisy_mean noisy_mean_abs noisy_positive N paired_mean max_error");
    RNG r(202100000);
    constexpr int N=4000;
    for(int n=1;n<=20;n++){
        int f=776-32*n;
        double b=1-2/pow(1.+double(f)/U,2);
        double clean=next_gap(n,.05,.4,.4);
        assert(abs(clean-.05*b)<1e-10);
        double sum=0,ab=0,diff=0,err=0;int pos=0;
        for(int i=0;i<N;i++){
            double d0=.4*(1+.2*r.sym()),d1=.4*(1+.2*r.sym());
            double x=next_gap(n,.05,d0,d1),y=next_gap(n,0,d0,d1);
            sum+=x;ab+=abs(x);pos+=x>0;diff+=x-y;
            err=max(err,abs(x-y-b*.05));
        }
        assert(err<1e-10);
        printf("%d %d %.9f %.9f %.9f %.9f %d %d %.9f %.3g\n",n,f,b,clean,sum/N,ab/N,pos,N,diff/N,err);
    }
}
