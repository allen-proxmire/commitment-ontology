// Continuous Euclidean time, spatial CO lifts, overlap action.
// Taylor coefficients (value, first derivative, half second derivative).
#include <cmath>
#include <array>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
constexpr double pi=3.14159265358979323846, M=.5;
struct J {
    double v,d,e;
    J(double a=0,double b=0,double c=0):v(a),d(b),e(c){}
};
J operator+(J a,J b){return {a.v+b.v,a.d+b.d,a.e+b.e};}
J operator-(J a,J b){return {a.v-b.v,a.d-b.d,a.e-b.e};}
J operator*(J a,J b){return {a.v*b.v,a.d*b.v+a.v*b.d,a.e*b.v+a.d*b.d+a.v*b.e};}
J operator/(J a,J b){
    double f=a.v/b.v, g=(a.d-f*b.d)/b.v;
    return {f,g,(a.e-f*b.e-g*b.d)/b.v};
}
J root(J a){
    double f=sqrt(a.v), g=.5*a.d/f;
    return {f,g,(a.e-g*g)/(2*f)};
}
J sq(J a){return a*a;}
using Vec=array<J,5>;
using P=array<double,4>;
J dot(const Vec& a,const Vec& b){
    J out;
    for(int i=0;i<5;i++) out=out+a[i]*b[i];
    return out;
}
struct State {
    Vec u;
    J r,den,par;
    State(P p, int dir, double shift, bool Q, double c){
        u[0]=J(p[0],dir==0?shift:0);
        u[4]=-M;
        J norm=sq(u[0]);
        for(int i=1;i<4;i++){
            double s=sin(p[i]),y=cos(p[i]),d=i==dir?shift:0;
            J t=J(1-y,s*d,y*d*d/2);
            u[i]=J(s,y*d,-s*d*d/2);
            norm=norm+sq(u[i]);
            u[4]=u[4]+(Q?2./9*sq(t):.5*t);
        }
        r=root(norm+sq(u[4]));
        J plus=u[4].v<0 ? norm/(r*(r-u[4])) : 1+u[4]/r;
        for(auto& z:u) z=z/r;
        den=(c-1)*(c-1)+2*c*plus;
        par=1-c*(c-1+plus)/den;
    }
};
// Vectors a,b are the unit Clifford symbols. j is a link derivative.
// Test the exchange and contact against projection P perpendicular to a,
// paired with G perpendicular to b. G denotes the fifth Clifford direction.
struct Traces {
    J g,ub,va,mix;
    Traces(const State& a,const State& b,const Vec& j,int proj){
        J jj=dot(j,j),aj=dot(a.u,j),bj=dot(b.u,j),ab=dot(a.u,b.u);
        J u=a.u[proj],v=b.u[4],uj=j[proj]-u*aj,vj=j[4]-v*bj;
        J uv=double(proj==4)-u*a.u[4]-v*b.u[proj]+u*v*ab;
        J gap=jj*(1+ab)-2*aj*bj;
        J sum2=sq(a.r+b.r);
        g=2*gap/sum2;
        ub=2*uj*bj-jj*(b.u[proj]-u*ab);
        va=2*vj*aj-jj*(a.u[4]-v*ab);
        mix=2*((2*uj*vj-jj*uv)*gap+ub*va)/(jj*sum2);
    }
};
// K(q) in the action convention 1/2 A K A. Drop the q-independent contact.
J photon(P p,int dir,bool Q,double m){
    double c=(M+.5*m)/(M-.5*m);
    State a(p,dir,-.5,Q,c),b(p,dir,.5,Q,c);
    Vec j{};
    j[2]=cos(p[2]);
    j[4]=sin(p[2])*(Q?4./9*(1-cos(p[2])):.5);
    Traces t(a,b,j,4);
    J contact=.5*(a.par+b.par)*t.g+c/(a.r+b.r)*(t.ub/(a.den*a.r)+t.va/(b.den*b.r));
    J exchange=c*c*t.mix/(a.den*b.den)-a.par*b.par*t.g;
    return 4*(contact+exchange);
}
// Massless charged inverse: spatial minus temporal derivative.
// At c=1 the components along a cancel between the two diagrams.
J matter(P k,int dir,bool Q,bool improved,double gap){
    State a(P{},dir,1,Q,1),b(k,dir,1,Q,1);
    J out;
    double om2=k[0]*k[0]+gap*gap;
    for(int l=0;l<4;l++){
        Vec j{},j2{};
        double f2=1;
        if(l==0) j[0]=1;
        else{
            double s=sin(k[l]/2),c=cos(k[l]/2),d=dir==l?1:0;
            f2=improved?1+s*s/3:1;
            om2+=4*s*s*f2;
            j[l]=J(c,-d*s);
            j[4]=Q?4./9*J(s,c*d)*J(s*s,.5*d*sin(k[l])):.5*J(s,d*c);
            j2[l]=J(0,-.5*d);
            j2[4]=Q?2./9*s*s:.25;
        }
        Traces t(a,b,j,dir);
        J contact=(j2[dir]-a.u[dir]*dot(a.u,j2))/a.r-t.ub/(a.r*(a.r+b.r));
        out=out+(contact-t.mix/b.den)/f2;
    }
    return M*out/om2;
}
using Node=pair<double,double>;
vector<Node> gauss(int n){
    vector<Node> v;
    for(int i=0;i<n;i++){
        double x=cos(pi*(i+.75)/(n+.5)),d=0;
        for(int h=0;h<20;h++){
            double a=1,b=x;
            for(int j=2;j<=n;j++){
                double y=((2*j-1)*x*b-(j-1)*a)/j;
                a=b;b=y;
            }
            d=n*(x*b-a)/(x*x-1);
            x-=b/d;
            if(abs(b/d)<2.e-16) break;
        }
        v.emplace_back((1+x)/2,1/((1-x*x)*d*d));
    }
    return v;
}
int main(int argc,char**argv){
    if(argc==1){
        for(bool q:{false,true}) for(int i=0;i<3;i++){
            P p{.22+.43*i,.71+.4*i,1.17+.17*i,.4};
            printf("%d %d",int(q),i);
            for(int d:{0,1}) printf(" %.14g %.14g",photon(p,d,q,.02).e,matter(p,d,q,true,0).d);
            puts("");
        }
        return 0;
    }
    if(argc!=7) return 1;
    bool q=argv[1][0]=='Q';
    int n=atoi(argv[2]),nr=atoi(argv[3]);
    double m=atof(argv[4]),gap=atof(argv[5]);
    bool imp=atoi(argv[6]);
    auto a=gauss(n),rad=gauss(nr);
    long double E=0,B=0,F=0;
    // Four Duffy sectors of the unit cube, then p0>pi via p0=pi/u.
    // Sum all sectors at each node before adding the angular difference.
    for(auto [t,wt]:rad) for(auto [x,wx]:a) for(auto [y,wy]:a) for(auto [z,wz]:a){
        double r=t*t;
        P p0{pi*r,pi*r*x,pi*r*y,pi*r*z};
        long double se=0,sb=0,sf=0;
        for(int l=0;l<=4;l++){
            P p=p0;
            double jac=2*t*r*r*r;
            if(l==4){p={pi/t,pi*x,pi*y,pi*z}; jac=1/(t*t);}
            else swap(p[0],p[l]);
            se+=jac*photon(p,0,q,m).e;
            sb+=jac*photon(p,1,q,m).e;
            sf+=jac*(matter(p,1,q,imp,gap).d-matter(p,0,q,imp,gap).d);
        }
        long double weight=wt*wx*wy*wz;
        E+=se*weight;B+=sb*weight;F+=sf*weight;
    }
    printf("%c %d %d %.6g %.6g %d %.10Lf %.10Lf %.10Lf %.10Lf\n",q?'Q':'C',n,nr,m,gap,int(imp),E,B,(B-E)/2,F);
}
