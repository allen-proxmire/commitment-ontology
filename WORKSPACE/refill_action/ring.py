"""Extend the previous ring engine in a temporary build, retaining its checks."""
from pathlib import Path
import sys
s=Path('../refill_clock/groups.cpp').read_text().split('void compare(')[0]
def edit(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
edit('int dips=0','int missed=0,checked=0;int dips=0')
edit('int repeats=0){','int repeats=0,int left=0,int right=0,int across=0,double lag=0,double width=0){')
i=s.index('    // 0 sees')
j=s.index('    double dip')
s=s[:i]+'''    struct Check{double due;int site;bool paid;};
    deque<Check> queue;
    auto respond=[&](int i,bool paid){
        bool release=trigger==0?paid:a[i].x<width;
        if(i<L){
            h.checked+=paid;
            h.missed+=paid&&!release;
            h.falseDrops+=!paid&&release;
        }
        if(release)for(int j=0;j<sites;j++)if(occupied[i][j]){
            if(i<L&&!paid)h.falseUnits++;
            occupied[i][j]=false;send(i,j);
        }
    };
    auto drop=[&](int i,int before,bool paid){
        if(before-a[i].f!=32)return;
        if(lag&&i<L)queue.push_back({t+lag,i,paid});
        else respond(i,paid);
    };
'''+s[j:]
edit('        bool intervene=', '''        bool check=!queue.empty()&&queue.front().due<when;
        if(check)when=queue.front().due;
        bool intervene=''')
i=s.index('                // Common')
j=s.index('        }else if(work',i)
s=s[:i]+'''                assert(change==8);
                if(RNG(seed+2744184).u()<.5)swap(left,right);
                link(splice,1,6,t,left);link(splice,5,7,t,right);
                link(splice,6,7,t,across);
                retired-=(left+right+across)*U;
                assert(retired>=0);
            }
        }else if(check){
            auto event=queue.front();queue.pop_front();
            respond(event.site,event.paid);
'''+s[j:]
s="#include <deque>\n"+s
edit("int missed=0","bool dry=false;int released=0;int missed=0")
edit("if(i<L&&!paid)h.falseUnits++;","if(i<L){h.released++;if(!paid)h.falseUnits++;}")
edit("assert(s.f%U>=32);","if(s.f%U<32){h.dry=true;return h;}")
edit("assert(before%U>=amount+32);","if(before%U<amount+32){h.dry=true;return h;}")
Path(sys.argv[1],'network.hpp').write_text(s)
