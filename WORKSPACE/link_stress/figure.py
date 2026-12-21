"""Two different limits on the same pair. Uses event-level results."""
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from asymmetric import start, advance, cases
from supply import run
mpl.rcParams.update({'svg.hashsalt':'unequal-masses','svg.fonttype':'none',
 'font.family':'DejaVu Sans','font.size':10,'text.color':'#162e44',
 'axes.labelcolor':'#30465b','xtick.color':'#30465b','ytick.color':'#30465b'})
fig=plt.figure(figsize=(12.5,6.2))
fig.text(.065,.913,'A bounded relationship can still run short',size=21,weight='bold')
fig.text(.065,.844,'The two ends have masses 4 and 16. Both start with 2 units of free supply. The inward pull is assumed.',size=12)
a=fig.add_axes([.084,.27,.36,.427]); b=fig.add_axes([.575,.27,.36,.427])
teal,orange,blue='#006e68','#ad4821','#4767a1'
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color='#dce4ed')
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=6)
    ax.set_xlim(0,13)
    ax.set_xlabel('Elapsed time (model units)')
a.set(ylim=(.9,1.15),yticks=[.9,.95,1,1.05,1.1,1.15],ylabel='Separation')
a.set_title('Motion with the trial pull',pad=16,loc='left',weight='bold',fontsize=14)
b.set_title('Supply at each end',pad=16,loc='left',weight='bold',fontsize=14)
b.set(ylim=(.3,2.1),yticks=[.5,1.,1.5,2],ylabel='Free units')
args=cases['mass only']
row,seen=run(args,k=.05)
ends,rays=start(**args)
t=0.
while t<13:
    xs=np.linspace(0,1,61); p=1-2*xs
    length=1+sum((z.E-np.hypot(z.m,p))/2 for z in ends)
    ts=t+xs
    a.plot(ts,length,lw=1.85,color='#a4b5c1')
    a.plot(ts[ts<=row[0]],length[ts<=row[0]],lw=2.2,color=teal)
    t+=advance(ends,rays,2.)[0]
for ax in (a,b):ax.axvline(row[0],ls='--',color=orange,lw=1.4)
a.text(9.54,.931,'Ideal motion\nif refueled',color='#52687c',size=9.6)
a.text(.12,1.115,'One paired flight per unit of time',color=teal,weight='bold',size=10)
for i,c in [(1,teal),(2,blue)]:
    b.plot(seen[:,0],seen[:,i],'-o',color=c,lw=2.1,ms=4)
b.axhline(.5,color=orange,lw=1.5,ls=':')
b.text(.18,.55,'Minimum per end',weight='bold',color=orange)
b.text(9.56,1.22,'1.26 left',weight='bold',color=teal)
b.text(9.56,.66,'0.50 right',weight='bold',color=blue)
fig.text(.085,.116,'The pair could keep moving mechanically.',size=11,weight='bold')
fig.text(.085,.057,'The gray line extends the same motion past the cutoff.',size=10)
fig.text(.575,.116,'The right end reaches its limit first.',size=11,weight='bold')
fig.text(.575,.057,'At slow redistribution (0.05), 1.76 units remain in total.',size=10)
fig.savefig('limits.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=90)
