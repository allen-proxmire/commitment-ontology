"""Reproduce the encounter scores and net flow comparison from saved results."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import sys

matplotlib.rcParams.update({'svg.hashsalt':'co-returns','svg.fonttype':'none',
                            'font.size':11,'text.color':'#183147','axes.labelcolor':'#183147',
                            'xtick.color':'#3b5366','ytick.color':'#3b5366'})
lines=Path('meetings.txt').read_text().split('n 8 shuffle score')[1].splitlines()[1:8]
rows=[list(map(float,row.split())) for row in lines]
assert rows[-1][0]==16
rates=[float(s.split(') ')[1].split()[0]) for s in Path('traffic.txt').read_text().splitlines()
       if s.startswith('equal stocks')]
assert len(rates)==2 and rates[0]>0>rates[1]
fig,(a,b)=plt.subplots(1,2,figsize=(12,5.4),gridspec_kw={'width_ratios':[1.07,1]})
fig.subplots_adjust(left=.07,right=.96,bottom=.22,top=.716,wspace=.32)
sea='#00796c'
rust='#ad4d21'
fig.text(.047,.90,'Same odds for one traveler, different behavior together',size=19,weight='bold')
fig.text(.047,.823,'Each pair trades places half the time. The difference is whether pairs share the same choice.',size=12)
for ax in (a,b):
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(pad=6,length=0)
    ax.set_axisbelow(True)
a.set_title('Average score for eight units',weight='bold',loc='left',pad=14,fontsize=12)
a.set(xlim=(-.5,16.5),xticks=[0,2,4,8,12,16],ylim=(.70,1.31),
      yticks=[.75,.9,1.05,1.2],xlabel='Rounds of neighbor encounters')
a.grid(axis='y',color='#d4dfe3')
a.axhline(341/280,color='#607b95',lw=1.4,ls=':')
for idx,c in [(2,sea),(3,rust)]:
    a.plot([v[0] for v in rows],[v[idx] for v in rows],color=c,lw=2.4,
           marker='o' if idx==2 else 's',ms=5)
a.text(6.5,1.25,'Full shuffle · 1.218',color='#526c84')
a.text(7,1.14,'Independent choices',color=sea,weight='bold')
a.text(7,.954,'Shared choice',color=rust,weight='bold')
b.set_title('Net trips per time at equal maintained stocks',weight='bold',loc='left',pad=14,fontsize=12)
b.set(xlim=(-.026,.026),ylim=(-.25,1.75),yticks=[],xticks=[-.02,0,.02],
      xticklabels=['0.02 toward A','0','0.02 toward B'])
b.axvline(0,color='#80939e',lw=1.3,zorder=0)
for y,c,msg,v in [(1,sea,'A independent, B shared',rates[0]),(0,rust,'A shared, B independent',rates[1])]:
    b.barh(y,v,color=c,height=.32)
    b.text(-.025,y+.27,msg,weight='bold',bbox=dict(facecolor='white',edgecolor='none',pad=1))
    b.text(v/2,y,f'{v:+.4f}',color='white',ha='center',va='center',weight='bold')
fig.text(.048,.056,'Left • All 40,320 orders tracked.     Right • A separate routing model, 12 runs of 4,000 trips per arrangement.',size=10)
fig.savefig('results.svg',metadata={'Date':None})
if '--preview' in sys.argv:
    fig.savefig('preview.png',dpi=100)
