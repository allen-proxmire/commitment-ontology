#include "star.hpp"
// B has just received C's first offer. Keep later C arrivals outside B
// until after both scoring times. No other link is interrupted.
struct Replay{
    Star s;double t,h;
    vector<double> rivals;
    Replay(const Star& base,bool reflect):s(base),t(s.now){
        s.take(0,1,reflect);s.check();
        bool found=s.next(t,14,rivals);assert(found);
        h=s.now-t;s.aside++;s.check();
    }
    bool free()const{return s.held[0]<0;}
    bool before(double target){
        assert(target>=h);
        while(s.next(t,t+target,rivals)){s.aside++;s.check();}
        return free();
    }
};
struct Row{
    double h,tau,width,early,H;
    int late(double x)const{return tau<x&&x<tau+width;}
    int loss(double x)const{return x<early;}
};
int main(){
    puts("seed leaves units out back N free unready gain loss shifted HH RH HR RR nwindow early late shuffled_early shuffled_late expected_early expected_late se_early se_late sum_shift");
    for(int seed:{193100000,194100000})for(int n:{2,5,9})for(int u:{1,2,3})
    for(double out:{.25,.40,.65})for(double back:{.25,.40,.65}){
        if(n!=2&&(out!=.4||back!=.4))continue;
        int N=10000,open=0,win=0,loss=0,moved=0,hh=0,rh=0,hr=0,rr=0;
        double shift=0;
        vector<Row> rows;
        for(int i=0;i<N;i++){
            double tape[17][2][64];
            Star s(n,u,.4,seed+i,tape);
            vector<double> ignore;
            bool first=s.next(4,10,ignore);assert(first);
            if(s.held[0]>=0)continue;
            open++;
            for(int dir:{0,1}){
                assert(s.seq[1][dir]<55);
                for(int k=s.seq[1][dir];k<64;k++)tape[1][dir][k]*=(dir?out:back)/.4;
            }
            Replay a(s,false),b(s,true);
            bool A=a.free(),B=b.free();
            win+=A&&!B;loss+=!A&&B;
            hh+=A;rr+=B;moved+=abs(a.h-b.h)>1e-9;shift+=a.h-b.h;
            auto earlier=[&](bool reflect,double when){
                Star z=s;z.take(0,1,reflect);
                bool premature=z.next(s.now,when,ignore);assert(!premature);
                return z.held[0]<0;
            };
            if(a.s.now<b.s.now){rh+=earlier(true,a.s.now);hr+=a.before(b.h);}
            else if(b.s.now<a.s.now){hr+=earlier(false,b.s.now);rh+=b.before(a.h);}
            else {rh+=B;hr+=A;}
            if(s.a[0].x>=1-eps)continue;
            Window w(s.a[0]);
            if(a.s.now<s.now+w.horizon)a.before(w.horizon);
            assert(a.s.seq[1][0]<64&&a.s.seq[1][1]<64);
            double early=w.tau;
            for(double v:a.rivals)early=min(early,v);
            Row z{a.h,w.tau,w.width(a.rivals),early,w.horizon};
            assert(z.width>=0&&z.tau+z.width<=z.H+eps);
            if(a.h<w.horizon){
                bool p=accepts(s.a[0],a.rivals,a.h,true);
                bool q=accepts(s.a[0],a.rivals,a.h,false);
                assert(p==A&&z.late(a.h)==(p&&!q)&&(!z.loss(a.h)||(!p&&q)));
            }
            rows.push_back(z);
        }
        // Swap complete next-offer gaps in disjoint pairs. Also integrate over all permutations.
        int k=rows.size(),e=0,l=0,se=0,sl=0;
        vector<double> gaps;
        for(auto z:rows)gaps.push_back(z.h);
        sort(gaps.begin(),gaps.end());
        auto rank=[&](double x){return lower_bound(gaps.begin(),gaps.end(),x)-gaps.begin();};
        double ee=0,el=0,sq[2]{},sum[2]{};
        int pairs=k/2;
        for(int i=0;i<k;i++){
            auto z=rows[i];double x=rows[(i^1)<k?(i^1):i].h;
            e+=z.loss(z.h);l+=z.late(z.h);se+=z.loss(x);sl+=z.late(x);
            ee+=double(rank(z.early))/k;el+=double(rank(z.tau+z.width)-rank(z.tau))/k;
            if(i%2){
                auto v=rows[i-1];
                int de=z.loss(z.h)+v.loss(x)-z.loss(x)-v.loss(z.h);
                int dl=z.late(z.h)+v.late(x)-z.late(x)-v.late(z.h);
                sum[0]+=de;sum[1]+=dl;sq[0]+=de*de;sq[1]+=dl*dl;
            }
        }
        printf("%d %d %d %.2f %.2f %d %d %d %d %d %d %d %d %d %d %d %d %d %d %d %.3f %.3f",seed,n,u,out,back,N,open,k,win,loss,moved,hh,rh,hr,rr,k,e,l,se,sl,ee,el);
        for(int j:{0,1})printf(" %.3f",sqrt((sq[j]-sum[j]*sum[j]/pairs)*pairs/(pairs-1)));
        printf(" %.6f\n",shift);
    }
}
