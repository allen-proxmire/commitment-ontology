// Reuse the cubic matching priorities, then replay each copy separately.
#define CLOCK_CHECK
#include "../open_lane/port.cpp"
int main(){
    puts("open denominator test_stock neighbor_stock matches agreed_direction blocked_positive wrong_direction");
    for(bool open:{false,true})for(int denom:{16,128}){
        int sample[5][4]={};
        for(int s=0;s<48;s++){
            mt19937_64 rng(927913+s);
            vector<L> empty;
            auto hole=[&](L a){return find(empty.begin(),empty.end(),a)!=empty.end();};
            Clock c;c.x=(s+.5)/48;
            for(int t=1;t<=2048;t++){
                auto salt=rng();
                if(!hole(1)){empty.push_back(1);c.src++;}
                c.step(hole(0),1./denom,open,t);
                if((c.h==1 || (open && c.h==2)) && !hole(0))empty.push_back(0);
                assert(2*int(empty.size())+(open?-(c.h%2==0):(c.h==2))==2*c.src+c.paid);
                L other=move_site(0,salt);
                if(other!=0)sample[c.h][hole(other)?1:3]++;
                for(auto &p:empty){
                    auto q=move_site(p,salt);
                    if(q || open || c.h!=2)p=q;
                }
            }
        }
        for(int a=1;a<=4;a++)for(int b:{1,3})if(sample[a][b]){
            int cap=open?4:3,direction=(a>b)-(a<b);
            bool send=a-2>=1 && b+2<=3,receive=b-2>=1 && a+2<=cap;
            int actual=int(send)-int(receive);
            assert(!(send && receive));
            printf("%d %d %.1f %.1f %d %d %d %d\n",open,denom,.5*a,.5*b,sample[a][b],
                actual==direction,actual==0 && direction!=0,actual*direction<0);
        }
    }
}
