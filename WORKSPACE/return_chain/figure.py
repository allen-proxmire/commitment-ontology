"""Compare matched routing orders and a phase-sensitive return."""
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
import numpy as np
from histories import orders
from chain import tail
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'return-chain',
    'font.family':'DejaVu Sans','font.size':11,'text.color':'#153242',
    'axes.labelcolor':'#254455','xtick.color':'#254455','ytick.color':'#254455'})
fig,axes=plt.subplots(1,2,figsize=(12,5.7))
fig.subplots_adjust(left=.078,bottom=.235,top=.71,right=.97,wspace=.37)
fig.text(.043,.91,'What can one returning photon tell us?',fontsize=19,weight='bold')
fig.text(.043,.84,'Two model tests with four recipients and equal source and first receiver linewidths.',fontsize=11)
navy,teal,rust='#31547c','#007663','#b74419'
for i,a in enumerate(axes):
    a.set_title(['A    Two routes with the same final state','B    Reading a shared change'][i],loc='left',weight='bold',fontsize=12,pad=14)
    a.spines[['top','right','left']].set_visible(False)
    a.tick_params(length=0,pad=5)
    a.set_axisbelow(True)
    a.grid(axis='y' if not i else 'x',color='#d9e3eb')
a,b=axes
for (name,seq),c,style in zip(orders(4).items(),[teal,rust],['-','--']):
    counts=np.zeros(4)
    marks=[0]
    for j in seq:
        counts[j]=1-counts[j]
        marks.append(counts.sum())
    a.step(range(9),marks,where='post',color=c,lw=2.6,ls=style,label=name.capitalize())
    a.scatter(range(9),marks,color=c,s=23,zorder=4)
a.set_xlim(-.2,8.2)
a.set_ylim(-.1,4.5)
a.set_xticks(range(9))
a.set_yticks(range(5))
a.legend(frameon=False,loc='upper left',fontsize=10)
a.set_xlabel('Completed conversions on the successful route',labelpad=9,fontsize=10)
a.set_ylabel('Recipients currently changed',labelpad=8)
y=[3,2,1,0]
vals=tail(2)*np.array([1.,.25,.25,1.])
b.barh(y,vals,color=[teal,rust,rust,navy],height=.58)
for j,q in zip(y,vals):
    b.text(q+.015,j,f'{q:.1%}',va='center',fontsize=10)
b.set_yticks(y,['Aligned','Location\nrecorded','Random\nphase','Known phase\ncorrected'],fontsize=10)
b.set_xticks(np.arange(0,1.01,.25),['0','25','50','75','100'])
b.set_xlim(0,1.06)
b.set_xlabel('Return signal per input photon (%)',labelpad=9,fontsize=10)
fig.text(.075,.064,'Both routes complete with probability 75.3%.',weight='bold',fontsize=10.5)
fig.text(.555,.064,'Two different causes give the same weak signal.',weight='bold',fontsize=10.5)
fig.savefig('returns.svg',metadata={'Date':None})
