#define MAP_ONLY
#include "census.cpp"
// At the end of the third round, expose or hide the cost of replenishment.
int main(){
    map<State,W> third;
    for(int a=0;a<q;a++)for(int c=0;c<q;c++)for(int b=0;b<108;b++)
    for(int o:{0,1})for(int p=0;p<3;p++){
        auto e=next_event({a,c,b,7,3,3,o},p);
        int w=e.winner;
        e=next_event(e.s);e=next_event(e.s);
        assert(e.s[4+w]==3 && e.s[5-w]==1);
        W u{};u[w]=1;add(third,e.s,u);
    }
    for(int d=0;d<=5;d++){
        map<int,W> obs[2],hit[2];Count changed=0,flags=0;
        for(auto& [s,w]:third){
            int bit[2],z[2];
            for(int flip=0;flip<2;flip++){
                State r=s;
                if(flip)swap(r[4],r[5]);
                int winner=next_event(r).winner;
                int extra=(r[4+winner]==1?d:0);
                auto e=next_event(r,0,3,1,extra);
                assert(e.winner==winner);
                z[flip]=e.rem;
                // Compute the immediate flag directly with the same event convention.
                int n=max(0,(q-1-r[winner])/r[3]);
                int before=advance_clock(r[2],3,n+32+winner+extra,108);
                bit[flip]=(before+7>=108);
                add(obs[flip],z[flip],w);add(hit[flip],bit[flip],w);
            }
            if(z[0]!=z[1])changed+=w[0]+w[1];
            if(bit[0]!=bit[1])flags+=w[0]+w[1];
        }
        printf("lag %d B changed %lld flag changed %lld B accuracy actual/swapped %.8f %.8f immediate accuracy %.8f %.8f\n",d,changed,flags,success(obs[0]),success(obs[1]),success(hit[0]),success(hit[1]));
    }
}
