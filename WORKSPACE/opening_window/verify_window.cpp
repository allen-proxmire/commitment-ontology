#include "opening.hpp"
int main(){
    puts("seed opponents trials helped harmed both neither mismatches");
    for(int seed:{142860000,144200000}){
        RNG r(seed);
        for(int m:{0,1,2,4,8,16,32}){
            int n=50000,gain=0,loss=0,both=0,miss=0;
            for(int j=0;j<n;j++){
                Site b;b.f=64+int(960*r.u());b.s=1+.03*r.sym();b.x=r.u();
                Window w(b);vector<double> a;
                for(int i=0;i<m;i++)a.push_back(r.u()*w.horizon);
                double h=r.u()*w.horizon;
                bool forecast=w.helps(a,h);
                bool yes=accepts(b,a,h,true),no=accepts(b,a,h,false);
                miss+=forecast!=(yes&&!no);gain+=yes&&!no;loss+=no&&!yes;both+=yes&&no;
                if(w.width(a)>1.e-8){
                    double end=w.tau+w.width(a);
                    for(double x:{w.tau+1.e-10,end-1.e-10,end+1.e-10})
                        if(x<w.horizon)assert(w.helps(a,x)==(accepts(b,a,x,true)&&!accepts(b,a,x,false)));
                }
            }
            printf("%d %d %d %d %d %d %d %d\n",seed,m,n,gain,loss,both,n-gain-loss-both,miss);
            assert(!miss);
        }
    }
    puts("opponents offset predicted observed N");
    Site b;b.f=512;b.s=1;b.x=.25;
    Window w(b);RNG r(146210000);
    for(int m:{1,2,4,8,16,32})for(double f:{.1,.5,.9}){
        double delta=f*w.alpha*w.tau,h=w.tau+delta,H=w.horizon;
        double p=pow(1-(delta+delta/w.alpha)/H,m)-pow(1-(delta+w.tau)/H,m);
        int n=40000,k=0;
        for(int j=0;j<n;j++){
            vector<double> a;
            for(int i=0;i<m;i++)a.push_back(r.u()*H);
            k+=accepts(b,a,h,true)&&!accepts(b,a,h,false);
        }
        printf("%d %.1f %.7f %.7f %d\n",m,f,p,double(k)/n,n);
    }
}
