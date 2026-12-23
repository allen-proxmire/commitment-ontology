#include "travel.hpp"
// Same first action. Vary only the second. All subsequent offers are immediate.
struct Trial{
    int x,fill,gap,spare,hit[2];
    Trial(int seed,int style,int first,int cost=0){
        Path a(seed,.5,0),b(seed,.5,0);
        for(Path* z:{&a,&b}){
            z->gapCost=cost;
            z->rule=258;z->script[1]=first;z->script[2]=(z==&b);
            layout(*z,seed,style);z->simulate();
        }
        assert(a.atFill==b.atFill&&a.secondX==b.secondX&&a.secondF==b.secondF);
        x=a.secondX;fill=a.atFill;gap=a.arrivalGap;spare=a.secondF%U;
        hit[0]=a.hits;hit[1]=b.hits;
        if(x<0)assert(hit[0]==hit[1]);
    }
};
struct Rule{
    int key=0,bits=0,wait[64]{},score=0;
    int group(const Trial& t)const{
        if(key==1)return (bits>>t.fill)&1;
        if(key==2)return t.fill;
        if(key==3)return min(15,t.gap/2);
        return 0;
    }
    int choose(const Trial& t)const{
        return t.x>=0 && t.spare>=64 && ((wait[group(t)]>>t.x)&1);
    }
    void train(const vector<Trial>& rows){
        int n[64][8]{},gain[64][8]{};
        for(auto& t:rows)if(t.x>=0&&t.spare>=64){
            int v=group(t);
            n[v][t.x]++;gain[v][t.x]+=t.hit[1]-t.hit[0];
        }
        for(int i=0;i<64;i++)for(int j=0;j<8;j++)if(gain[i][j]>.02*n[i][j]){
            wait[i]|=1<<j;score+=gain[i][j];
        }
    }
};
int main(){
    for(int style:{0,2})for(int first:{0,1}){
        vector<Trial> fit;
        for(int j=0;j<20000;j++)fit.emplace_back(72315000+j,style,first);
        Rule r[4];
        for(int k=0;k<4;k++)for(int b=0;b<(k==1?128:1);b++){
            Rule q;q.key=k;q.bits=b;q.train(fit);
            if(b==0||q.score>r[k].score)r[k]=q;
        }
        printf("layout %d first_wait %d bit_mask %d phase_mask %d bit_masks %d %d\n",
               style,first,r[1].bits,r[0].wait[0],r[1].wait[0],r[1].wait[1]);
        puts("seed rule hits per_start vs_phase SE");
        int N=20000;
        for(int seed:{73521000,75175000}){
            double hits[6]{},sq[6]{};
            for(int j=0;j<N;j++){
                Trial t(seed+j,style,first),paid(seed+j,style,first,1);
                int v[]={t.hit[r[0].choose(t)],t.hit[r[1].choose(t)],t.hit[r[2].choose(t)],
                         t.hit[r[3].choose(t)],paid.hit[r[1].choose(paid)],t.hit[0]};
                for(int k=0;k<6;k++){hits[k]+=v[k];sq[k]+=pow(v[k]-v[0],2);}
            }
            for(int k=0;k<6;k++){
                double delta=(hits[k]-hits[0])/N;
                printf("%d %d %.0f %.6f %.6f %.6f\n",seed,k,hits[k],hits[k]/N,delta,
                       sqrt(max(0.,sq[k]/N-delta*delta)/(N-1)));
            }
        }
    }
}
