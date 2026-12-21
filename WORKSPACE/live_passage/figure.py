"""Read the saved results so that plotting does not repeat the searches."""
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
mpl.rcParams.update({'svg.hashsalt':'live','svg.fonttype':'none','font.size':11,
                      'axes.spines.top':False,'axes.spines.right':False,
                      'axes.edgecolor':'#98abb6','text.color':'#132f44',
                      'axes.labelcolor':'#132f44','xtick.color':'#132f44',
                      'ytick.color':'#132f44'})
teal='#006d69';navy='#1b466a';rust='#b24f28'
rows=[x.split() for x in Path('income.txt').read_text().splitlines()[1:]]
t=[x.split() for x in Path('stream.txt').read_text().splitlines() if len(x.split())==8 and x.split()[0].isdigit()]
a=np.array(t,float)
fig,(p,q)=plt.subplots(1,2,figsize=(11.5,4.65))
fig.subplots_adjust(left=.075,right=.975,top=.78,bottom=.215,wspace=.26)
n=np.arange(2,7)
for choice,color,name in [('0.0145',teal,'Tight local budget'),('0.26',navy,'Full web')]:
    costs=[[float(r[13]) for r in rows if r[2]==choice and int(r[1])==i and r[4:7]==['keep','now','0']] for i in n]
    assert all(len(z)==(4 if choice=='0.0145' or i==3 else 1) for z,i in zip(costs,n))
    p.plot(n,[np.median(x) for x in costs],marker='o',color=color,lw=2.4,label=name)
    p.vlines(n,[min(x) for x in costs],[max(x) for x in costs],lw=2,color=color)
p.plot(n,n/2,color=rust,ls='--',lw=1.7,label='Two-route lower bound')
p.set(xlabel='Separation in hops',xticks=n,ylim=(0,6.2),ylabel='Squared flux cost')
p.legend(frameon=False,loc='upper left',fontsize=10)
p.set_title('A narrow route can last',loc='left',pad=27,weight='bold')
p.text(0,1.052,'Different funding and usage charges',transform=p.transAxes)
assert len(a)==8
for i,color,m,label in [(1,navy,'o','Left'),(2,teal,'s','Middle'),(3,rust,'^','Right')]:
    q.plot(a[:,0],a[:,i],marker=m,color=color,lw=2.3,label=label)
q.set_xscale('symlog',linthresh=1)
q.set(xticks=[0,1,10,100,1000],xticklabels=['0','1','10','100','1,000'],ylim=(1.5,8.5),xlabel='Completed decisions',ylabel='Mean available stock')
q.legend(frameon=False,loc='upper right',fontsize=10)
q.set_title('What happens after 8–4–2?',loc='left',pad=27,weight='bold')
q.text(0,1.052,'Same expected stocks with either protocol',transform=q.transAxes)
for ax in (p,q):
    ax.set_axisbelow(True);ax.grid(axis='y',color='#d9e5e7')
fig.text(.072,.048,'Points show medians. Vertical lines show the range.',fontsize=10)
fig.text(.567,.048,'One decision takes one or two travel times.',fontsize=10)
fig.savefig('findings.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=96)
