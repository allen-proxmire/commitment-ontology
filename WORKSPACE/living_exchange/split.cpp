#define READ_BIT
#include "second.cpp"
// At t=16, one whole unit for each isolated end. The other side of each
// new route is a passive reflector. No crossing can reach the old partner.
struct Count{
    int tr[3][1024]{},n=0,active=0;
    double sum[3]{};
    void add(bool learn,const Site& a,const Site& b,int a0,int b0){
        int i=min(12,int(12*a.x)),j=min(12,int(12*b.x));
        int l[]={i,a.n,13*a.n+i},h[]={j,b.n,13*b.n+j};
        for(int k=0;k<3;k++){
            if(learn){tr[k][l[k]]++;tr[k][h[k]]--;}
            else{
                auto vote=[&](int c){return (tr[k][c]>0)-(tr[k][c]<0);};
                sum[k]+=.5+.25*(vote(l[k])-vote(h[k]));
            }
        }
        if(!learn){n++;active+=(a.n>a0)+(b.n>b0);}
    }
};
void trial(int seed,int N,double jitter){
    Random r(seed),q(seed+702323);
    double horizon[]={0,.25,1,2,4,8,16};
    Count c[7];
    for(int i=0;i<2*N;i++){
        Tape v(r);v.p[0].x*=.5;
        Site a[2];int initial[2];
        for(int u=0;u<2;u++){
            auto end=simulate(v,.30,.20,32,true,u,16);
            a[u]=v.p[1];a[u].x=end.phase[1];
            a[u].n=initial[u]=end.n[1];a[u].f-=32*a[u].n;
        }
        // Same independent stream for the two counterfactuals. Only B need
        // be propagated since each unit now returns to its own endpoint.
        double t=0,next=.6*q.u();
        for(int j=0;j<7;j++){
            while(t<horizon[j]){
                double z=min(next,horizon[j]);
                for(auto& b:a){
                    b.x=min(1.,b.x+(z-t)*b.rate());
                    if(z==next && b.x>=1-eps){
                        b.n++;b.x=0;b.f-=32;
                        assert(b.f>0);
                    }
                    assert(b.f+32*b.n==776);
                }
                t=z;if(z==next)next+=.30*(2+jitter*(q.sym()+q.sym()));
            }
            c[j].add(i<N,a[0],a[1],initial[0],initial[1]);
        }
    }
    for(int i=0;i<7;i++){
        auto& x=c[i];
        printf("%d %d %.2f %.2f %.6f %.6f %.6f %.6f\n",seed,N,jitter,horizon[i],x.active/(2.*N),x.sum[0]/N,x.sum[1]/N,x.sum[2]/N);
    }
}
int main(){
    puts("seed N jitter after_cut fraction_renewed B_progress B_count both");
    trial(321554,30000,.2);trial(147897,30000,.2);trial(321554,15000,0);
}
