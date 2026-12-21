"""Render the vacancy trace and the cost controls."""
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from lanes import itinerary
from vacancy import run
blue='#193A56';teal='#006F64';rust='#B33E19';pale='#DAE7EE'
mpl.rcParams.update({'svg.hashsalt':'shared','svg.fonttype':'none','font.size':10,
    'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#97A8B2',
    'text.color':blue,'axes.labelcolor':blue,'xtick.color':blue,'ytick.color':blue})
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.65))
fig.subplots_adjust(left=.07,bottom=.245,right=.973,top=.765,wspace=.28)
n=6
assert run(n,[1])==(1,12,1)
t,x,y=np.array(itinerary(n,0)).T
j=np.minimum(x,y)+1
grid=np.mgrid[0:24,1:7]
a.scatter(*grid.reshape(2,-1),marker='s',s=75,c=pale,edgecolors='none')
for mask,color,txt in [(x<y,teal,'Outward gap'),(x>y,rust,'Returning gap')]:
    a.scatter(t[mask],j[mask],marker='s',c=color,s=92,label=txt)
a.set(xticks=[0,4,8,12,16,20,23],yticks=range(1,7),xlim=(-.7,23.7),ylim=(.4,6.6),
      ylabel='Link from source',xlabel='Departure tick')
a.set_title('One traveler stays home',loc='left',weight='bold',pad=30)
a.text(0,1.07,'Each dark square has one crossing left. Pale squares have two.',fontsize=9.4,transform=a.transAxes)
a.legend(loc='lower center',bbox_to_anchor=(.5,-.43),ncol=2,frameon=False)
rows=[r.split() for r in Path('lanes.txt').read_text().splitlines()[2:]]
for rule,k,c,m,label in [('closed',1,rust,'o','All returns protected'),('one',2,blue,'s','One of two trips fits'),
                         ('one',1,teal,'D','One trip fits')]:
    a1=np.array([(int(r[0]),float(r[-2])) for r in rows if r[1]==rule and int(r[2])==k])
    b.plot(a1[:,0],a1[:,1],color=c,marker=m,ms=5,lw=2.2,label=label)
b.set(xlabel='Separation in hops',ylabel='Extra crossing expense per trip',
      xlim=(-4,264),xticks=(0,64,128,192,256),ylim=(-.8,16.5),yticks=(0,4,8,12,16))
b.set_axisbelow(True);b.grid(axis='y',color=pale)
b.legend(frameon=False,loc='upper left')
b.set_title('How much can existing traffic carry?',loc='left',weight='bold',pad=30)
b.text(0,1.07,'Trips per four ticks. Each extra crossing costs 0.03.',fontsize=9.4,transform=b.transAxes)
fig.text(.57,.042,'All three schedules keep paying for the underlying traffic.',fontsize=9.6)
fig.savefig('results.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=94)
