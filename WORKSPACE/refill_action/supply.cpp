#include "network.hpp"
struct Split{int a,b,c;
    int code()const{return 100*a+10*b+c;}
};
struct Count{int n=0,w=0,l=0;};
int main(){
    puts("sample d budget split eligible retained gains losses selected");
    for(double d:{.3,.4}){
        vector<Split> choices;
        for(int q=6;q<=9;q++)for(int c=0;c<=q-2;c++)
            for(int a=1;2*a<=q-c;a++)choices.push_back({a,q-c-a,c});
        int best[10][2]{};
        for(int pass:{0,1,2}){
            vector<int> ids;
            for(int j=0;j<6000;j++){
                int id=pass?103100000+pass*2000000+j:(j<3000?732810+j:882914+j-3000);
                if(chain(experiment(id,0,d),1))ids.push_back(id);
            }
            int high[10][2]{};
            vector<vector<int>> scores;
            for(auto v:choices){
                int n=0,q=v.a+v.b+v.c,linked=v.c>0;
                vector<int> y;
                for(int id:ids){
                    Track h=experiment(id,8,d,0,0,0,v.a,v.b,v.c);
                    assert(!h.dry&&chain(h,1));
                    int yes=chain(h,9);y.push_back(yes);n+=yes;
                }
                if(pass==0&&(!best[q][linked]||n>high[q][linked])){
                    high[q][linked]=n;best[q][linked]=v.code();
                }
                scores.push_back(y);
            }
            for(size_t i=0;i<choices.size();i++){
                auto v=choices[i];int q=v.a+v.b+v.c;
                size_t j=0;
                while(choices.at(j).code()!=best[q][0])j++;
                Count z;
                for(size_t r=0;r<ids.size();r++){
                    int a=scores[i][r],b=scores[j][r];
                    z.n+=a;z.w+=a&&!b;z.l+=b&&!a;
                }
                printf("%d %.2f %d %d %zu %d %d %d %d\n",pass,d,12+q,v.code(),ids.size(),z.n,z.w,z.l,
                    v.code()==best[q][v.c>0]);
            }
        }
    }
}
