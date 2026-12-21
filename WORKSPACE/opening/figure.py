"""Compare the origin of the first response and the overlap limit."""
import sys
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from phase import plan,T
from exchange import search

ink,green,blue,orange,grey='#142e46','#007768','#376c9e','#bb5127','#dce3ea'
mpl.rcParams.update({'svg.hashsalt':'opening','svg.fonttype':'none',
                     'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,
                     'ytick.color':ink,'font.size':10})
fig,(a,b)=plt.subplots(1,2,figsize=(12.3,5.15),gridspec_kw={'width_ratios':[1.28,1]})
fig.subplots_adjust(left=.083,right=.967,top=.75,bottom=.26,wspace=.24)
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=6)
    ax.set_axisbelow(True)
    ax.grid(axis='x',color='#e6edf0')
trips=plan()[:8]
for j,p in enumerate(trips):
    a.barh(j,1,left=p.start/T,height=.77,color=[green,blue][p.side])
    a.barh(j,.4,left=p.land/T,height=.77,color=grey)
    a.text(p.start/T+.5,j,f'{p.start/T:g}',color='white',ha='center',va='center',weight='bold')
a.set_yticks(range(len(trips)),['B sends' if p.side else 'A sends' for p in trips])
a.invert_yaxis()
a.set_xlabel('Time since the first launch',labelpad=11)
a.set_title('Both places follow the same rule',loc='left',weight='bold',size=14,pad=48)
a.legend(handles=[Patch(color=c,label=l) for c,l in [(green,'A in flight'),(blue,'B in flight'),(grey,'Processing')]],
         frameon=False,ncol=3,loc='lower left',bbox_to_anchor=(-.02,1.03))
x=[0,.30,1-1.4/3,.60]
for j,k in enumerate((2,3,4)):
    y=search(k)[0]
    color=[green,orange,ink][j]
    b.plot([x[j],x[j+1]],[y,y],color=color,lw=3)
    b.scatter([x[j],x[j+1]],[y,y],s=44,color=['white',color],edgecolor=color,linewidth=1.5,zorder=4)
    b.text((x[j]+x[j+1])/2,y+.8,str(y),ha='center',weight='bold',size=12,color=color)
b.scatter([0],[17],s=44,color=green,zorder=5)
b.axvline(.30,ls='--',lw=1,color=ink,alpha=.5)
b.set_ylim(0,20)
b.set_yticks([0,5,10,15,20])
b.set_xticks([0,.1,.2,.3,.4,.5,.6])
b.set_xlabel('Required overlap between consecutive flights',labelpad=11)
b.set_title('The limit on continuous crossings',loc='left',weight='bold',size=14,pad=48)
b.text(0,1.09,'Five units, flight time 1, processing time 0.40',transform=b.transAxes)
fig.text(.081,.035,'First eight flights. Numbers show departure times.',color=ink)
fig.text(.59,.035,'Fixed prices. Solid endpoints include the boundary.',color=ink)
fig.savefig('results.svg',metadata={'Date':None})
if '--preview' in sys.argv:fig.savefig('preview.png',dpi=92)
