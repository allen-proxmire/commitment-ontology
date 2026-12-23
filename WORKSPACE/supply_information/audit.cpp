#include "original.hpp"
#include "travel.hpp"
int main(){
    for(int policy:{0,252,255}){
        int n=3000;
        for(int i=0;i<n;i++){
            Path a(68000000+i,.5,policy);OriginalPath b(68000000+i,.5,policy);
            a.simulate();b.simulate();
            assert(a.t==b.t&&a.hits==b.hits&&a.choices==b.choices&&a.limited==b.limited);
            for(int j=0;j<3;j++)assert(a.a[j].f==b.a[j].f&&a.a[j].x==b.a[j].x&&a.a[j].n==b.a[j].n);
            if(a.choices>=2)assert(a.secondX==b.cell[2]&&a.atSecond==b.atSecond);
            Path z(68000000+i,.5,policy);
            z.simulate(a.snapshot);
            if(a.observeF>=0){
                assert(!z.limited&&a.observeF==z.a[2].f);
                for(auto& s:z.a)s.move(z.arm+a.snapshot-z.t);
                assert(a.observeX==z.eighth(2)&&a.observeB==z.eighth(1)&&a.observePos==(z.a[1].f<U));
            }
        }
        printf("policy %d matched %d prior runs and all available snapshots\n",policy,n);
    }
}
