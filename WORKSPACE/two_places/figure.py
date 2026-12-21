"""Draw predictions directly from the transition generators."""
import numpy as np
from scipy.linalg import expm
import matplotlib.pyplot as plt
import matplotlib as mpl
from exchange import law,models

mpl.rcParams.update({'svg.hashsalt':'two-places','svg.fonttype':'none',
        'font.family':'DejaVu Sans','font.size':11,'text.color':'#152f45',
        'axes.labelcolor':'#30465b','xtick.color':'#30465b','ytick.color':'#30465b'})
colors=['#006e68','#a74521','#45629a']
names=['Sender only','Uniform allocations','Mobile assignments']
fig=plt.figure(figsize=(11.3,6.25))
fig.text(.06,.927,'One net flow rule, three different predictions',weight='bold',size=20)
fig.text(.06,.865,'Start with three units on one side and one on the other. Compare the chance of being at a 2–2 split.')
a=fig.add_axes([.093,.25,.47,.48])
b=fig.add_axes([.672,.25,.28,.48])
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.grid(axis='y',color='#e0e6eb')
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=6)
a.set_title('Probability of balance at the time shown',pad=14,loc='left',weight='bold',fontsize=12)
b.set_title('Long-run balance',pad=14,loc='left',weight='bold',fontsize=12)
t=np.linspace(0,2.4,150)
for j,m in enumerate(models):
    k,pi,Q=law(4,m)
    vals=np.array([expm(Q*z)[2,1] for z in t])
    a.plot(t,vals*100,lw=2.8,color=colors[j])
    a.text(2.48,100*vals[-1],f'{pi[1]*100:.1f}%',color=colors[j],va='center',weight='bold')
    for i,M in enumerate([4,6]):
        k,p,_=law(M,m)
        y=100*p[M//2-1]
        x=i+.245*(j-1)
        b.bar(x,y,.206,color=colors[j])
        b.text(x,y+1.6,f'{y:.1f}',ha='center',color=colors[j],fontsize=10,weight='bold')
    fig.text([.12,.38,.65][j],.103,names[j],color=colors[j],weight='bold',size=12)
a.set(xlim=(0,3.05),ylim=(0,56),xlabel='Time in conductance units',ylabel='Probability (%)',xticks=[0,.5,1,1.5,2],yticks=[0,10,20,30,40,50])
b.set(xticks=[0,1],xticklabels=['4 units','6 units'],ylim=(0,56),ylabel='Probability (%)')
fig.text(.06,.04,'The same time scale applies to all three models. These are calculated probabilities, with no experimental data.',size=10)
fig.savefig('balance.svg',metadata={'Date':None})
