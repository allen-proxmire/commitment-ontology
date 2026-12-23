// Remove either of two possible chords on the same fork. Both pay out at 0.
#define FORK_TEST
#include "links.cpp"
bool present(const Net& g,int end){
    for(int i=0;i<g.m;i++){
        Leg a=g.e[i];
        if((a.x==0 && a.y==end) || (a.y==0 && a.x==end))return true;
    }
    return false;
}
int main(){
    puts("portions delay_pct runs old_first fresh_first simultaneous neither ever_old ever_fresh both_ever old_final fresh_final");
    for(int r:{1,64})for(int p:{0,10}){
        int less=0,more=0,tie=0,nil=0,old=0,fresh=0,both=0,end1=0,end2=0;
        for(int j=0;j<N;j++){
            Net a(4,r,p,j+57531,false,4),b(4,r,p,j+57531,false,5);
            int x=T+1,y=T+1;
            for(int t=1;t<=T;t++){
                a.advance();b.advance();a.check(5,r,false);b.check(5,r,false);
                assert(a.spent==b.spent && a.m==b.m);
                for(int i=0;i<a.m;i++){
                    auto u=a.e[i],v=b.e[i];
                    assert(u.x==v.x && u.y==v.y && u.remaining==v.remaining);
                }
                if(present(a,4))x=min(x,t);
                if(present(a,5))y=min(y,t);
            }
            less+=x<y;more+=y<x;tie+=x==y && x<=T;nil+=min(x,y)>T;
            old+=x<=T;fresh+=y<=T;both+=max(x,y)<=T;end1+=present(a,4);end2+=present(a,5);
        }
        printf("%d %d %d %d %d %d %d %d %d %d %d %d\n",r,p,N,less,more,tie,nil,old,fresh,both,end1,end2);
    }
}
