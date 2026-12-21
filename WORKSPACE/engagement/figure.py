"""Render the saved timing and intervention comparisons."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np

mpl.rcParams.update({'svg.hashsalt':'engagement','svg.fonttype':'none',
    'text.color':'#172d46','axes.labelcolor':'#172d46','ytick.color':'#375169',
    'xtick.color':'#375169','font.size':10})
navy,sea,orange='#264970','#00796d','#b04426'
fig,axes=plt.subplots(1,2,figsize=(12,4.7))
fig.subplots_adjust(left=.06,right=.98,wspace=.21,bottom=.22,top=.74)
for ax in axes:
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=7)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#dce5ea')
def groups(ax,labels,series,colors,legend):
    x=np.arange(len(labels))
    for k,y in enumerate(series):
        bars=ax.bar(x+(k-.5)*.37,y,.34,color=colors[k],label=legend[k])
        ax.bar_label(bars,fmt='%g',padding=3,fontsize=9,color=colors[k])
    ax.set_xticks(x,labels)
    ax.legend(frameon=False,ncol=2,loc='lower left',bbox_to_anchor=(-.02,1.005))

a,b=axes
rows=[s.split() for s in Path('timing.txt').read_text().splitlines() if s.startswith('bounds 0.')]
rows=[r for r in rows if r[1]==r[2] and r[3]=='0' and float(r[1]) in (0,.01,.05,.1)]
groups(a,[r[1] for r in rows],[[float(r[k]) for r in rows] for k in (5,6)],
    [orange,sea],['Same instant','Staggered start'])
a.set_ylim(0,82)
a.set_xlabel('Maximum timing error per arrival and release',labelpad=12)
a.set_title('How late can a signal begin?',loc='left',fontsize=15,weight='bold',pad=46)
rows=[s.split() for s in Path('probe.txt').read_text().splitlines()]
rows=[r for r in rows if r[0]=='1.0' and r[1]=='phase']
groups(b,['Outbound\nspan','Span during\nhold','Holder during\nhold','Returning\nspan'],
       [[float(r[k]) for r in rows] for k in (4,5)],[navy,sea],['Change at A before return','Bright probability at return'])
b.set_ylim(0,1.15)
b.set_title('Where does a phase flip matter?',loc='left',fontsize=15,weight='bold',pad=46)
fig.text(.06,.047,'Five units, scheduled departures. Values show start time.',fontsize=10,color=navy)
fig.text(.565,.047,'Ideal coherence. Without a flip the bright probability is 1.',fontsize=10,color=navy)
fig.savefig('results.svg',metadata={'Date':None})
if __name__=='__main__' and '--preview' in __import__('sys').argv:
    fig.savefig('preview.png',dpi=93)
