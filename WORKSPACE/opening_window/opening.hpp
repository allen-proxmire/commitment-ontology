#pragma once
#include "../equal_feeds/units.hpp"
#include <vector>
// Clock origin is first contact with an empty target. All opponents' times
// are relative to that contact. Assume strict event order.
struct Window{
    double tau,alpha,horizon;
    explicit Window(Site b){
        assert(b.f<U && b.f>=32);
        double F=double(b.f)/U;
        b.f+=U;
        tau=(1-b.x)/b.rate();
        horizon=tau+1/b.rate();
        alpha=1/((1+F)*(1+F));
    }
    double width(const vector<double>& opponents)const{
        double a=INF,c=INF;
        for(double t:opponents){
            if(t<tau)a=min(a,t);else c=min(c,t);
        }
        return a==INF?0:min(alpha*a,c-tau);
    }
    bool helps(const vector<double>& opponents,double h)const{
        assert(h<horizon);
        return h>tau && h<tau+width(opponents);
    }
};
// Independent event replay of B. Each non-retained unit leaves immediately.
inline bool accepts(Site b,vector<double> arrivals,double h,bool keep){
    if(keep)arrivals.push_back(0.);
    sort(arrivals.begin(),arrivals.end());
    arrivals.push_back(h);
    double t=0;
    for(double a:arrivals){
        double end=min(a,h);
        if(b.f>=U){
            double due=t+(1-b.x)/b.rate();
            if(due<end){
                b.f-=U+32;b.x=0;t=due;
            }
        }
        b.move(end-t);t=end;
        if(a>=h)return b.f<U;
        if(b.f<U){
            b.f+=U;
            if(b.x>=1){b.x=0;b.f-=U+32;}
        }
    }
    assert(false);return false;
}
