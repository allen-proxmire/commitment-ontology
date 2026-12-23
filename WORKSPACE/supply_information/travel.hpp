#pragma once
#include "path.hpp"
#include <cstdlib>
// Layout 0 midpoint, 1 stationary unknown, 2 changing, 3 faster changes,
// 4 intermediate route lengths, 5 changing with reversed recurrent schedule.
inline void layout(Path& z,int seed,int style){
    RNG r(seed+9302013);
    constexpr double pos[]={.125,.50,.875};
    constexpr double extra[]={.25,.375,.625,.75};
    int ix=r.g()%3;
    if(style==0)return;
    if(style==1){z.p=pos[ix];return;}
    z.period=style==3?.50:1.25;
    for(double& x:z.route){
        if(style==4)x=extra[r.g()%4];
        else x=pos[ix];
        ix=(ix+(style==5?2:1+int(r.g()%2)))%3;
    }
}
