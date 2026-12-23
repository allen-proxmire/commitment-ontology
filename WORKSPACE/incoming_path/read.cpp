// A later visitor returns twice. Its two waits identify the old debit
// without knowing the speed multiplier. Supply and delays are controlled.
#define main original_witness
#include "witness.cpp"
#undef main
constexpr double g1=.25,g2=.95;
struct Rates{
    double u,v;
    Rates(int k){
        Site s;s.s=1;s.f=776-32*(1+k);
        u=s.rate();s.f+=U;v=s.rate();
    }
};
double prediction(int bit,double x){
    Rates r(bit),s(bit+1);
    return (x*r.v+g1*r.u-g2*s.u)/s.v;
}
int main(){
    for(int k:{0,1})assert(Rates(k).u*1.03*g1<1&&Rates(k+1).u*1.03*g2<1);
    puts("seed N resolution correct_bit total correct_early balanced_total changed min_prediction_gap");
    for(int seed:{234100000,235100000}){
        int N=10000,cnt[6]{},align[6]{},changed=0;
        const double q[6]={0,.001,.002,.005,.01,.02};
        double margin=INF;
        for(int j=0;j<N;j++){
            int id=seed+j;
            Plan p;World a(p,2,2,.4,true,id,2),b=a;
            RNG r(id+3154098);Site z;z.x=r.u();z.s=1+.03*r.sym();
            start(a,0,0,.12,z);start(b,0,.1,.12,z);
            a.run(14);b.run(14);changed+=a.paid14!=b.paid14;
            for(int early:{0,1}){
                World w=early?b:a;
                int bit=w.witness.n;
                double t=0,x=0,y=0;w.limit=2;
                w.observe(14,t);assert(t==0);
                w.observe(14+g1,x);w.observe(w.last+g2,y);
                assert(w.witness.n==bit+3&&abs(prediction(bit,x)-y)<1.e-10);
                margin=min(margin,prediction(1,x)-prediction(0,x));
                for(int i=0;i<6;i++){
                    auto quantize=[&](double value){return i?round(value/q[i])*q[i]:value;};
                    double a1=quantize(x),a2=quantize(y);
                    bool read=abs(prediction(1,a1)-a2)<abs(prediction(0,a1)-a2);
                    cnt[i]+=read==bit;
                    align[i]+=(!read)==early;
                }
            }
        }
        for(int i=0;i<6;i++)printf("%d %d %.3f %d %d %d %d %d %.8f\n",seed,N,q[i],cnt[i],2*N,align[i],2*N,changed,margin);
    }
}
