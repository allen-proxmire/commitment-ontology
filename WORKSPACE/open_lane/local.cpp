#include "network.hpp"
#include <deque>
#include <map>
#include <fstream>
using Hist=array<array<int,2>,2>;
struct Probe{
    map<int,Hist> hist;
    void put(int group,int key,int end){hist[key][group][end]++;}
    bool flag(int key,int m){
        auto v=hist[key][0];
        if(m==0)return v[1]*110>v[0];
        if(m==1)return v[1]>v[0];
        return v[1]>=5 && !v[0];
    }
    void show(){
        double total[2]{},yes[2]{},fit[2]{};
        for(auto &[k,m]:hist)for(int j:{0,1})fit[j]+=m[0][j];
        for(auto &[k,m]:hist){
            bool flag=m[0][1]*fit[0]>m[0][0]*fit[1];
            for(int j:{0,1}){total[j]+=m[1][j];if(flag)yes[j]+=m[1][j];}
        }
        printf(" %.0f %.0f %.6f %.6f %.6f %.6f\n",total[0],total[1],yes[1]/total[1],yes[0]/total[0],
            (yes[1]/total[1]+1-yes[0]/total[0])/2,yes[1]/max(1.,yes[1]+yes[0]));
    }
};
int main(){
    double tailLaw[2][513]{};ifstream in("law.txt");
    for(int j=0;j<2;j++)for(int i=1;i<=512;i++){int t,a;in>>t>>a>>tailLaw[j][i];assert(in && t==33+j && a==i);}
    fprintf(stderr,"rivals budget_or_retry rule calls hits recall precision raw one_bit known_onset\n");
    puts("rivals budget_or_retry features ongoing new hit false_alarm balanced precision");
    for(int count:{1,4,8})for(int variable:{0,1,2}){
        Probe probe[4];double ok[4]={},hits[3]={},calls[3]={},seen=0;
        double oracle=0;
        for(unsigned world=0;world<128;world++){
            mt19937 g(925831+world);
            auto fresh=[&](){
                return Start{int(g()%114),int(g()%114),0,int(g()%2),0,0,int(g()%2),int(1+2*(g()%2)),int(1+2*(g()%2)),unsigned(104+g()%49)};
            };
            Receiver z{int(g()%108),int(g()%3),int(g()%5),0};
            deque<Start> q;
            for(int i=0;i<count;i++)q.push_back(fresh());
            int tail=0,bit[4]={};
            for(int n=0;n<36;n++){
                int gap=999,best=-1;
                for(int i=0;i<count;i++){
                    auto& s=q[i];int t=max(0,(113-max(s.a,s.c))/(5+2*s.h));
                    if(t<gap){gap=t;best=i;}
                }
                for(int step=1;step<=gap;step++){
                    if(z.b<108)z.b+=3;
                    z.pos=(z.pos+1)%3;
                }
                for(auto& s:q){
                    if(s.a<114)s.a+=gap*(5+2*s.h);
                    if(s.c<114)s.c+=gap*(5+2*s.h);
                }
                auto s=q[best];q.erase(q.begin()+best);
                for(auto& rival:q){
                    if(rival.a<114)rival.a+=5+2*rival.h;
                    if(rival.c<114)rival.c+=5+2*rival.h;
                }
                Options k;if(variable==1)k.reserve=s.seed;
                if(variable==2){k.mode=1;k.fee=1;}
                mt19937_64 stream(607143+100*world+n);double u0=0;
                Link r(s,z,k,[&](int j,int,int a){
                    if(a==1)u0=(stream()>>11)*0x1p-53;
                    return u0<tailLaw[j][a];
                });
                assert(r.logs.size()>=80);
                int prev=-tail-gap;
                for(int i=0;i<int(r.logs.size());i++){
                    auto& u=r.logs[i];
                    int dt=u.arrival-prev;
                    int b=u.ready,bal=r.local[i][0],p=r.local[i][1];
                    assert((bal%2)==u.side && dt>=1 && bal>=1);
                    if(n>=4){
                        int basic=bal*6+p*2+b;
                        int keys[]={b*2+u.side,basic,dt,dt*100+basic};
                        for(int h=0;h<4;h++)probe[h].put(world>=64,keys[h],i==0);
                        if(world>=64){
                            for(int h=0;h<3;h++)if(probe[3].flag(keys[3],h)){
                                bit[h]=u.side;calls[h]++;hits[h]+=i==0;
                            }
                            if(i>=32 && i<80){
                                int raw=u.side==b;seen++;
                                for(int h=0;h<4;h++)ok[h]+=(raw^bit[h])==s.h;
                                oracle+=(raw^r.logs[0].side)==s.h;
                            }
                        }
                    }
                    prev=u.paid;
                }
                tail=r.end-prev;z=r.z;q.push_back(fresh());
            }
        }
        for(int h=0;h<3;h++)fprintf(stderr,"%d %d %d %.0f %.0f %.6f %.6f %.6f %.6f %.6f\n",count,variable,h,calls[h],hits[h],hits[h]/2048,hits[h]/max(1.,calls[h]),ok[3]/seen,ok[h]/seen,oracle/seen);
        for(int i=0;i<4;i++){printf("%d %d %d",count,variable,i);probe[i].show();}
    }
}
