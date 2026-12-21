"""Graphs made from timing.txt and field.txt."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
mpl.rcParams.update({'svg.hashsalt':'arrival_order','svg.fonttype':'none','font.size':11,
                      'axes.spines.top':False,'axes.spines.right':False,
                      'axes.edgecolor':'#98abb6','text.color':'#132f44',
                      'axes.labelcolor':'#132f44','xtick.color':'#132f44',
                      'ytick.color':'#132f44'})
green='#007067';navy='#21496e';rust='#b14b2b'
rows=[x.split() for x in Path('timing.txt').read_text().splitlines() if ' 3000000 ' in x]
field=np.array([x.split() for x in Path('field.txt').read_text().splitlines()
                if x[0].isdigit() and len(x.split())==12],float)
fig,(p,q)=plt.subplots(1,2,figsize=(11.8,4.85))
fig.subplots_adjust(left=.11,right=.97,top=.78,bottom=.21,wspace=.35)
names=['phase','running','own','context']
labels=['Arrival phases','One count','Own stock','Local stocks']
p.axvline(np.log(2)/30,ls='--',c='#46596e',lw=1.6,zorder=0)
for j,(c,marker,label) in enumerate([(rust,'o','8 to 4'),(green,'s','4 to 2')]):
    values=[float(next(r for r in rows if r[0]==name)[8+j]) for name in names]
    p.scatter(values,np.arange(4)[::-1]+.18*(.5-j),s=58,marker=marker,c=c,label=label)
p.set(yticks=range(4),yticklabels=labels[::-1],xlim=(0,.135),ylim=(-.55,3.5),xticks=[0,.03,.06,.09,.12],
      xlabel='Mean net transfer per decision at 8–4–2')
p.legend(frameon=False,loc='lower right')
p.set_title('Do the two links agree?',loc='left',pad=27,weight='bold')
p.text(0,1.05,'Dashed line shows the common P1 target',transform=p.transAxes)
for k,c,m,label in [(5,green,'o','5 transfers'),(40,navy,'s','40 transfers'),(1,rust,'^','Continuous')]:
    data=field[field[:,5]==k]
    assert len(data)==7
    q.plot(data[:,0],data[:,4 if k==1 else 6],marker=m,c=c,label=label,lw=2)
q.set(xlabel='Separation in hops',ylabel='Squared flux cost',xticks=np.arange(2,13,2),ylim=(0,3))
q.legend(loc='upper left',frameon=False)
q.set_title('How much spreading is possible?',loc='left',pad=27,weight='bold')
q.text(0,1.05,'All background links remain available',transform=q.transAxes)
for ax in (p,q):
    ax.set_axisbelow(True);ax.grid(axis='y',color='#d9e5e7')
fig.text(.11,.045,'Each rule ran for 3 million decisions. Visits to 8–4–2 varied.',fontsize=9.5)
fig.text(.605,.045,'One whole transfer per time unit on average.',fontsize=9.5)
fig.savefig('comparisons.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=94)
