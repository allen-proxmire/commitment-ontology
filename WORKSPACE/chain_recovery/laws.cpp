#include "../equal_feeds/units.hpp"
// As in the previous two-clock test, B renewed g before C.
// Reserve transfer to C is reversed before either payment.
double raw(int law,double f){
    switch(law){
        case 0:return f/(1+f);
        case 1:return f/(.25+f);
        case 2:return f/(3+f);
        case 3:return sqrt(f);
        default:return .5+.5*f/(1+f);
    }
}
double rate(int law,double f){return 1.4*raw(law,f)/raw(law,1.5);}
double pay(int law,double f,double change,double head,double arrival){
    double x=head*rate(law,f);
    assert(.17<arrival&&arrival<.44&&f+change>0);
    x+=.17*rate(law,f);
    x+=(arrival-.17)*rate(law,f+change);
    x+=(.44-arrival)*rate(law,f+change+1);
    assert(x<1);
    return .44+(1-x)/rate(law,f+1);
}
int main(){
    puts("law paid parts N clean multiplier_mean min max reversed clean_sign_wrong max_error");
    RNG r(213100000);
    for(int law=0;law<5;law++)for(int n=1;n<=20;n++){
        int N=4000,neg=0,flip=0;double sum=0,lo=INF,hi=-INF,err=0;
        double f=double(776-n*32)/U;
        auto v=[&](double a){return rate(law,a);};
        double clean=2*v(f)/v(f+1)-1;
        for(int j=0;j<N;j++){
            double d0=.36*(1+.2*r.sym()),d1=.36*(1+.2*r.sym());
            double h=(int(r.g()%193)-96)/double(U);
            auto gap=[&](double g){
                return pay(law,f,h,0,d0-g)-pay(law,f,-h,g,d1);
            };
            double beta=(gap(.05)-gap(0))/.05;
            double predicted=(v(f)-v(f+h+1)+v(f+h))/v(f+1);
            if(h==0)assert(abs(beta-clean)<1.e-10);
            err=max(err,abs(predicted-beta));assert(err<1.e-10);
            sum+=beta;lo=min(lo,beta);hi=max(hi,beta);neg+=beta<0;flip+=(beta<0)!=(clean<0);
        }
        printf("%d %d %d %d %.8f %.8f %.8f %.8f %d %d %.3g\n",law,n,776-n*32,N,clean,sum/N,lo,hi,neg,flip,err);
    }
}
