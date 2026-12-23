// Rerun the paired one-pass witness study with a later visitor. A probe
// returns once after a controlled round trip. Only its second wait is read.
#define main original_witness
#include "witness.cpp"
#undef main
double probe(World w,double gap){
    int paid=w.witness.n;
    assert(w.last<12&&w.witness.f+32*paid==776);
    double elapsed=0;
    w.limit=2;
    w.observe(14,elapsed);
    assert(w.witness.n==paid+1&&elapsed==0);
    w.observe(14+gap,elapsed);
    assert(w.witness.n==paid+2);
    return elapsed;
}
int main(){
    puts("seed N gap diff read_all_right changed_readable mean_no_debit mean_debit min_separation");
    for(int seed:{234100000,235100000})for(double gap:{.25,.5,.8,1.25}){
        int N=10000,diff=0,correct=0,read=0,zeros=0,ones=0;
        double avg0=0,avg1=0,lo=INF,hi=-INF;
        auto delay=[&](int k,double speed){
            Site s;s.f=776-32*(k+1);s.s=speed;
            double ready=min(1.,gap*s.rate());s.f+=U;
            return (1-ready)/s.rate();
        };
        double bound=(delay(0,.97)+delay(1,1.03))*.5;
        for(int j=0;j<N;j++){
            int id=seed+j;
            Plan p;World a(p,2,2,.4,true,id,2),b=a;
            RNG r(id+3154098);Site z;z.x=r.u();z.s=1+.03*r.sym();
            start(a,0,0,.12,z);start(b,0,.1,.12,z);
            a.run(14);b.run(14);
            double x=probe(a,gap),y=probe(b,gap);
            if(a.paid14!=b.paid14){diff++;read+=abs(x-y)>1.e-10;}
            for(auto item:{make_pair(a.paid14,x),make_pair(b.paid14,y)}){
                auto [bit,t]=item;
                assert(abs(delay(bit,z.s)-t)<1.e-10);
                correct+=int(t>bound)==bit;
                if(bit){avg1+=t;ones++;lo=min(lo,t);}
                else{avg0+=t;zeros++;hi=max(hi,t);}
            }
        }
        printf("%d %d %.2f %d %d %d %.8f %.8f %.8f\n",seed,N,gap,diff,correct,read,avg0/zeros,avg1/ones,lo-hi);
    }
}
