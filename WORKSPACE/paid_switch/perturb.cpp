#include "model.hpp"
int main(){
    puts("gate flip_after n changed_B next_source changed_by_8 any_winner_by_8 next_B same_B_lag_high same_B_lag_low");
    for(int gate:{0,1,2,3})for(int f:{33,46,63,64,75}){
        double n=0,c=0,nn=0,times=0,which=0,bb=0,same[]={0.,0.};
        sample(48,2,[&](Start s){
            Setup k{1,8,gate,8,0,0,true,1};
            Trial a(s,k);k.flip=f;Trial b(s,k);
            auto u=a.logs[f],v=b.logs[f];
            assert(u.arrival==v.arrival && u.ready==v.ready && u.side!=v.side);
            n++;c+=u.paid!=v.paid;bb+=a.logs[f+1].paid!=b.logs[f+1].paid;
            same[s.h]+=u.paid==v.paid;
            int i=0;
            while(a.draws[i].t<u.arrival){
                assert(a.draws[i].t==b.draws[i].t && a.draws[i].who==b.draws[i].who);
                i++;
            }
            nn+=a.draws[i].t!=b.draws[i].t;
            bool shift=false,other=false;
            for(int j=i;j<i+8;j++){
                shift|=a.draws.at(j).t!=b.draws.at(j).t;other|=a.draws[j].who!=b.draws[j].who;
            }
            times+=shift;which+=other;
        },152194);
        printf("%d %d %.0f %.6f %.6f %.6f %.6f %.6f %.6f %.6f\n",gate,f,n,c/n,nn/n,times/n,which/n,bb/n,2*same[1]/n,2*same[0]/n);
    }
}
