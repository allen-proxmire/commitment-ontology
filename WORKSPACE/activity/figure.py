"""Plot limits from the reachability search without joining across the endpoint jump."""
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
ink='#1C364F';teal='#00695E';rust='#B6411D';pale='#D9E4EA'
mpl.rcParams.update({'svg.hashsalt':'activity','svg.fonttype':'none','font.size':10,
    'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#97A8B2',
    'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink})
rows=Path('continuity.txt').read_text().splitlines()
p=np.array([r.split()[1:] for r in rows if r.startswith('curve ')],float)
a,b=np.array([r.split() for r in rows if r.startswith(('250 250 0.999 ','250 250 1.0 '))],float)
assert p.shape==(101,5) and a[3]==b[3]==74
fig,(u,v)=plt.subplots(1,2,figsize=(12.4,4.9))
fig.subplots_adjust(left=.065,right=.966,bottom=.24,top=.76,wspace=.49)
u.plot(p[:,0]*100,p[:,1],color=teal,lw=2.8)
u.plot(p[:-1,0]*100,p[:-1,2],color=rust,lw=2.8)
u.scatter(100,22,color='white',edgecolor=rust,s=42,lw=1.7,zorder=4)
u.scatter(100,72,color=rust,s=46,zorder=4)
u.axvline(100,color=rust,ls=':',lw=1.3,zorder=0)
u.text(4,62,'Longest service',color=teal,weight='bold')
u.text(6,26,'Last one-way choice',color=rust,weight='bold')
u.annotate('72 at full credit',(100,72),(57,48),color=rust,
           arrowprops={'arrowstyle':'->','color':rust},weight='bold')
u.set(xlim=(-1,104),ylim=(0,80),xticks=(0,20,40,60,80,100),xlabel='Hold credited from arrival (%)',ylabel='Time in flight-duration units')
u.grid(axis='y',color=pale)
u.set_title('Service can outlast a choice',loc='left',weight='bold',pad=30)
u.text(0,1.07,'The final point depends on immediate reuse.',transform=u.transAxes)
labels=['Service ends','One-way choice','Reply may wait','Immediate reply']
for y,k in enumerate([3,4,9,8]):
    x,z=a[k],b[k]
    v.plot([x,z],[y,y],color='#B6C9D5',lw=4)
    v.scatter(x,y,s=55,facecolors='white',edgecolors=ink,lw=1.7,zorder=4)
    v.scatter(z,y,s=32,color=teal,zorder=5)
    if z-x>5:
        v.text(x-2,y,f'{x:g}',ha='right',va='center')
        v.text(z+2,y,f'{z:g}',color=teal,ha='left',va='center',weight='bold')
    else:
        v.text(x-2,y,'74 for both' if y==0 else '19.99 → 20',ha='right',va='center')
v.set(xlim=(-7,80),ylim=(3.55,-.55),xticks=(0,20,40,60,80),yticks=range(4),yticklabels=labels,xlabel='Time of the last arrival or last message start')
v.spines['left'].set_visible(False);v.tick_params(axis='y',length=0,pad=12)
v.set_title('What changes at the handoff?',loc='left',weight='bold',pad=30)
v.text(0,1.07,'Both messages and replies must be affordable.',transform=v.transAxes)
v.legend(handles=[Line2D([],[],marker='o',ls='',mfc='white',mec=ink,mew=1.6,label='99.9% credited'),
                  Line2D([],[],marker='o',ls='',color=teal,label='100% credited')],
         loc='lower center',bbox_to_anchor=(.5,-.46),ncol=2,frameon=False)
fig.text(.063,.045,'Five units total, one unit of travel time and one unit held.',fontsize=9.7)
fig.savefig('results.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=96)
