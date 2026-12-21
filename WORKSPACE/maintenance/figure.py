"""Run after web.py, scale.py and coupled.py."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
mpl.rcParams.update({'svg.hashsalt':'co-maintenance','svg.fonttype':'none',
                     'font.family':'DejaVu Sans','font.size':11,'text.color':'#142e40',
                     'axes.labelcolor':'#304956','xtick.color':'#304956','ytick.color':'#304956'})
blue,orange='#006e79','#b94b24'
fig,(a,b)=plt.subplots(1,2,figsize=(11.3,4.9),gridspec_kw={'width_ratios':[1,1.13]})
fig.subplots_adjust(left=.08,right=.975,top=.72,bottom=.20,wspace=.36)
fig.text(.06,.905,'What changes when possibility can move?',fontsize=19,weight='bold')
fig.text(.06,.833,'The same starting times can hide different exchange rules. Distance estimates depend on calibration.',fontsize=11)
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=6)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#dde6e6')
lines=Path('coupled.txt').read_text().splitlines()
pairs=[list(map(float,lines[1].split()[:2])),list(map(float,lines[6].split()[1:3])),
       list(map(float,lines[-1].split()[3:5]))]
for i,(y,label) in enumerate(zip(np.array(pairs).T,['Slower clock','Faster clock'])):
    bar=a.bar(np.arange(3)+.18*(2*i-1),y,.335,label=label,color=[blue,orange][i])
    a.bar_label(bar,fmt='%g',padding=3,fontsize=9)
a.set_ylim(0,30)
a.set_xticks(range(3),['Stock fixed\nboth rules','Relaxed\ntwo shares','Relaxed\nclock + share'])
a.set_title('Mean time for 16 hops',loc='left',weight='bold')
a.set_ylabel('Reference ticks')
a.legend(loc='upper center',bbox_to_anchor=(.5,-.22),ncol=2,frameon=False,fontsize=10)
summary=[float(x.split()[-2])*100 for x in Path("web.txt").read_text().splitlines() if x.startswith("summary")]
frozen=[float(x.split()[-1])*100 for x in Path('scale.txt').read_text().splitlines()]
start=np.array(summary).reshape(2,3,2)[:,0,:].flatten()
new=np.array(summary).reshape(2,3,2)[:,2,:].flatten()
old=np.array(frozen).reshape(4,3)[:,-1]
for i,(s,n,o) in enumerate(zip(start,new,old)):
    for val,c,name in [(n,blue,'Recalibrated'),(o,orange,'Scale fixed')]:
        b.plot([i-.25,i+.23],[s,val],color=c,lw=2)
        b.scatter(i+.23,val,s=42,color=c,label=name if i==0 else None,zorder=4)
        b.text(i+.23+(.1 if i<2 and c==orange else 0),val+(1.2 if c==orange else -2.2),f'{val:.1f}%',ha='center',fontsize=9,color=c)
    b.scatter(i-.25,s,color='#34485b',s=30,zorder=5)
b.set_xticks(range(4),['Jittered\nunion','Jittered\nmutual','Thinned\nunion','Thinned\nmutual'])
b.set(xlim=(-.52,3.58),ylim=(0,25),ylabel='Median RMS error (%)')
b.set_title('Coarse to fine spacing',loc='left',weight='bold')
b.legend(loc='upper center',bbox_to_anchor=(.5,-.22),ncol=2,frameon=False,fontsize=10)
fig.savefig('comparison.svg',metadata={'Date':None})
