"""Plot a waiting-time diagnostic and the conserved transfer paths."""
from pathlib import Path
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from transport import build,F
mpl.rcParams.update({'svg.hashsalt':'passage-counts','svg.fonttype':'none',
 'font.family':'DejaVu Sans','font.size':11,'text.color':'#162e44',
 'axes.labelcolor':'#30465b','xtick.color':'#30465b','ytick.color':'#30465b'})
fig=plt.figure(figsize=(12.8,6.65))
fig.text(.056,.92,'Counting passages and tracing energy',size=22,weight='bold')
fig.text(.056,.853,'Two model tests. The left tracks returns to balance. The right follows an actual transfer after a local decision.',size=12)
a=fig.add_axes([.085,.285,.34,.418])
b=fig.add_axes([.577,.285,.38,.418])
teal,orange,blue='#006e68','#ad4821','#4767a1'
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color='#dce4ed')
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=6)
a.set_title('After the split leaves 2–2',pad=16,loc='left',weight='bold',fontsize=13)
b.set_title('If the right site is selected',pad=16,loc='left',weight='bold',fontsize=13)
data=np.array([list(map(float,x.split())) for x in Path('observation.txt').read_text().splitlines()[2:8]])[:5]
for i,c in ((1,teal),(2,orange)):
    a.plot(data[:,0],100*data[:,i],marker='o',lw=2.5,ms=6,color=c)
a.text(1,11.53,'Count finished attempts',color=orange,weight='bold')
a.text(1.25,6.85,'Count each passage',color=teal,weight='bold')
a.set(xlim=(-.12,4.12),ylim=(4.5,12.5),xticks=range(5),yticks=[5,7,9,11],
      xlabel='Counts since leaving balance',ylabel='Chance of return on next count (%)')
paths,_=build(F(1,2),1)
for z in paths:
    t0=0 if z.begin is None else float(z.begin)
    t1=6 if z.end is None else float(z.end)
    if t0>=t1: continue
    c,lw,ls='#9ba9b5',1.4,'-'
    if z.name=='signal': c,lw,ls=blue,2,'--'
    if z.name in ('inner','outer','return'): c,lw=teal,3.3
    xx=[float(z.at(F(t0))),float(z.at(F(t1)))]
    b.plot(xx,[t0,t1],color=c,lw=lw,ls=ls)
b.scatter([0,-1,3,1,-3],[0,3,3,5,5],s=38,c=[blue]+[teal]*4,zorder=4)
b.text(-2.48,1.35,'News',color=blue,ha='center',weight='bold')
b.text(1.28,5.45,'Arrival',color=teal,weight='bold')
b.text(-2.95,3.4,'Release',color=teal,weight='bold')
b.set(xlim=(-4.1,4.1),ylim=(-.18,6.1),xticks=[-3,-1,0,1,3],xticklabels=['Helper','Left','Hub','Right','Helper'],
      yticks=range(7),ylabel='Time (model units)',xlabel='Position along the line')
fig.text(.052,.124,'Both observers use the same four-unit process.',fontsize=10.5,weight='bold')
fig.text(.052,.065,'Only the observer counting passages sees the probability drop.',fontsize=10)
fig.text(.548,.124,'Time runs upward. The messages travel first.',fontsize=10.5,weight='bold')
fig.text(.548,.065,'Three energy pulses follow. The outer helpers absorb recoil.',fontsize=10)
fig.savefig('tests.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=90)
