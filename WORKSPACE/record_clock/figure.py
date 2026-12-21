"""Plot saved results. No simulations run here."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
mpl.rcParams.update({'svg.hashsalt':'record_clock','svg.fonttype':'none','font.size':10.5,
    'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#99acb7',
    'text.color':'#192f44','axes.labelcolor':'#192f44','xtick.color':'#192f44','ytick.color':'#192f44'})
teal='#007168';orange='#b54a22';blue='#234968'
fig,(p,q)=plt.subplots(1,2,figsize=(11.6,4.65))
fig.subplots_adjust(left=.083,right=.97,top=.77,bottom=.22,wspace=.31)
rows=[r.split() for r in Path('memory.txt').read_text().splitlines()]
x=[20,21,22,23,24,26]
for mode,c,m,label in [('chain',teal,'o','Repeat count'),('paid',orange,'s','Traffic expense')]:
    y=[max(float(r[6])*1000 for r in rows if r[:3]==[mode,'3',str(k)] and r[4]=='12000000') for k in x]
    p.plot(x,y,c=c,marker=m,lw=2.3,label=label)
p.axhline(1,c=blue,ls='--',lw=1.4)
p.set(xticks=x,xlabel='Bits read at each place',ylabel='Mean flow error per 1,000 decisions',ylim=(0,3.7))
p.legend(frameon=False)
p.set_title('How much history is enough?',loc='left',pad=27,weight='bold')
p.text(0,1.05,'Largest error over three starts, 12 million decisions',transform=p.transAxes)
d=np.array([r.split() for r in Path('window.txt').read_text().splitlines() if len(r.split())==5 and r[0].isdigit()],float)
assert len(d)==6
for idx,c,m,label in [(1,orange,'s','5 transfers'),(2,blue,'o','One per hop of separation'),(3,teal,'^','Two per hop of separation')]:
    q.plot(d[:,0],d[:,idx],c=c,marker=m,lw=2.3,label=label)
q.set(xticks=d[:,0],xlabel='Separation in hops',ylabel='Minimum squared flux cost',ylim=(0,3.4))
q.legend(frameon=False,loc='upper left',fontsize=9.5)
q.set_title('When does field cost rise?',loc='left',pad=27,weight='bold')
q.text(0,1.05,'Each point allows the routes to change',transform=q.transAxes)
for ax in (p,q):
    ax.set_axisbelow(True);ax.grid(axis='y',color='#dee7eb')
fig.text(.08,.042,'The dashed line marks the chosen flow tolerance.',fontsize=10)
fig.text(.582,.042,'The source sends one unit per time on average.',fontsize=10)
fig.savefig('results.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=95)
