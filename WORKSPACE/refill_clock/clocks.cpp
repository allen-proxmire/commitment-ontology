#include "travel.hpp"
// Advance a copy of C on the two recorded intervals. There are no outflows
// other than the local renewal charges between these three contact events.
struct Replay{
    Site c;
    void advance(double dt){
        assert(dt>=0);
        while(true){
            double due=(1-c.x)/c.rate();
            if(dt<due){c.move(dt);return;}
            dt-=due;c.x=0;c.n++;
            if(c.f%U<32)throw 1;
            c.f-=32;
        }
    }
    int read(const Path& z,int f,double x,double s,bool check=false){
        c.f=f;c.x=x;c.s=s;c.n=0;
        advance(z.firstRefill-z.depart);
        if(c.f%U<32)throw 1;
        c.f+=U-32;
        if(check){
            assert(abs(c.x-z.fillX)<1e-9 && c.f==z.fillF);
            assert(int(8*(c.n+c.x))-int(8*x)==z.arrivalGap);
        }
        advance(z.secondTime-z.firstRefill);
        c.f+=U;
        if(check)assert(abs(c.x-z.laterX)<1e-9 && c.f==z.secondF);
        return min(7,int(8*c.x));
    }
};
int main(int argc,char** argv){
    assert(argc==4 && sizeof(int)==4);
    int seed=atoi(argv[1]),n=atoi(argv[2]),style=atoi(argv[3]);
    RNG rnd(seed+31541);
    for(int j=0;j<n;++j){
        Path a(seed+j,.5,0),b(seed+j,.5,255);
        double u=rnd.u();
        for(Path* z:{&a,&b}){layout(*z,seed+j,style);z->simulate();}
        if(a.atSecond<0||b.atSecond<0)continue;
        assert(b.startX==0 && b.atFill==b.arrivalGap%8);
        assert(b.startF==a.startF-32 && b.depart>=a.depart);
        for(auto p:{&a,&b}){Replay r;assert(r.read(*p,p->startF,p->startX,p->a[2].s,true)==p->secondX);}
        int pair[26],i=0;
        try{for(auto p:{&a,&b}){
            Path& z=*p;
            Replay r;
            double s=z.a[2].s;
            int row[]={z.atSecond,z.roomFill,z.arrivalGap,z.atFill,z.secondX,
                       (z.secondF%U)/32,(z.fillF%U)/32,z.fine,
                       r.read(z,z.startF,0,s),r.read(z,z.startF,u,s),
                       r.read(z,U+392,0,1),r.read(z,U+392,a.startX,1),
                       r.read(z,U+392,u,1)};
            for(int v:row)pair[i++]=v;
        }}catch(int){continue;}
        assert(i==26 && fwrite(pair,sizeof(pair),1,stdout)==1);
    }
    return 0;
}
