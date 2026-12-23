#include "route.hpp"
int main(){
    puts("position policy N physically_identical");
    for(double p:{.125,.50,.875})for(int rule:{0,252,255}){
        int exact=0;
        for(int n=0;n<2000;n++){
            Path z(2455011+n,p,rule),w=z;w.erase=true;
            z.simulate();w.simulate();
            assert(z.m==w.m && z.limited==w.limited && z.choices==w.choices && z.t==w.t && z.bills==w.bills);
            for(int i=0;i<3;i++)assert(z.a[i].f==w.a[i].f&&z.a[i].x==w.a[i].x&&z.a[i].n==w.a[i].n);
            for(int i=1;i<=z.choices;i++)assert(z.cell[i]==w.cell[i]&&z.action[i]==w.action[i]);
            for(int i=0;i<z.m;i++)assert(z.v[i].to==w.v[i].to&&z.v[i].time==w.v[i].time&&z.v[i].tail==w.v[i].tail);
            exact++;
        }
        printf("%.3f %d 2000 %d\n",p,rule,exact);
    }
}
