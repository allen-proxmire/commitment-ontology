#include "travel.hpp"
#include "opening.hpp"
int main(){
    int id=115820001;
    Path z(id,.5,255);z.arm=4+(z.arm-4)/6;z.early=255;z.mode=1;
    Path r=z;r.reflectFirst=true;z.simulate();r.simulate();
    assert(z.use[1]&&z.use[2]&&!r.use[2]&&z.landing==r.landing);
    assert(z.opponents==1&&r.opponents==1&&z.rival[0]==r.rival[0]);
    Site b;b.x=z.xB;b.s=z.a[1].s;b.f=z.startB-U;
    Window w(b);double a=z.rival[0],h=z.landing-z.firstArrival;
    assert(w.helps({a},h));
    double start=z.firstArrival-z.depart;
    printf("seed %d parts %d progress %.9f speed_factor %.9f alpha %.9f\n",id,b.f,b.x,b.s,w.alpha);
    printf("first_contact %.9f competitor %.9f actual_release %.9f second %.9f alternate_release %.9f\n",
       start,start+a,start+w.tau,start+h,start+w.tau+w.alpha*a);
    printf("early_loss %.9f width %.9f horizon %.9f\n",a,w.width({a}),w.horizon);
    // Direct verification just inside and outside each boundary.
    double end=w.tau+w.width({a});
    for(double t:{a/2,(a+w.tau)/2,w.tau+1.e-7,h,end-1.e-7,end+1.e-7}){
        Path u(id,.5,255);u.arm=4+(u.arm-4)/6;u.early=255;u.mode=1;
        u.sampleTime=z.firstArrival+t;Path v=u;v.reflectFirst=true;
        u.simulate();v.simulate();
        bool y=accepts(b,{a},t,true),n=accepts(b,{a},t,false);
        if(t<=h)assert(y==(u.a[1].f<U)&&n==(v.a[1].f<U));
        assert(w.helps({a},t)==(y&&!n));
        printf("time %.9f held %d reversed %d\n",start+t,y,n);
    }
}
