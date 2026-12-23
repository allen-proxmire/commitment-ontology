#include "score.hpp"
// The external start of observation and the omission intervention share an arm time.
// A can use only its local count plus progress at successive arrivals.
using Counts=array<array<int,2>,4096>;
int main(){
    puts("size d omit uncertain feature N trainN true_pos true_neg same_feature exact_equal avg_l1");
    for(int n:{2,3})for(double d:{.25,.4,.65})for(int omit:{1,2})for(int blind:{0,1}){
        Counts hist[5]{};int tp[5]{},tn[5]{},same[5]{},identical=0;
        double total=0;
        const int N=8000;
        for(int seed:{236100000,237100000})for(int j=0;j<N;j++){
            Plan p;World x(p,n,2,d,true,seed+j,2),y=x;
            y.omission=omit;if(blind)y.omitAfter=6+3*RNG(seed+j+5820043).u();
            x.run(14);y.run(14);
            assert(y.missed&&!x.dry&&!y.dry);
            int signatures[2][5]{};
            for(int k:{0,1}){
                auto& w=k?y:x;
                auto bin=[&](int i){
                    if(i>=w.arrivals)return 15;
                    return min(14,int(8*(w.received[i]-w.received[i-1])));
                };
                auto& a=signatures[k];
                a[0]=bin(1);a[1]=bin(1)*256+bin(2)*16+bin(3);
                a[2]=bin(4)*256+bin(5)*16+bin(6);
                a[3]=int(8*w.a[0].x)+8*min(63,w.a[0].n);
                if(w.arrivals>=2){
                    int lo=14,hi=0;
                    for(int i=1;i<w.arrivals;i++){lo=min(lo,bin(i));hi=max(hi,bin(i));}
                    a[4]=16*hi+lo;
                }else a[4]=255;
                assert(a[3]>=0);
            }
            if(seed==236100000){
                for(int f=0;f<5;f++)for(int k:{0,1})hist[f][signatures[k][f]][k]++;
            }else{
                bool equal=x.arrivals==y.arrivals;
                double l1=0;
                for(int k=0;k<min(x.arrivals,y.arrivals);k++)l1+=abs(x.received[k]-y.received[k]);
                identical+=equal&&l1<1.e-9;total+=l1;
                for(int f=0;f<5;f++){
                    auto predict=[&](int k){
                        const auto& h=hist[f][signatures[k][f]];return h[1]>h[0];
                    };
                    same[f]+=signatures[0][f]==signatures[1][f];
                    tn[f]+=!predict(0);tp[f]+=predict(1);
                }
            }
        }
        for(int f=0;f<5;f++)printf("%d %.2f %d %d %d %d %d %d %d %d %d %.7f\n",n,d,omit,blind,f,N,N,tp[f],tn[f],same[f],identical,total/N);
    }
}
