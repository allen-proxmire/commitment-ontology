#define main clock_main
#include "../refill_clock/clocks.cpp"
#undef main
// Intervene only before the second decision. All times and labels are for scoring.
int main(int argc,char** argv){
    assert(argc==4&&sizeof(int)==4);
    int lo=atoi(argv[1]),n=atoi(argv[2]),style=atoi(argv[3]);
    for(int seed=lo;seed<lo+n;seed++){
        for(int k=0;k<8;k++){
            Path z(seed,.5,(k&&k!=7)?255:0);layout(z,seed,style);
            z.buffer=k==2;z.extra=k==3?.2:k==4?.8:k>=6?6:0;z.extraA=k==5?.8:0;
            z.simulate();
            int x=-1;
            if(z.atSecond>=0){
                Replay r;
                x=r.read(z,U+392,0,1);
                assert(z.after>=0&&z.from>=0);
                if(!z.vacant&&!z.after)assert(!z.atSecond);
            }
            int v[]={z.atSecond,z.secondX,x,z.passing,z.backlog,z.kind?1:(z.where?0:2),
                     z.vacant,z.after,z.from,z.countB,z.pre,z.blocked};
            assert(fwrite(v,sizeof(v),1,stdout)==1);
        }
    }
}
