"""Signed progress across the matched pair and recombination sweep."""
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from interference import encode,ports
from echo import verify,root
import numpy as np

mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'co-echo',
                     'font.family':'DejaVu Sans','font.size':10})
ink,blue,orange,gray='#172F45','#225794','#B44819','#526774'
fig,axes=plt.subplots(1,2,figsize=(11.3,4.8))
fig.subplots_adjust(left=.068,right=.963,top=.74,bottom=.24,wspace=.27)
fig.text(.045,.91,'Two paid renewals can leave the routes indistinguishable',fontsize=17,color=ink,weight='bold')
fig.text(.045,.845,'Tuned two-place model   /   Equal inputs, two completed transfers, no credit reset',color=gray,fontsize=11)
a,b=axes
for ax in axes:
    ax.tick_params(length=0,pad=7,colors=ink)
    ax.grid(axis='y',color='#DFE7ED')
    for spine in ax.spines.values():
        spine.set_visible(False)
for w,col,label in zip(verify(root()),(blue,orange),('Left then right','Right then left')):
    t,c=[1],[0.]
    for time,tag,free,credit,pending in w.events:
        if tag=='send':
            t.append(time)
            c.append(1 if previous[0]>free[0] else -1)
        t.append(time)
        c.append(credit)
        previous=free
    a.plot(t,c,color=col,lw=2.15,label=label)
a.set_yticks([-1,-.5,0,.5,1])
a.set_xticks([1.,1.25,1.5,1.75,2.,2.084],['1','1.25','1.50','1.75','','2.084'])
a.scatter([t[-1]],[0],color=ink,s=35,zorder=6)
a.set_title('Progress toward the next transfer',color=ink,loc='left',weight='bold',pad=12)
a.set_xlabel('Time in model units',color=gray,labelpad=8)
p=np.linspace(0,2*np.pi,361)
for kw,col,lab,ls in [({},blue,'No order copy','-'),({'copy':True},orange,'Order retained','--')]:
    b.plot(p,ports(encode(root(),**kw),p)[0],lw=2.5,ls=ls,color=col,label=lab)
b.set_title('Chance of leaving through port 1',color=ink,loc='left',weight='bold',pad=12)
b.set_yticks([0,.25,.5,.75,1])
b.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
b.set_xticks([0,np.pi/2,np.pi,3*np.pi/2,2*np.pi],['0°','90°','180°','270°','360°'])
b.set_xlabel('Relative phase at recombination',color=gray,labelpad=8)
for ax in axes:
    ax.legend(ncol=2,frameon=False,loc='upper center',bbox_to_anchor=(.5,-.25),labelcolor=ink)
fig.savefig('routes.svg',metadata={'Date':None})
if __name__=='__main__':
    import sys
    if '--preview' in sys.argv:
        fig.savefig('preview.png',dpi=100)
