"""Compare the first handoffs with the response rule held fixed."""
import sys
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from motion import route, audit

ink,blue,green,red,grey='#152f4c','#255e9b','#007568','#ab4025','#395871'
mpl.rcParams.update({'svg.hashsalt':'three-shadows','svg.fonttype':'none',
                     'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,
                     'ytick.color':ink,'font.size':11})
fig,axes=plt.subplots(2,1,figsize=(11.6,6.5))
fig.subplots_adjust(left=.155,right=.96,top=.77,bottom=.14,hspace=.6)
fig.text(.046,.91,'The same response rule, two different outcomes',fontsize=19,weight='bold')
fig.text(.046,.844,'Each bar marks a whole unit in motion. The first two travelers meet at 0.80.',fontsize=12,color=grey)
for ax,swap in zip(axes,(False,True)):
    path=route(swap=swap)
    n=audit(path)[0]
    ax.spines[:].set_visible(False)
    ax.set(xlim=(0,3.32),ylim=(-.52,3.55),yticks=[3,2,1,0],
           yticklabels=['A opens','B replies','B sends again','A responds'],
           xticks=[0,.5,1,1.5,2,2.5,3])
    ax.set_axisbelow(True)
    ax.grid(axis='x',color='#e0e8ee')
    ax.tick_params(length=0,pad=6)
    ax.axvline(.8,color=grey,lw=1.2,ls=':')
    for k,f in enumerate(path[:4]):
        t=float(f.start/100)
        end=float(f.land/100)
        col=(blue,green)[f.side]
        missed=k==3 and not swap
        ax.barh(3-k,end-t,height=.69,left=t,color='#f7e8e1' if missed else col,
                edgecolor=red if missed else col,ls='--' if missed else '-')
        s='Too late at 2.22' if missed else f'{t:.2f}  –  {end:.2f}'
        ax.text((end+t)/2,3-k,s,va='center',ha='center',color=red if missed else 'white',weight='bold')
    first=float(path[2].land)/100
    second=float(path[3].start)/100
    ax.axvspan(min(first,second),max(first,second),color=green if swap else red,alpha=.17,zorder=0)
    title='Exchange speeds' if swap else 'Pass through unchanged'
    ax.set_title(f'{title}    ·    {n} uninterrupted trips',loc='left',pad=10,weight='bold',fontsize=13)
    ax.text(2.38,1.75,'Overlap of 0.05' if swap else 'Gap of 0.20',color=green if swap else red,weight='bold',fontsize=12)
axes[-1].set_xlabel('Elapsed time')
fig.savefig('results.svg',metadata={'Date':None})
if '--preview' in sys.argv:
    fig.savefig('preview.png',dpi=105)
